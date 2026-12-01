"""Charts must not invent coordinates or mix incompatible benchmark metrics."""

import pandas as pd


def test_segment_titles_translate_display_terms_without_changing_mode_ids():
    from src.evaluation_demo.market_labels import segment_title, MODE_LABELS
    from src.evaluation_demo.market_graph_data import MODES
    assert segment_title('Smartphone Niche <10M') == 'Điện thoại nhóm khác dưới 10 triệu'
    assert segment_title('Laptop 14-43M (ASUS, Lenovo)') == 'Laptop 14-43 triệu (ASUS, Lenovo)'
    assert set(MODE_LABELS) == set(MODES)


def test_map_keeps_missing_evidence_separate_from_real_zero():
    from src.evaluation_demo.market_charts import opportunity_map_data

    markets = pd.DataFrame([
        dict(market_id='a', target_share=0, peer_median_share=.1, model_count=5, retailer_count=2, hot_score=80, is_actionable_gap=True, is_hot=True),
        dict(market_id='b', target_share=.1, peer_median_share=0, model_count=5, retailer_count=2, hot_score=90, is_actionable_gap=False, is_hot=True),
        dict(market_id='c', target_share=.1, peer_median_share=.1, model_count=5, retailer_count=2, hot_score=None, is_actionable_gap=False, is_hot=False),
        dict(market_id='d', target_share=.1, peer_median_share=.1, model_count=5, retailer_count=2, hot_score=0, is_actionable_gap=False, is_hot=False),
        dict(market_id='e', target_share=None, peer_median_share=.1, model_count=5, retailer_count=2, hot_score=80, is_actionable_gap=False, is_hot=True),
    ])
    plotted, omitted = opportunity_map_data(markets, 'a')
    assert plotted.market_id.tolist() == ['a', 'b', 'd', 'e']
    assert plotted.model_count.tolist() == [5]*4
    assert plotted.hot_score.tolist() == [80, 90, 0, 80]
    assert plotted.selected.tolist() == [True, False, False, False]
    assert set(omitted.market_id) == {'c'}
    assert omitted.exclusion_reason.notna().all()


def test_coverage_chart_uses_peer_median_not_count_or_mean():
    from src.evaluation_demo.market_charts import coverage_chart_data

    coverage = pd.DataFrame([dict(category='laptop', community_id='c1', seller_name=seller, share=share)
                             for seller, share in [('Target', .02), ('A', .1), ('B', .2), ('C', .9)]])
    table = coverage_chart_data(coverage, 'Target', 'laptop', 'c1')
    assert table.share.tolist() == [.02, .2]
    unknown = coverage_chart_data(coverage, 'Missing', 'laptop', 'c1')
    assert pd.isna(unknown.share.iloc[0])


def test_zero_coverage_has_finite_nonzero_axis_without_inventing_share():
    from src.evaluation_demo.market_charts import coverage_bar_chart

    data = pd.DataFrame({'Nhà bán lẻ': ['Target', 'Trung vị đối thủ'], 'share': [0.0, 0.0]})
    spec = coverage_bar_chart(data).to_dict()
    lower, upper = spec['encoding']['x']['scale']['domain']
    assert lower == 0 and upper > lower
    assert spec['encoding']['x']['stack'] is None
    assert data.share.tolist() == [0.0, 0.0]


def test_scatter_uses_observed_cpu_same_metric_and_budget():
    from src.evaluation_demo.market_charts import performance_scatter_data

    segmented = pd.DataFrame([dict(canonical_product_id=str(i), community_id='c1', category='laptop') for i in range(5)])
    profiles = pd.DataFrame([
        dict(canonical_product_id=str(i), category='laptop', price_vnd=10e6+i*1e6,
             cpu_score=100+i, cpu_metric=metric, cpu_benchmark_status=status, model_clean=f'M{i}', brand='Acer')
        for i, metric, status in [(0, 'GB5', 'verified'), (1, 'GB5', 'verified'),
                                  (2, 'GB4', 'verified'), (3, 'GB5', 'missing_score'), (4, 'GB5', 'verified')]
    ])
    points, omitted, metric = performance_scatter_data(segmented, profiles, 'laptop', 'c1', price_max=13e6)
    assert points.model_clean.tolist() == ['M0', 'M1']
    assert omitted == 2 and metric == 'GB5'
    assert points.selected.all()
