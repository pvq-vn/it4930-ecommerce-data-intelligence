"""Decision views preserve V2 scoring and whole-catalog coverage semantics."""

import pandas as pd
import pytest

from src.market_graph.market_opportunities import analyze_markets


@pytest.fixture
def snapshot():
    products, profiles = [], []
    for segment in range(4):
        for model in range(5):
            key = f'{segment}-{model}'
            products.append(dict(canonical_product_id=key, community_id=f'c{segment}', category='laptop',
                                 segment_label=f'Market {segment}', price_median=(8+model)*1e6))
            profiles.append(dict(listing_record_id=key, canonical_product_id=key, category='laptop',
                                 seller_name='Peer', source='peer', brand='Acer', model_clean=key,
                                 cpu_model='CPU', gpu_model='Intel UHD', ram_gb=16, storage_gb=512,
                                 price_vnd=(8+model)*1e6, lineage_status='verified',
                                 review_observed=segment*5+model+1, cpu_score=100, cpu_metric='cpu_rating',
                                 cpu_match_confidence='high', cpu_benchmark_status='verified',
                                 gpu_score=20, gpu_metric='gpu_rating', gpu_group='integrated',
                                 gpu_match_confidence='high', gpu_benchmark_status='verified'))
    profiles.append({**profiles[0], 'listing_record_id': 'target', 'canonical_product_id': 'outside',
                     'seller_name': 'Target', 'model_clean': 'Outside'})
    return pd.DataFrame(products), pd.DataFrame(profiles)


def test_coverage_uses_unique_models_and_entire_catalog(snapshot):
    from src.evaluation_demo.market_decision_data import catalog_coverage

    segmented, profiles = snapshot
    profiles = pd.concat([profiles, profiles.iloc[[0]].assign(listing_record_id='variant', ram_gb=32)])
    coverage = catalog_coverage(segmented, profiles)
    assert coverage.loc[coverage.seller_name.eq('Peer'), 'share'].tolist() == [.25]*4
    assert coverage.loc[coverage.seller_name.eq('Target'), 'share'].tolist() == [0]*4
    assert coverage.loc[coverage.seller_name.eq('Target'), 'catalog_models'].eq(1).all()


def test_view_deduplicates_hot_gap_and_matches_v2_shares(snapshot):
    from src.evaluation_demo.market_decision_data import catalog_coverage, market_view

    analysis = analyze_markets(*snapshot, audience='retailer', target_retailer='Target', snapshot_id='fixture')
    view = market_view(analysis, catalog_coverage(*snapshot), 'Target')
    assert view.opportunities.market_id.is_unique
    assert view.opportunities.opportunity_type.eq('gap').all()
    assert len(view.opportunities) == 2
    assert view.opportunities.is_actionable_gap.all()
    for row in analysis.opportunities.itertuples():
        market = view.markets.set_index('market_id').loc[row.market_id]
        assert market.target_share == row.target_share
        assert market.peer_median_share == row.peer_median_share
    assert view.kpis == {'Market Segments': 4, 'Hot Markets': 2, 'Actionable Gaps': 2, 'Recommendations': 10}
    hot = market_view(analysis, catalog_coverage(*snapshot), 'Target', kind='Hot Market')
    assert hot.opportunities.opportunity_type.eq('hot').all()
    assert set(hot.recommendations.opportunity_id) == set(hot.opportunities.opportunity_id)


def test_budget_and_unknown_coverage_do_not_invent_opportunities(snapshot):
    from src.evaluation_demo.market_decision_data import catalog_coverage, market_view

    products, profiles = snapshot
    coverage = catalog_coverage(*snapshot)
    analysis = analyze_markets(*snapshot, audience='retailer', target_retailer='Target', price_max=1e6)
    empty = market_view(analysis, coverage, 'Target', price_max=1e6)
    assert empty.markets.empty and empty.opportunities.empty
    profiles.loc[profiles.seller_name.eq('Target'), 'category'] = 'smartphone'
    unknown = analyze_markets(products, profiles, audience='retailer', target_retailer='Target', category='laptop')
    view = market_view(unknown, catalog_coverage(products, profiles), 'Target')
    assert view.markets.target_share.isna().all()
    assert view.opportunities.empty and view.recommendations.empty
    assert view.kpis['Hot Markets'] == 2  # Market evidence survives unknown target coverage.
    assert view.kpis['Actionable Gaps'] == 0


def test_map_gap_colors_match_engine_decisions_for_hot_and_cold_segments(snapshot):
    from src.evaluation_demo.market_charts import opportunity_map_data
    from src.evaluation_demo.market_decision_data import catalog_coverage, market_view

    analysis = analyze_markets(*snapshot, audience='retailer', target_retailer='Target')
    view = market_view(analysis, catalog_coverage(*snapshot), 'Target')
    assert view.markets.is_blind_spot.all()
    assert view.markets.is_hot.any() and (~view.markets.is_hot).any()
    expected = set(analysis.opportunities.loc[analysis.opportunities.is_actionable_gap, 'market_id'])
    assert expected
    assert set(view.markets.loc[view.markets.is_actionable_gap, 'market_id']) == expected
    plotted, omitted = opportunity_map_data(view.markets)
    assert omitted.empty
    assert set(plotted.loc[plotted.group.eq('Cơ hội bổ sung'), 'market_id']) == expected
    assert not plotted.loc[~plotted.is_hot, 'group'].eq('Cơ hội bổ sung').any()


def test_snapshot_cache_invalidates_on_input_content_and_rejects_partial_reads(tmp_path):
    from src.evaluation_demo.market_decision_data import input_signature, load_snapshot

    # A complete signature is required even if individual benchmark files are empty.
    with pytest.raises(FileNotFoundError):
        input_signature(tmp_path, tmp_path)
    path = tmp_path / 'input.jsonl'
    path.write_text('{}\n')
    from src.market_graph.market_exports import file_hash
    signature = (('market/canonical_listings.jsonl', str(path), file_hash(path)),)
    path.write_text('{"changed": true}\n')
    with pytest.raises(ValueError, match='thay đổi'):
        load_snapshot(signature)


def test_signature_changes_even_with_identical_file_size_and_timestamp(tmp_path):
    import os
    from src.evaluation_demo.market_decision_data import input_signature, MARKET_INPUTS, PROCESSED_INPUTS

    for name in [*MARKET_INPUTS, *PROCESSED_INPUTS]:
        (tmp_path / name).write_text('{}\n')
    before = input_signature(tmp_path, tmp_path)
    path = tmp_path / 'laptop_benchmarks.jsonl'
    stat = path.stat()
    path.write_text('[]\n')
    os.utime(path, ns=(stat.st_atime_ns, stat.st_mtime_ns))
    assert path.stat().st_size == stat.st_size
    assert input_signature(tmp_path, tmp_path) != before
