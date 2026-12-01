"""Retailer recommendations must describe observed, traceable configurations."""

import json

import pandas as pd
import pytest

from src.market_graph.market_opportunities import build_opportunities, listing_profiles


@pytest.fixture
def market():
    profiles = pd.DataFrame([
        dict(listing_record_id="a", canonical_product_id="c1", category="laptop", brand="Acer",
             model_clean="One", cpu_model="Core i5", ram_gb=16, storage_gb=512, gpu_model="Intel UHD",
             seller_name="FPT", price_vnd=12e6, review_count_normalized=10, lineage_status="verified"),
        dict(listing_record_id="b", canonical_product_id="c1", category="laptop", brand="Acer",
             model_clean="One", cpu_model="Core i5", ram_gb=32, storage_gb=1024, gpu_model="Intel UHD",
             seller_name="FPT", price_vnd=16e6, review_count_normalized=20, lineage_status="verified"),
        dict(listing_record_id="t", canonical_product_id="outside", category="laptop", brand="HP",
             model_clean="Existing", cpu_model="Core i3", ram_gb=8, storage_gb=256, gpu_model="Intel UHD",
             seller_name="Viettel", price_vnd=8e6, review_count_normalized=0, lineage_status="verified"),
    ])
    segmented = pd.DataFrame([dict(canonical_product_id="c1", community_id="laptop_1", category="laptop",
                                   segment_label="Mid", total_reviews=30)])
    segments = pd.DataFrame([dict(community_id="laptop_1", category="laptop", segment_label="Mid",
                                  price_min_m=10, price_max_m=20, price_median_m=14)])
    holes = pd.DataFrame([dict(category="laptop", segment_label="Mid", retailer="Viettel",
                               gap_type="retailer_blind_spot")])
    return segmented, segments, holes, profiles


def test_candidates_preserve_one_listing_and_group_models(market):
    opportunities, candidates, recommendations = build_opportunities(*market)
    assert len(opportunities) == 1 and opportunities.iloc[0].candidate_count == 2
    assert len(recommendations) == 1
    row = recommendations.iloc[0]
    assert (row.listing_record_id, row.ram_gb, row.storage_gb, row.price_vnd) == ("b", 32, 1024, 16e6)
    assert row.status == "eligible_new_model" and row["rank"] == 1
    assert set(candidates.listing_record_id) == {"a", "b"}


def test_existing_model_anywhere_and_incomplete_target_configuration(market):
    market[3].loc[2, ["brand", "model_clean"]] = ["Acer", "One"]
    _, _, recs = build_opportunities(*market)
    assert recs.iloc[0].status == "eligible_new_configuration"
    market[3].loc[2, "cpu_model"] = None
    _, candidates, recs = build_opportunities(*market)
    assert recs.empty and set(candidates.status) == {"needs_verification"}


def test_existing_configuration_is_never_recommended(market):
    market[3].loc[2, ["brand", "model_clean", "cpu_model", "ram_gb", "storage_gb"]] = ["Acer", "One", "Core i5", 32, 1024]
    _, candidates, recs = build_opportunities(*market)
    assert candidates.loc[candidates.listing_record_id.eq("b"), "status"].iloc[0] == "already_present"
    assert recs.listing_record_id.tolist() == ["a"]


def test_listing_in_wrong_category_cannot_supply_a_gap(market):
    market[3].loc[:1, "category"] = "smartphone"
    _, candidates, recs = build_opportunities(*market)
    assert recs.empty and set(candidates.status) == {"excluded"}


@pytest.mark.parametrize("field,value", [("ram_gb", None), ("cpu_model", "unknown"), ("price_vnd", -1)])
def test_missing_or_invalid_configuration_is_not_recommended(market, field, value):
    market[3].loc[:1, field] = value
    _, candidates, recs = build_opportunities(*market)
    assert recs.empty and not candidates.reason.eq("").any()


def test_unknown_category_coverage_and_ambiguous_labels(market):
    market[2].loc[0, "retailer"] = "Absent retailer"
    opps, _, recs = build_opportunities(*market)
    assert opps.iloc[0].status == "unknown_coverage" and recs.empty
    market[2].loc[0, "retailer"] = "Viettel"
    doubled = pd.concat([market[1], market[1].assign(community_id="laptop_2")])
    opps, _, recs = build_opportunities(market[0], doubled, market[2], market[3])
    assert opps.iloc[0].status == "ambiguous_segment" and recs.empty


def test_all_market_zero_review_and_order_independence(market):
    market[2].loc[0, ["retailer", "gap_type"]] = ["ALL_MARKET", "underserved_high_demand"]
    market[3].loc[:, "review_count_normalized"] = 0
    first = build_opportunities(*market)
    shuffled = build_opportunities(*(frame.sample(frac=1, random_state=7) for frame in market))
    for a, b in zip(first, shuffled):
        pd.testing.assert_frame_equal(a, b)
    assert first[2].iloc[0].status == "representative"
    assert first[2].iloc[0].review_signal == 0


def test_profiles_use_original_specs_and_explicit_crosswalk():
    clean = [dict(listing_record_id="clean", category_clean="laptop", seller_name="FPT",
                  brand="Acer", model_clean="One", cpu_model=None, ram_gb=8, storage_gb=256, price_vnd=10e6)]
    graph = [{**clean[0], "cpu_model": "Imputed CPU", "canonical_product_id": "c1"}]
    processed = [dict(listing_record_id="proc", battery_wh=42, charger_watt=65)]
    cross = pd.DataFrame([dict(listing_record_id_cleaned="clean", listing_record_id_processed="proc")])
    row = listing_profiles(graph, clean, processed, cross).iloc[0]
    assert pd.isna(row.cpu_model) and row.battery_wh == 42
    assert row.processed_listing_id == "proc" and row.lineage_status == "verified"
    assert "cpu_model" in json.loads(row.imputed_fields)
    ambiguous = listing_profiles(graph, clean, processed * 2, cross).iloc[0]
    assert ambiguous.lineage_status == "ambiguous_processed"


def test_missing_original_is_audited_without_reusing_imputed_specs():
    graph = [dict(listing_record_id="orphan", canonical_product_id="c1", category_clean="laptop",
                  seller_name="FPT", brand="Acer", model_clean="One", cpu_model="Filled CPU", ram_gb=16)]
    profiles = listing_profiles(graph, [], [], pd.DataFrame())
    assert len(profiles) == 1
    assert profiles.iloc[0].lineage_status == "missing_original"
    assert pd.isna(profiles.iloc[0].cpu_model)


def test_price_filtered_pool_can_choose_another_configuration(market):
    from src.market_graph.market_opportunities import select_recommendations

    _, candidates, _ = build_opportunities(*market)
    filtered = candidates.loc[candidates.price_vnd.le(13e6)]
    selected = select_recommendations(filtered)
    assert selected.iloc[0].listing_record_id == "a"


def test_empty_pool_keeps_gap_and_schema(market):
    opps, candidates, recs = build_opportunities(*market[:3], market[3].iloc[2:])
    assert len(opps) == 1 and opps.iloc[0].candidate_count == 0
    assert candidates.empty and recs.empty and "candidate_id" in recs


def test_export_has_all_gaps_hashes_and_consistent_recommendations(tmp_path, market):
    from src.market_graph.market_exports import export_opportunities

    work, processed = tmp_path / "market", tmp_path / "processed"
    work.mkdir()
    processed.mkdir()
    for name, frame in zip(["canonical_products_segmented.csv", "louvain_segments.csv", "structural_holes.csv"], market[:3]):
        frame.to_csv(work / name, index=False)
    graph = market[3].to_dict("records")
    clean = [{**r, "category_clean": r["category"]} for r in graph]
    for path, rows in [(work / "canonical_listings.jsonl", graph),
                       (processed / "products_cleaned.jsonl", clean),
                       (processed / "products_processed.jsonl", graph)]:
        path.write_text("\n".join(json.dumps(r) for r in rows))
    pd.DataFrame(columns=["listing_record_id_cleaned", "listing_record_id_processed"]).to_csv(processed / "listing_id_crosswalk.csv", index=False)
    manifest = export_opportunities(work, processed)
    assert manifest["counts"]["opportunities"] == 1
    assert manifest["counts"]["recommendations"] == 1
    assert manifest["lineage_status"] == {"verified": 3}
    assert all(len(h) == 64 for h in manifest["inputs"].values())
    report = (work / "reports/market_gaps_report.md").read_text()
    assert "Ứng viên bổ sung danh mục" in report and "Acer" in report


def test_evidence_profiles_distinguish_missing_zero_and_review_conflict():
    from src.market_graph.market_opportunities import evidence_profiles

    clean = [dict(listing_record_id=k, category_clean="laptop", seller_name="FPT",
                  brand="Acer", model_clean=k, cpu_model="Core i5", ram_gb=16,
                  storage_gb=512, review_count_normalized=0) for k in ['missing', 'zero', 'conflict']]
    graph = [{**r, 'canonical_product_id': r['listing_record_id']} for r in clean]
    proc = [{**r, 'review_count_normalized': v} for r, v in zip(clean, [None, 0, 20])]
    result = evidence_profiles(graph, clean, proc, pd.DataFrame(), []).set_index('listing_record_id')
    assert pd.isna(result.loc['missing', 'review_observed'])
    assert result.loc['missing', 'review_status'] == 'missing'
    assert result.loc['zero', 'review_observed'] == 0
    assert result.loc['conflict', 'review_observed'] == 20
    assert result.loc['conflict', 'review_status'] == 'source_disagreement'


def test_evidence_benchmark_must_match_observed_hardware_and_unique_listing():
    from src.market_graph.market_opportunities import evidence_profiles

    original = dict(listing_record_id='a', category_clean='laptop', seller_name='FPT',
                    brand='Acer', model_clean='One', cpu_model='Observed', gpu_model='Intel UHD')
    graph = [{**original, 'cpu_model': 'Imputed', 'canonical_product_id': 'c'}]
    bench = {**original, 'cpu_model': 'Imputed', 'cpu_perf_rating': 50,
             'cpu_match_confidence': 'high', 'cpu_bench_model': 'Imputed',
             'gpu_perf_rating': 10, 'gpu_match_confidence': 'high', 'gpu_bench_model': 'Intel UHD'}
    row = evidence_profiles(graph, [original], [original], pd.DataFrame(), [bench]).iloc[0]
    assert pd.isna(row.cpu_score) and row.cpu_benchmark_status == 'hardware_mismatch'
    assert row.gpu_score == 10
    bench['cpu_model'] = 'Observed'
    row = evidence_profiles(graph, [original], [original], pd.DataFrame(), [bench, bench]).iloc[0]
    assert pd.isna(row.cpu_score) and row.cpu_benchmark_status == 'ambiguous_benchmark'


@pytest.fixture
def snapshot():
    products, profiles = [], []
    for segment in range(4):
        for model in range(5):
            key = f'{segment}-{model}'
            products.append(dict(canonical_product_id=key, community_id=f'c{segment}', category='laptop',
                                 segment_label=f'Market {segment}', price_median=(8+model)*1e6))
            profiles.append(dict(listing_record_id=key, canonical_product_id=key, category='laptop',
                                 seller_name='Seller A', source='a', brand='Acer', model_clean=key,
                                 cpu_model='CPU', gpu_model='Intel UHD', ram_gb=16, storage_gb=512,
                                 price_vnd=(8+model)*1e6, lineage_status='verified',
                                 review_observed=segment*5+model+1, review_status='observed',
                                 review_source_listing_id=key, cpu_score=100, cpu_metric='cpu_rating',
                                 cpu_match_confidence='high', cpu_benchmark_status='verified',
                                 gpu_score=20, gpu_metric='gpu_rating', gpu_group='integrated',
                                 gpu_match_confidence='high', gpu_benchmark_status='verified'))
    return pd.DataFrame(products), pd.DataFrame(profiles)


def test_hot_interest_is_source_normalized_and_not_limited_to_old_gaps(snapshot):
    from src.market_graph.market_opportunities import market_profiles

    markets = market_profiles(*snapshot).set_index('community_id')
    assert markets.interest_index.tolist() == pytest.approx([15, 40, 65, 90])
    assert markets.hot_score.tolist() == pytest.approx([25, 50, 75, 100])
    assert markets.is_hot.tolist() == [False, False, True, True]
    assert markets.review_coverage.tolist() == [1]*4


def test_hot_duplicate_variants_and_input_order_do_not_inflate_interest(snapshot):
    from src.market_graph.market_opportunities import market_profiles

    products, profiles = snapshot
    expected = market_profiles(products, profiles)
    more = pd.concat([profiles, profiles.assign(listing_record_id=profiles.listing_record_id+'-copy', ram_gb=32)])
    pd.testing.assert_frame_equal(expected, market_profiles(products, more.sample(frac=1, random_state=1)))


def test_hot_missing_review_zero_small_cohort_and_equal_interests(snapshot):
    from src.market_graph.market_opportunities import market_profiles

    products, profiles = snapshot
    profiles['review_observed'] = None
    missing = market_profiles(products, profiles)
    assert missing.hot_score.isna().all() and not missing.is_hot.any()
    profiles['review_observed'] = 0
    zero = market_profiles(products, profiles)
    assert zero.review_coverage.eq(1).all() and not zero.is_hot.any()
    profiles['review_observed'] = 10
    equal = market_profiles(products, profiles)
    assert equal.hot_status.eq('undifferentiated').all() and not equal.is_hot.any()
    small = market_profiles(products.iloc[:5], snapshot[1])
    assert small.hot_status.eq('insufficient_market_cohort').all()


@pytest.mark.parametrize('config', [{'hot_percentile': 101}, {'review_coverage': -1},
                                   {'min_source_models': 0}, {'typo': 1},
                                   {'laptop_weights': {'price': 1}}])
def test_analysis_config_rejects_invalid_thresholds(config, snapshot):
    from src.market_graph.market_opportunities import market_profiles

    with pytest.raises(ValueError):
        market_profiles(*snapshot, config=config)


def test_retailer_blind_spot_without_interest_is_retained(snapshot):
    from src.market_graph.market_opportunities import market_profiles, context_opportunities

    products, profiles = snapshot
    target = profiles.iloc[[0]].assign(listing_record_id='target', canonical_product_id='outside', seller_name='Target')
    profiles = pd.concat([profiles, target], ignore_index=True)
    opps = context_opportunities(market_profiles(products, profiles), products, profiles,
                                audience='retailer', target_retailer='Target')
    gaps = opps.loc[opps.opportunity_type.eq('gap')].set_index('community_id')
    assert gaps.is_blind_spot.all()
    assert gaps.loc['c0', 'status'] == 'low_interest'
    assert not gaps.loc['c0', 'is_actionable_gap']
    assert gaps.loc['c3', 'opportunity_score'] == 100


def test_retailer_share_accounts_for_catalog_size_and_unknown_category(snapshot):
    from src.market_graph.market_opportunities import market_profiles, context_opportunities

    products, profiles = snapshot
    # Target has one model in c3 and nine models outside the four communities.
    target = profiles.iloc[[15]].assign(listing_record_id='target', seller_name='Target')
    outside = pd.concat([target.assign(listing_record_id=f't{i}', canonical_product_id=f'outside{i}',
                                      model_clean=f'other{i}') for i in range(9)])
    data = pd.concat([profiles, target, outside], ignore_index=True)
    rows = context_opportunities(market_profiles(products, data), products, data,
                                 audience='retailer', target_retailer='Target')
    gap = rows.loc[rows.community_id.eq('c3') & rows.opportunity_type.eq('gap')].iloc[0]
    assert gap.target_share == .1 and gap.peer_median_share == .25
    assert gap.is_underrepresented and gap.gap_severity == pytest.approx(.6)
    data.loc[data.seller_name.eq('Target'), 'category'] = 'smartphone'
    unknown = context_opportunities(market_profiles(products, data), products, data,
                                    audience='retailer', target_retailer='Target')
    assert unknown.status.eq('unknown_coverage').all() and not unknown.is_blind_spot.any()


def test_individual_supply_gap_requires_hot_and_has_no_retailer(snapshot):
    from src.market_graph.market_opportunities import market_profiles, context_opportunities

    products, profiles = snapshot
    rows = context_opportunities(market_profiles(products, profiles), products, profiles, audience='individual')
    assert rows.target_retailer.isna().all()
    hot = rows.loc[rows.opportunity_type.eq('hot')]
    gaps = rows.loc[rows.opportunity_type.eq('gap')]
    assert len(hot) == 2 and int(gaps.is_actionable_gap.sum()) == 2
    assert gaps.loc[gaps.community_id.eq('c0'), 'status'].iloc[0] == 'low_interest'
    assert gaps.retailer_count.eq(1).all()


@pytest.mark.parametrize('options', [dict(audience='other'), dict(audience='retailer'),
    dict(audience='retailer', target_retailer='Unknown'), dict(audience='individual', target_retailer='Seller A')])
def test_context_contract_rejects_invalid_audience_and_target(snapshot, options):
    from src.market_graph.market_opportunities import market_profiles, context_opportunities

    with pytest.raises(ValueError):
        context_opportunities(market_profiles(*snapshot), *snapshot, **options)


def test_fit_scores_are_recomputable_and_recommendations_keep_observed_listing(snapshot):
    from src.market_graph.market_opportunities import analyze_markets

    result = analyze_markets(*snapshot, audience='individual')
    assert len(result.recommendations) == 20  # two hot markets, each with hot+gap, 5 models each
    row = result.candidates.loc[result.candidates.listing_record_id.eq('3-0')].iloc[0]
    assert row.price_fit == .8 and row.cpu_fit == row.gpu_fit == row.ram_fit == row.storage_fit == 1
    assert row.fit_score == pytest.approx(94) and row.evidence_coverage == pytest.approx(1)
    original = snapshot[1].set_index('listing_record_id').loc[row.listing_record_id]
    assert (row.cpu_model, row.ram_gb, row.price_vnd) == (original.cpu_model, original.ram_gb, original.price_vnd)
    assert 'CPU' in row.reason and 'listing' in row.reason


def test_fit_missing_cpu_and_incompatible_metric_are_not_recommended(snapshot):
    from src.market_graph.market_opportunities import analyze_markets

    products, profiles = snapshot
    profiles.loc[profiles.listing_record_id.eq('3-0'), 'cpu_score'] = None
    profiles.loc[profiles.listing_record_id.eq('3-1'), 'cpu_metric'] = 'other_metric'
    result = analyze_markets(products, profiles, audience='individual')
    assert not result.recommendations.listing_record_id.isin(['3-0', '3-1']).any()
    rows = result.candidates.loc[result.candidates.listing_record_id.isin(['3-0', '3-1'])]
    assert rows.status.eq('needs_verification').all() and rows.cpu_fit.isna().all()
    assert rows.evidence_coverage.eq(.7).all()


def test_fit_filter_precedes_model_selection_and_does_not_change_hot(snapshot):
    from src.market_graph.market_opportunities import analyze_markets

    products, profiles = snapshot
    alternate = profiles.iloc[[15]].assign(listing_record_id='alternate', price_vnd=10e6, ram_gb=32)
    profiles = pd.concat([profiles, alternate], ignore_index=True)
    all_rows = analyze_markets(products, profiles, audience='individual')
    filtered = analyze_markets(products, profiles, audience='individual', price_min=9e6, price_max=11e6)
    pd.testing.assert_frame_equal(all_rows.markets, filtered.markets)
    assert filtered.recommendations.price_vnd.between(9e6, 11e6).all()
    assert 'alternate' in set(filtered.recommendations.listing_record_id)
    assert not filtered.recommendations.duplicated(['opportunity_id', 'model_key']).any()
    shuffled = analyze_markets(products.sample(frac=1, random_state=1), profiles.sample(frac=1, random_state=2),
                               audience='individual', price_min=9e6, price_max=11e6)
    for name in ['markets', 'opportunities', 'candidates', 'recommendations']:
        pd.testing.assert_frame_equal(getattr(filtered, name), getattr(shuffled, name))


def test_fit_retailer_checks_presence_outside_market_and_budget(snapshot):
    from src.market_graph.market_opportunities import analyze_markets

    products, profiles = snapshot
    target = profiles.iloc[[15]].assign(listing_record_id='target', seller_name='Target',
                                       canonical_product_id='outside', price_vnd=20e6)
    result = analyze_markets(products, pd.concat([profiles, target]), audience='retailer',
                             target_retailer='Target', price_max=12e6)
    assert not result.recommendations.model_clean.eq('3-0').any()
    assert result.candidates.loc[result.candidates.model_clean.eq('3-0'), 'status'].eq('already_present').all()


@pytest.mark.parametrize('kwargs', [dict(top_k=0), dict(top_k=1.5), dict(price_min=float('nan')),
                                    dict(price_min=20, price_max=10), dict(category='tablet')])
def test_analyze_contract_rejects_invalid_filters(snapshot, kwargs):
    from src.market_graph.market_opportunities import analyze_markets

    with pytest.raises(ValueError):
        analyze_markets(*snapshot, audience='individual', **kwargs)


@pytest.fixture
def v2_files(tmp_path, snapshot):
    products, profiles = snapshot
    work, processed = tmp_path/'market', tmp_path/'processed'
    work.mkdir(); processed.mkdir()
    products.to_csv(work/'canonical_products_segmented.csv', index=False)
    rows = profiles.to_dict('records')
    cleaned = [{**r, 'category_clean': r['category'], 'review_count_normalized': r['review_observed']} for r in rows]
    processed_rows = [{**r, 'review_count_normalized': r['review_observed']} for r in rows]
    benchmarks = [{**r, 'cpu_perf_rating': r['cpu_score'], 'gpu_perf_rating': r['gpu_score'],
                   'cpu_bench_model': r['cpu_model'], 'gpu_bench_model': r['gpu_model']} for r in rows]
    for path, records in [(work/'canonical_listings.jsonl', cleaned), (processed/'products_cleaned.jsonl', cleaned),
                          (processed/'products_processed.jsonl', processed_rows),
                          (work/'laptop_benchmarks.jsonl', benchmarks), (work/'smartphone_benchmarks.jsonl', [])]:
        path.write_text('\n'.join(json.dumps(r) for r in records))
    pd.DataFrame(columns=['listing_record_id_cleaned', 'listing_record_id_processed']).to_csv(processed/'listing_id_crosswalk.csv', index=False)
    return work, processed, tmp_path/'output'


def test_v2_export_manifest_roundtrip_and_does_not_touch_legacy(v2_files):
    from src.market_graph.market_exports import export_market_analysis, file_hash

    work, processed, output = v2_files
    reports = work/'reports'; reports.mkdir()
    legacy = reports/'market_opportunities.csv'; legacy.write_text('legacy')
    before = file_hash(legacy)
    manifest = export_market_analysis(work, processed, output_dir=output, audience='individual')
    assert manifest['schema_version'] == 2 and manifest['signal_mode'] == 'snapshot_review_proxy'
    assert manifest['counts']['markets'] == 4 and manifest['counts']['recommendations'] == 20
    assert manifest['config']['min_fit_score'] == 70 and len(manifest['config_sha256']) == 64
    assert file_hash(legacy) == before
    for name, checksum in manifest['outputs'].items():
        assert file_hash(output/name) == checksum
    recs = pd.read_csv(output/'product_recommendations.csv')
    assert len(recs) == 20 and recs.fit_score.ge(70).all()
    report = (output/'market_opportunities_report.md').read_text()
    assert 'không phải doanh số' in report and 'CPU' in report and 'listing' in report
    again = export_market_analysis(work, processed, output_dir=output, audience='individual')
    assert again['outputs'] == manifest['outputs']


def test_v2_cli_validates_context_and_keeps_previous_bundle_on_missing_input(v2_files):
    from src.market_graph.cli import main
    from src.market_graph.market_exports import file_hash

    work, processed, output = v2_files
    args = ['opportunities', '--audience', 'individual', '--work-dir', str(work),
            '--processed-dir', str(processed), '--output-dir', str(output)]
    main(args)
    before = {p.name: file_hash(p) for p in output.iterdir()}
    (work/'laptop_benchmarks.jsonl').unlink()
    with pytest.raises(SystemExit) as exc:
        main(args)
    assert exc.value.code == 2
    assert {p.name: file_hash(p) for p in output.iterdir()} == before
    with pytest.raises(SystemExit):
        main(args + ['--target-retailer', 'Seller A'])


def test_v2_csv_text_cannot_be_interpreted_as_formula(v2_files):
    from src.market_graph.market_exports import export_market_analysis

    work, processed, output = v2_files
    path = processed/'products_cleaned.jsonl'
    rows = [json.loads(line) for line in path.read_text().splitlines()]
    for row in rows: row['product_name'] = '  =1+1'
    path.write_text('\n'.join(json.dumps(r) for r in rows))
    export_market_analysis(work, processed, output_dir=output, audience='individual')
    recs = pd.read_csv(output/'product_recommendations.csv')
    assert recs.product_name.str.startswith("'").all()


def test_v2_export_refuses_legacy_output_directory(v2_files):
    from src.market_graph.market_exports import export_market_analysis

    work, processed, _ = v2_files
    with pytest.raises(ValueError, match='legacy'):
        export_market_analysis(work, processed, output_dir=work/'reports', audience='individual')


def test_empty_analysis_and_missing_profile_pool_keep_output_schema(snapshot):
    from src.market_graph.market_opportunities import analyze_markets

    products, profiles = snapshot
    for data in [products.iloc[:0], products]:
        result = analyze_markets(data, profiles.iloc[:0], audience='individual')
        assert len(result.markets) == data.community_id.nunique()
        assert result.recommendations.empty and 'candidate_id' in result.recommendations
        assert result.candidates.empty


def test_phone_fit_uses_four_components_and_excludes_low_confidence_cpu(snapshot):
    from src.market_graph.market_opportunities import analyze_markets

    products, profiles = snapshot
    products['category'] = profiles['category'] = 'smartphone'
    profiles['cpu_metric'] = 'geekbench_5_multi_core'
    profiles.loc[profiles.listing_record_id.eq('3-0'), 'cpu_match_confidence'] = 'low'
    result = analyze_markets(products, profiles, audience='individual')
    assert not result.recommendations.listing_record_id.eq('3-0').any()
    assert result.recommendations.gpu_fit.isna().all()
    assert result.recommendations.evidence_coverage.eq(1).all()
    row = result.candidates.loc[result.candidates.listing_record_id.eq('3-1')].iloc[0]
    assert row.fit_score == pytest.approx(96.5)


def test_peer_median_zero_does_not_create_underrepresentation(snapshot):
    from src.market_graph.market_opportunities import market_profiles, context_opportunities

    products, profiles = snapshot
    target = profiles.iloc[[15]].assign(listing_record_id='target', seller_name='Target')
    others = [profiles.iloc[[0]].assign(listing_record_id=f'outside{i}', canonical_product_id=f'out{i}',
                                       seller_name=f'Peer{i}') for i in range(3)]
    profiles = pd.concat([profiles, target, *others], ignore_index=True)
    result = context_opportunities(market_profiles(products, profiles), products, profiles,
                                   audience='retailer', target_retailer='Target')
    row = result.loc[result.community_id.eq('c3')].iloc[0]
    assert row.peer_median_share == 0 and not row.is_underrepresented


@pytest.mark.parametrize('config', [{'laptop_weights': dict(price='0.3', cpu=.3, gpu=.15, ram=.15, storage=.1)},
                                    {'review_coverage': float('inf')}])
def test_config_bad_types_raise_valueerror_not_typeerror(snapshot, config):
    from src.market_graph.market_opportunities import analyze_markets

    with pytest.raises(ValueError):
        analyze_markets(*snapshot, audience='individual', config=config)


def test_analysis_rejects_invalid_segment_price_or_inconsistent_label(snapshot):
    from src.market_graph.market_opportunities import analyze_markets

    products, profiles = snapshot
    products.loc[0, 'price_median'] = 1
    with pytest.raises(ValueError, match='price'):
        analyze_markets(products, profiles, audience='individual')
    products.loc[0, 'price_median'] = 8e6
    products.loc[0, 'segment_label'] = 'conflicting label'
    with pytest.raises(ValueError, match='label'):
        analyze_markets(products, profiles, audience='individual')


def test_small_source_cohort_is_explicit_in_market_evidence(snapshot):
    from src.market_graph.market_opportunities import market_profiles

    products, profiles = snapshot
    profiles.loc[profiles.index != 0, 'review_observed'] = None
    markets = market_profiles(products, profiles)
    cohort = json.loads(markets.iloc[0].source_cohorts)['Seller A']
    assert cohort == {'model_count': 1, 'status': 'insufficient_source_cohort'}
    assert not markets.is_hot.any() and markets.review_coverage.eq(0).all()


def test_v2_config_mutation_during_analysis_does_not_publish_bundle(v2_files, monkeypatch):
    import src.market_graph.market_exports as exports

    work, processed, output = v2_files
    config = output.parent/'config.json'; config.write_text('{"hot_percentile":75}')
    exports.export_market_analysis(work, processed, audience='individual', output_dir=output, config_path=config)
    before = {p.name: exports.file_hash(p) for p in output.iterdir()}
    original = exports._analysis_report
    def report(*args):
        config.write_text('{"hot_percentile":70}')
        return original(*args)
    monkeypatch.setattr(exports, '_analysis_report', report)
    with pytest.raises(ValueError, match='[Cc]onfig'):
        exports.export_market_analysis(work, processed, audience='individual', output_dir=output, config_path=config)
    assert {p.name: exports.file_hash(p) for p in output.iterdir()} == before


def test_config_weight_key_order_does_not_change_scores_or_explanations(snapshot):
    from src.market_graph.market_opportunities import analyze_markets, DEFAULT_ANALYSIS_CONFIG

    original = analyze_markets(*snapshot, audience='individual')
    weights = dict(reversed(list(DEFAULT_ANALYSIS_CONFIG['laptop_weights'].items())))
    reordered = analyze_markets(*snapshot, audience='individual', config={'laptop_weights': weights})
    pd.testing.assert_frame_equal(original.candidates, reordered.candidates)
    pd.testing.assert_frame_equal(original.recommendations, reordered.recommendations)


def test_fit_threshold_accepts_boundary_and_rejects_just_above(snapshot):
    from src.market_graph.market_opportunities import analyze_markets

    for minimum, expected in [(94, 'representative'), (94.0001, 'excluded')]:
        result = analyze_markets(*snapshot, audience='individual', config={'min_fit_score': minimum})
        rows = result.candidates.loc[result.candidates.listing_record_id.eq('3-0')]
        assert rows.status.eq(expected).all()


def test_evidence_threshold_accepts_boundary_and_rejects_just_above(snapshot):
    from src.market_graph.market_opportunities import analyze_markets

    products, profiles = snapshot
    profiles.loc[profiles.listing_record_id.eq('3-0'), 'gpu_score'] = None
    for minimum, expected in [(.85, 'representative'), (.8501, 'needs_verification')]:
        result = analyze_markets(products, profiles, audience='individual', config={'min_evidence_coverage': minimum})
        rows = result.candidates.loc[result.candidates.listing_record_id.eq('3-0')]
        assert rows.status.eq(expected).all()
