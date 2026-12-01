"""Graph views are read-only projections of V2, never a second analysis engine."""

import copy
from dataclasses import replace
import json
from pathlib import Path
from types import SimpleNamespace

import networkx as nx
import pandas as pd
import pytest

from src.market_graph.market_exports import file_hash
from src.market_graph.market_opportunities import analyze_markets
from src.evaluation_demo.market_decision_data import catalog_coverage, market_view


@pytest.fixture
def graph_case(tmp_path):
    products, profiles = [], []
    for community in range(4):
        for model in range(5):
            key = f'{community}-{model}'
            products.append(dict(canonical_product_id=key, category='laptop', community_id=f'c{community}',
                                 segment_label=f'Market {community}', price_median=(8+model)*1e6))
            profiles.append(dict(listing_record_id=key, canonical_product_id=key, category='laptop',
                                 seller_name='Peer', brand='Acer', model_clean=key, cpu_model='CPU',
                                 gpu_model='Intel UHD', ram_gb=16, storage_gb=512, price_vnd=(8+model)*1e6,
                                 lineage_status='verified', review_observed=community*5+model+1,
                                 cpu_score=100, cpu_metric='cpu_rating', cpu_benchmark_status='verified', cpu_match_confidence='high',
                                 gpu_score=20, gpu_metric='gpu_rating', gpu_group='integrated',
                                 gpu_benchmark_status='verified', gpu_match_confidence='high', source_path='fixture.jsonl'))
    profiles.append({**profiles[0], 'listing_record_id': 'target', 'canonical_product_id': 'outside',
                     'seller_name': 'Target', 'model_clean': 'Outside'})
    segmented, frame = pd.DataFrame(products), pd.DataFrame(profiles)
    coverage = catalog_coverage(segmented, frame)
    analysis = analyze_markets(segmented, frame, audience='retailer', target_retailer='Target', snapshot_id='fixture')
    view = market_view(analysis, coverage, 'Target')
    graph = nx.Graph()
    for seller in ('Peer', 'Target'):
        graph.add_node(seller, node_type='retailer', label=seller)
    for product in products:
        cid = product['canonical_product_id']
        graph.add_node(cid, node_type='product', category='laptop', label=f'Acer {cid}',
                       price_median=product['price_median'])
        graph.add_edge('Peer', cid, price_min=product['price_median'],
                       price_median=product['price_median'], listing_count=1)
    gexf = tmp_path/'graph.gexf'
    nx.write_gexf(graph, gexf)
    listings = tmp_path/'listings.jsonl'
    listings.write_text(''.join(json.dumps(row)+'\n' for row in profiles))
    snapshot = SimpleNamespace(segmented=segmented, profiles=frame, coverage=coverage, snapshot_id='fixture',
                               inputs={'market/canonical_listings.jsonl': file_hash(listings)})
    return snapshot, analysis, view, gexf, listings


def build(case, **options):
    from src.evaluation_demo.market_graph_data import build_graph_payload, read_graph_evidence
    snapshot, analysis, view, path, listings = case
    evidence = read_graph_evidence(path, listings, snapshot.segmented, 'laptop',
                                   snapshot.inputs['market/canonical_listings.jsonl'])
    selected = options.pop('selected_id', None if view.opportunities.empty else view.opportunities.iloc[0].market_id)
    return build_graph_payload(snapshot, analysis, view, evidence, target='Target', category='laptop',
                               selected_id=selected, **options)


def test_priority_focus_preserves_exact_recommendations_and_full_metrics(graph_case):
    snapshot, analysis, view, *_ = graph_case
    original = copy.deepcopy((snapshot, analysis, view))
    payload = build(graph_case)
    assert payload['context']['mode'] == 'Priority Opportunity'
    assert payload['context']['focus'] is True
    assert payload['sampling']['cap'] == 30
    opportunity = view.opportunities.iloc[0]
    expected = set(view.recommendations.loc[view.recommendations.opportunity_id.eq(opportunity.opportunity_id), 'candidate_id'])
    assert expected  # The test must exercise actual proposals, not an empty pool.
    assert {edge['candidate_id'] for edge in payload['opportunity_edges']} == expected
    assert payload['summary']['display_rank'] == opportunity.display_rank
    assert payload['summary']['hot_score'] == opportunity.hot_score
    assert all(edge['relation_type'] == 'observed' for edge in payload['observed_edges'])
    for before, after in zip(original[1].__dict__.values(), analysis.__dict__.values()):
        if isinstance(before, pd.DataFrame):
            pd.testing.assert_frame_equal(before, after)
    pd.testing.assert_frame_equal(original[0].segmented, snapshot.segmented)
    pd.testing.assert_frame_equal(original[2].opportunities, view.opportunities)


@pytest.mark.parametrize('cap', [0, 1, 3, 20, 30, 40, 50, 75, 100, 180])
def test_sampling_does_not_change_gap_or_scores_and_is_deterministic(graph_case, cap):
    full = build(graph_case, mode='Market Gap', focus=False, cap=180)
    sample = build(graph_case, mode='Market Gap', focus=False, cap=cap)
    assert len([n for n in sample['nodes'] if n['node_type'] == 'product']) <= cap
    assert sample['market_rows'] == full['market_rows']
    ids = {n['id'] for n in sample['nodes']}
    expected = [e for e in full['observed_edges'] if e['from'] in ids and e['to'] in ids]
    assert sample['observed_edges'] == expected
    graph_case[0].segmented = graph_case[0].segmented.sample(frac=1, random_state=8)
    graph_case[0].profiles = graph_case[0].profiles.sample(frac=1, random_state=9)
    assert build(graph_case, mode='Market Gap', focus=False, cap=cap) == sample


def test_gap_audit_is_not_hidden_by_ready_filter(graph_case):
    payload = build(graph_case, mode='Market Gap', focus=False)
    assert {row['status'] for row in payload['market_rows']} == {'ready', 'low_interest'}
    cold = next(row for row in payload['market_rows'] if row['status'] == 'low_interest')
    assert cold['is_blind_spot'] and not cold['is_actionable_gap']
    focused = build(graph_case, mode='Market Gap', selected_id=cold['market_id'])
    assert not focused['opportunity_edges']


def test_priority_fallback_keeps_selected_market_and_recovers(graph_case):
    snapshot, analysis, view, *_ = graph_case
    cold = view.markets.loc[view.markets.community_id.eq('c0')].iloc[0]
    fallback = build(graph_case, selected_id=cold.market_id)
    assert fallback['context']['mode'] == 'Market Overview'
    assert fallback['context']['requested_mode'] == 'Priority Opportunity'
    assert fallback['summary']['market_id'] == cold.market_id
    assert fallback['context']['fallback_reason'] and not fallback['opportunity_edges']
    assert build(graph_case)['context']['mode'] == 'Priority Opportunity'
    empty = build(graph_case, selected_id=None)
    assert empty['context']['mode'] == 'Market Overview' and empty['sampling']['cap'] == 50


def test_ready_without_recommendations_keeps_priority(graph_case):
    snapshot, analysis, view, *_ = graph_case
    view = replace(view, recommendations=view.recommendations.iloc[:0])
    result = build((snapshot, analysis, view, *graph_case[3:]))
    assert result['context']['mode'] == 'Priority Opportunity'
    assert not result['opportunity_edges'] and result['summary']


def test_hotspot_uses_v2_eligibility_and_outside_focus_is_empty(graph_case):
    hot = build(graph_case, mode='Market Hotspot', focus=False)
    assert {r['market_id'] for r in hot['market_rows']} == set(graph_case[1].markets.loc[graph_case[1].markets.is_hot, 'market_id'])
    cold = graph_case[2].markets.iloc[0].market_id
    focused = build(graph_case, mode='Market Hotspot', selected_id=cold)
    assert not focused['market_rows'] and focused['context']['notice']
    gap = build(graph_case, mode='Market Gap', selected_id=cold)
    for key in ('gap_severity', 'target_share', 'peer_median_share', 'review_coverage'):
        assert focused['summary'][key] == gap['summary'][key]


def test_proposed_edges_never_affect_observed_degree(graph_case):
    with_overlay = build(graph_case)
    without = build(graph_case, show_opportunities=False)
    assert with_overlay['observed_edges'] == without['observed_edges']
    assert [(n['id'], n.get('degree')) for n in with_overlay['nodes']] == [(n['id'], n.get('degree')) for n in without['nodes']]
    assert not without['opportunity_edges']


@pytest.mark.parametrize('mutation', ['price', 'missing_edge', 'category'])
def test_stale_distribution_evidence_is_rejected(graph_case, mutation):
    from src.evaluation_demo.market_graph_data import read_graph_evidence
    snapshot, _, _, path, listings = graph_case
    graph = nx.read_gexf(path)
    if mutation == 'price':
        graph['Peer']['0-0']['price_median'] += 1
    elif mutation == 'missing_edge':
        graph.remove_edge('Peer', '0-0')
    else:
        graph.nodes['0-0']['category'] = 'smartphone'
    nx.write_gexf(graph, path)
    with pytest.raises(ValueError):
        read_graph_evidence(path, listings, snapshot.segmented, 'laptop', file_hash(listings))


def test_observed_price_is_median_not_mean(graph_case):
    from src.evaluation_demo.market_graph_data import read_graph_evidence
    snapshot, _, _, path, listings = graph_case
    rows = [json.loads(line) for line in listings.read_text().splitlines()]
    source = next(row for row in rows if row['canonical_product_id'] == '0-0')
    rows = [row for row in rows if row['canonical_product_id'] != '0-0']
    rows.extend({**source, 'listing_record_id': f'price-{i}', 'price_vnd': price}
                for i, price in enumerate([10, 10, 100]))
    listings.write_text(''.join(json.dumps(row)+'\n' for row in rows))
    graph = nx.read_gexf(path)
    graph['Peer']['0-0'].update(price_min=10.0, price_median=10.0, listing_count=3)
    nx.write_gexf(graph, path)
    evidence = read_graph_evidence(path, listings, snapshot.segmented, 'laptop', file_hash(listings))
    assert evidence['graph']['Peer']['0-0']['price_median'] == 10
    graph['Peer']['0-0']['price_median'] = 40.0  # The arithmetic mean would misstate this evidence.
    nx.write_gexf(graph, path)
    with pytest.raises(ValueError, match='Giá'):
        read_graph_evidence(path, listings, snapshot.segmented, 'laptop', file_hash(listings))


def test_invalid_context_and_recommendation_membership_are_rejected(graph_case):
    with pytest.raises(ValueError):
        build((graph_case[0], replace(graph_case[1], snapshot_id='other'), *graph_case[2:]))
    graph_case[2].recommendations.loc[:, 'status'] = 'already_present'
    with pytest.raises(ValueError):
        build(graph_case)


def test_legacy_export_never_exceeds_budget_and_labels_median(tmp_path):
    from src.market_graph.gaps_and_reports import export_pyvis_bipartite
    import re
    graph = nx.Graph()
    for i in range(5):
        graph.add_node(f'R{i}', node_type='retailer')
        graph.add_node(f'P{i}', node_type='product', label=f'Product {i}', price_median=10e6)
        graph.add_edge(f'R{i}', f'P{i}')
    path = tmp_path/'source.gexf'
    nx.write_gexf(graph, path)
    for cap in [0, 1, 3]:
        output = export_pyvis_bipartite(path, tmp_path, output_name=f'report{cap}.html', max_products=cap)
        text = output.read_text()
        nodes = json.loads(re.search(r'nodes = new vis.DataSet\((\[.*?\])\);', text).group(1))
        assert sum(n['shape'] == 'dot' for n in nodes) <= cap
        if cap:
            assert any('Giá trung vị' in n.get('title', '') for n in nodes)


def test_lazy_gate_does_not_read_graph_until_enabled(graph_case, monkeypatch):
    from streamlit.testing.v1 import AppTest
    from src.evaluation_demo import market_graph_view as renderer
    calls = []

    def unavailable(*args, **kwargs):
        calls.append(1)
        raise FileNotFoundError('fixture-missing.gexf')

    for name in ('graph_signature', 'cached_evidence', 'cached_payload', 'graph_html',
                 'graph_asset_signature', 'inline_graph_assets'):
        monkeypatch.setattr(renderer, name, unavailable)
    if hasattr(renderer.st, 'iframe'):
        monkeypatch.setattr(renderer.st, 'iframe', unavailable)
    monkeypatch.setattr(renderer.components, 'html', unavailable)
    # Pass the fixture through an importable module, without serializing credentials or real data.
    monkeypatch.setattr(renderer, '_test_case', graph_case, raising=False)
    app = AppTest.from_string(
        'from src.evaluation_demo import market_graph_view as r\n'
        's,a,v,*_=r._test_case\n'
        'r.render_market_graph(s,a,v,"Target","laptop",v.opportunities.iloc[0].market_id)\n',
        default_timeout=20,
    ).run()
    assert not app.exception and calls == []
    assert app.toggle(key='tv4_graph_enabled').value is False
    app.toggle(key='tv4_graph_enabled').set_value(True).run()
    assert not app.exception and app.warning and len(calls) == 1
    app.toggle(key='tv4_graph_enabled').set_value(False).run()
    assert len(calls) == 1 and not app.exception
    app.toggle(key='tv4_graph_enabled').set_value(True).run()
    assert app.checkbox(key='tv4_graph_focus').value is True
    app.selectbox(key='tv4_graph_mode').select('Market Gap').run()
    app.checkbox(key='tv4_graph_focus').set_value(False).run()
    app.toggle(key='tv4_graph_enabled').set_value(False).run()
    app.toggle(key='tv4_graph_enabled').set_value(True).run()
    assert app.selectbox(key='tv4_graph_mode').value == 'Market Gap'
    assert app.checkbox(key='tv4_graph_focus').value is False


def test_custom_embed_has_no_external_assets_and_escapes_payload(graph_case):
    from bs4 import BeautifulSoup
    from src.evaluation_demo.market_graph_view import graph_html
    payload = build(graph_case)
    payload['nodes'][0]['label'] = '</script><script>alert("bad")</script>'
    document = graph_html(payload)
    soup = BeautifulSoup(document, 'html.parser')
    assert not soup.select('script[src], link[href]')
    assert json.loads(soup.select_one('#graph-data').string)['nodes'][0]['label'].startswith('</script>')
    assert len([tag for tag in soup.select('script') if tag.get('id') == 'graph-data']) == 1
    assert 'height:100vh' in document


def test_unknown_target_coverage_never_becomes_gap(graph_case):
    from src.evaluation_demo.market_decision_data import catalog_coverage
    snapshot, _, _, path, listings = graph_case
    snapshot.profiles.loc[snapshot.profiles.seller_name.eq('Target'), 'category'] = 'smartphone'
    snapshot.coverage = catalog_coverage(snapshot.segmented, snapshot.profiles)
    analysis = analyze_markets(snapshot.segmented, snapshot.profiles, audience='retailer', target_retailer='Target',
                               category='laptop', snapshot_id='fixture')
    view = market_view(analysis, snapshot.coverage, 'Target')
    payload = build((snapshot, analysis, view, path, listings), mode='Market Gap', focus=False)
    assert all(r['status'] == 'unknown_coverage' and not r['is_blind_spot'] and r['gap_severity'] is None
               for r in payload['market_rows'])
    assert not payload['available_opportunity_edges']
    hot = build((snapshot, analysis, view, path, listings), mode='Market Hotspot', focus=False)
    assert len(hot['market_rows']) == 2


def test_observed_canonical_edge_can_coexist_with_new_configuration_proposal(graph_case):
    snapshot, _, _, path, listings = graph_case
    # Target has 32 GB; the proposed peer configuration has 16 GB, under the same canonical ID.
    target = snapshot.profiles.loc[snapshot.profiles.listing_record_id.eq('3-0')].iloc[0].to_dict()
    target.update(listing_record_id='target-config32', seller_name='Target', ram_gb=32)
    snapshot.profiles = pd.concat([snapshot.profiles, pd.DataFrame([target])], ignore_index=True)
    snapshot.coverage = catalog_coverage(snapshot.segmented, snapshot.profiles)
    graph = nx.read_gexf(path)
    graph.add_edge('Target', '3-0', price_min=target['price_vnd'], price_median=target['price_vnd'], listing_count=1)
    nx.write_gexf(graph, path)
    listings.write_text(''.join(json.dumps(r)+'\n' for r in snapshot.profiles.to_dict('records')))
    snapshot.inputs['market/canonical_listings.jsonl'] = file_hash(listings)
    analysis = analyze_markets(snapshot.segmented, snapshot.profiles, audience='retailer', target_retailer='Target', snapshot_id='fixture')
    view = market_view(analysis, snapshot.coverage, 'Target')
    selected = view.markets.loc[view.markets.community_id.eq('c3')].iloc[0].market_id
    payload = build((snapshot, analysis, view, path, listings), selected_id=selected)
    edge = next(e for e in payload['opportunity_edges'] if e['to'] == 'product:3-0')
    assert edge['candidate']['novelty_status'] == 'eligible_new_configuration'
    assert edge['candidate']['ram_gb'] == 16
    assert any(e['from'] == edge['from'] and e['to'] == edge['to'] for e in payload['observed_edges'])
    assert next(n for n in payload['nodes'] if n['id'] == 'product:3-0')['degree'] == 2


def test_low_degree_recommendation_is_retained_before_non_recommended_hub(graph_case):
    full = build(graph_case)
    first = full['opportunity_edges'][0]
    small = build(graph_case, cap=1)
    assert small['opportunity_edges'][0]['candidate_id'] == first['candidate_id']
    assert small['sampling']['omitted_recommendations'] > 0
    assert small['summary'] == full['summary']


def test_json_unknowns_and_content_hash_mismatch_are_explicit(graph_case):
    from src.evaluation_demo.market_graph_data import json_safe, read_graph_evidence
    assert json_safe({'missing': float('nan'), 'infinite': float('inf'), 'zero': 0, 'pd': pd.NA}) == {
        'missing': None, 'infinite': None, 'zero': 0, 'pd': None}
    snapshot, _, _, path, listings = graph_case
    before = listings.stat()
    listings.write_text(listings.read_text().replace('8000000.0', '9000000.0'))
    import os
    os.utime(listings, ns=(before.st_atime_ns, before.st_mtime_ns))
    with pytest.raises(ValueError, match='snapshot'):
        read_graph_evidence(path, listings, snapshot.segmented, 'laptop', snapshot.inputs['market/canonical_listings.jsonl'])


def test_summary_and_view_cannot_silently_change_business_scores(graph_case):
    graph_case[2].markets.loc[:, 'hot_score'] = 0
    with pytest.raises(ValueError):
        build(graph_case)


@pytest.mark.parametrize('column', ['hot_status', 'is_hot', 'market_id'])
def test_legacy_or_partial_market_contract_is_rejected(graph_case, column):
    broken = replace(graph_case[1], markets=graph_case[1].markets.drop(columns=[column]))
    with pytest.raises(ValueError, match='V2'):
        build((graph_case[0], broken, *graph_case[2:]))


def test_malformed_gexf_has_recoverable_validation_error(graph_case):
    from src.evaluation_demo.market_graph_data import read_graph_evidence
    snapshot, _, _, path, listings = graph_case
    path.write_text('<broken graph')
    with pytest.raises(ValueError, match='GEXF'):
        read_graph_evidence(path, listings, snapshot.segmented, 'laptop', file_hash(listings))


def test_filtered_priority_fallback_does_not_resurrect_hidden_recommendations(graph_case):
    snapshot, analysis, view, *paths = graph_case
    selected = view.opportunities.iloc[0].market_id
    filtered = replace(view, opportunities=view.opportunities.iloc[:0], recommendations=view.recommendations.iloc[:0])
    result = build((snapshot, analysis, filtered, *paths), selected_id=selected)
    assert result['context']['fallback_reason']
    assert not result['available_opportunity_edges']
    assert all(not n.get('recommendations') for n in result['nodes'])


def test_graph_summary_uses_plain_language_without_gap_severity_or_peer_median():
    from streamlit.testing.v1 import AppTest
    app = AppTest.from_string(
        'from src.evaluation_demo.market_graph_view import render_summary\n'
        'render_summary(dict(segment_label="Laptop", hot_score=80, gap_severity=.5, '
        'review_coverage=.8, target_share=.1, peer_median_share=.2, display_rank=2))\n'
    ).run()
    assert not app.exception
    text = ' '.join(c.value for c in app.caption)
    assert 'Mức quan tâm' in text and '#2' in text
    assert not any(term in text for term in ['Gap Severity', 'Review coverage', 'peer', 'trung vị', 'Catalog'])
