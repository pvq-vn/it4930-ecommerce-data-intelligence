"""Retailer decisions: plain-language opportunities and observed product prices."""

import pandas as pd
import streamlit as st

from demo_data import load_demo_data, load_demo_model
from market_decision_data import KINDS, analyze_snapshot, input_signature, load_snapshot, market_view
from market_charts import render_opportunity_map, render_segment_details
from market_data import load_jaccard_matrix, load_retailer_stats
from src.evaluation_demo.market_graph_view import render_market_graph
from src.evaluation_demo.market_labels import KPI_LABELS, KIND_LABELS, segment_title, status_label
from src.evaluation_demo.streamlit_compat import STRETCH_KW
from market_opportunity_data import BENCHMARK_PATH, download_csv, estimate_candidate


CATEGORIES = {'laptop': 'Laptop', 'smartphone': 'Điện thoại'}
NOVELTY = {'eligible_new_model': 'Dòng máy mới', 'eligible_new_configuration': 'Cấu hình bổ sung'}


def money(value):
    return f'{value:,.0f}'.replace(',', '.') + ' đ' if pd.notna(value) else 'Chưa có giá'


def opportunity_label(row):
    if row['opportunity_type'] == 'gap':
        return 'Được quan tâm · ' + ('Chưa có dòng máy' if row['is_blind_spot'] else 'Còn ít lựa chọn')
    return 'Được quan tâm'


@st.cache_resource(show_spinner=False)
def pricing_splits():
    # Compatibility helper for existing callers; the TV4 screen no longer requests model prices.
    return load_demo_data()


@st.cache_resource(show_spinner=False, max_entries=4)
def pricing_model(category, fingerprint):
    return load_demo_model(category, 'lgbm')


@st.cache_data(show_spinner=False, max_entries=128)
def cached_prices(rows, target, category, fingerprint, snapshot_id):
    """Only visible configurations are priced; no session-dependent data is cached."""
    results = {}
    try:
        model = pricing_model(category, fingerprint)
        split = pricing_splits()[category]
        benchmark = pd.read_csv(BENCHMARK_PATH)
    except (OSError, ValueError, RuntimeError, ImportError, SystemExit) as exc:
        return {cid: {'pricing_status': 'not_estimated', 'pricing_error': str(exc)} for cid in rows.candidate_id}
    for row in rows.to_dict('records'):
        try:
            results[row['candidate_id']] = estimate_candidate(row, target, 'lgbm', split, model, benchmark)
        except (OSError, ValueError, RuntimeError, ImportError, SystemExit) as exc:
            results[row['candidate_id']] = {'pricing_status': 'not_estimated', 'pricing_error': str(exc)}
    return results


def filter_controls(retailers):
    a, b, c = st.columns([1, 1, 1])
    target = a.selectbox('Nhà bán lẻ mục tiêu', retailers,
                         index=retailers.index('Viettel') if 'Viettel' in retailers else 0, key='market_target')
    category = b.selectbox('Ngành hàng', list(CATEGORIES), format_func=CATEGORIES.get, key='market_category')
    kind = c.selectbox('Loại cơ hội', KINDS, format_func=KIND_LABELS.get, key='market_kind')
    a, b, c = st.columns(3)
    low = a.number_input('Giá từ (triệu đồng)', min_value=0.0, value=0.0, step=1.0, key='market_price_min') * 1e6
    high = b.number_input('Giá đến (triệu đồng; 0 = không giới hạn)', min_value=0.0, value=0.0,
                          step=1.0, key='market_price_max') * 1e6
    top_k = c.selectbox('Số mẫu máy đề xuất', [3, 5, 10], index=1, key='market_top_k')
    return target, category, kind, low, high or None, top_k


def opportunity_table(opportunities, markets):
    st.markdown('### 01 — Cơ hội kinh doanh ưu tiên')
    st.caption('Ưu tiên phân khúc được quan tâm và còn thiếu dòng máy trong danh mục của bạn.')
    if opportunities.empty:
        st.info('Chưa có cơ hội đủ bằng chứng với bộ lọc này. Xem bản đồ và chất lượng dữ liệu bên dưới.')
    if markets.empty:
        st.session_state.pop('market_gap', None)
        return None
    display = pd.DataFrame({
        'Hạng': opportunities.display_rank, 'Phân khúc': opportunities.segment_label.map(segment_title),
        'Khoảng giá': [f'{money(r.price_min)} – {money(r.price_max)}' for r in opportunities.itertuples()],
        'Loại cơ hội': [opportunity_label(r) for r in opportunities.to_dict('records')],
        'Mức quan tâm (/100)': opportunities.hot_score.round(1),
        'Mẫu đề xuất': opportunities.recommendation_count,
    })
    if not display.empty:
        st.dataframe(display, hide_index=True, **STRETCH_KW)
    st.caption('Mức quan tâm dựa trên đánh giá đã thu thập, không phải số lượng bán ra.')
    choices = opportunities.set_index('market_id').segment_label.map(segment_title).to_dict()
    for row in markets.loc[~markets.market_id.isin(choices)].itertuples():
        choices[row.market_id] = segment_title(row.segment_label) + ' · chưa có cơ hội phù hợp bộ lọc'
    if st.session_state.get('market_gap') not in choices:
        st.session_state.pop('market_gap', None)
    mid = st.selectbox('Chọn cơ hội / phân khúc', list(choices), format_func=choices.get, key='market_gap')
    ready = opportunities.loc[opportunities.market_id.eq(mid)]
    if not ready.empty:
        selected = ready.iloc[0]
        st.write(f'**{segment_title(selected.segment_label)}** — {opportunity_label(selected)}')
    else:
        selected = markets.loc[markets.market_id.eq(mid)].iloc[0].copy()
        selected['opportunity_id'] = None
        st.info(f'{segment_title(selected.segment_label)}: chưa có cơ hội phù hợp bộ lọc. '
                f'{status_label(selected.hot_status)}.')
    return selected


def product_recommendations(rows, target, category, snapshot_id):
    st.markdown('### 02 — Sản phẩm đề xuất')
    if rows.empty:
        st.info('Chưa có sản phẩm đủ điều kiện trong khoảng giá đã chọn. Thử đổi khoảng giá hoặc phân khúc.')
        return
    rows = rows.sort_values('rank').reset_index(drop=True)
    # No model loading/inference is needed for this screen. Keep the legacy
    # CSV schema through download_csv, with its explicit unpriced state.
    st.session_state['market_prices'] = {}
    display = pd.DataFrame({
        'Hạng': rows['rank'],
        'Sản phẩm': rows.brand + ' ' + rows.model_clean,
        'Giá tại nguồn': rows.price_vnd.map(money),
        'Nơi đang bán': rows.seller_name,
        'CPU': rows.cpu_model,
        'RAM (GB)': rows.ram_gb, 'Bộ nhớ (GB)': rows.storage_gb,
        'Mức phù hợp (/100)': rows.fit_score.round(1),
        'Bổ sung gì?': rows.novelty_status.map(NOVELTY),
    })
    if category == 'laptop':
        display.insert(5, 'GPU', rows.gpu_model.fillna('Chưa có thông tin'))
    st.dataframe(display, hide_index=True, **STRETCH_KW)
    st.caption('Giá tại nguồn là giá ghi nhận khi thu thập dữ liệu. Mức phù hợp đánh giá cấu hình, không dự báo khả năng bán được.')
    exported = rows.assign(snapshot_id=snapshot_id)
    st.download_button('Tải sản phẩm đề xuất (CSV)', download_csv(exported, {}, target, 'lgbm'),
                       file_name='san_pham_de_xuat.csv', mime='text/csv', key='market_download')


def render_market_tab():
    st.subheader('Cơ hội kinh doanh')
    st.write('Chọn nhà bán lẻ và phân khúc để tìm dòng máy hoặc cấu hình có thể bổ sung vào danh mục.')
    st.session_state['market_prices'] = {}
    st.session_state.pop('market_price_result', None)
    try:
        signature = input_signature()
        with st.spinner('Đang đọc bằng chứng thị trường…'):
            snapshot = load_snapshot(signature)
    except (OSError, ValueError, KeyError) as exc:
        st.warning(f'Chưa đọc được dữ liệu thị trường. {exc}')
        st.caption('Cần segmented, listing gốc, cleaned/processed, crosswalk và benchmark của hai ngành hàng; xem hướng dẫn demo.')
        return
    retailers = sorted(snapshot.profiles.seller_name.dropna().unique())
    if not retailers:
        st.info('Dữ liệu chưa có nhà bán lẻ để phân tích.')
        return
    target, category, kind, low, high, top_k = filter_controls(retailers)
    if high is not None and low > high:
        st.info('Giá từ cần nhỏ hơn hoặc bằng giá đến.')
        return
    with st.spinner('Đang tìm cơ hội phù hợp…'):
        try:
            analysis = analyze_snapshot(signature, target, category, low, high, top_k)
        except (OSError, ValueError, KeyError) as exc:
            st.warning(f'Chưa phân tích được dữ liệu thị trường. {exc}')
            return
    view = market_view(analysis, snapshot.coverage, target, price_min=low, price_max=high, kind=kind)
    for column, key in zip(st.columns(4), KPI_LABELS):
        column.metric(KPI_LABELS[key], view.kpis[key])
    st.caption('Các số liệu theo bộ lọc hiện tại. Một sản phẩm có thể được đề xuất ở nhiều phân khúc.')
    if view.markets.target_share.isna().all() and not view.markets.empty:
        st.info('Chưa đủ dữ liệu danh mục của nhà bán lẻ trong ngành hàng này để kết luận cần bổ sung sản phẩm nào.')
    selected = opportunity_table(view.opportunities, view.markets)
    rows = view.recommendations.loc[view.recommendations.opportunity_id.eq(selected.opportunity_id)] if selected is not None else view.recommendations.iloc[:0]
    product_recommendations(rows, target, category, snapshot.snapshot_id)
    community_id = render_opportunity_map(view, analysis, snapshot.coverage, target, category, selected)
    render_segment_details(snapshot, view, target, category, community_id, low, high)
    render_technical_details(snapshot, analysis, category, view, target, selected.market_id if selected is not None else None)


def render_technical_details(snapshot, analysis, category, view, target, selected_id):
    with st.expander(f'05 — Cấu trúc thị trường · Nhà bán lẻ – Sản phẩm chuẩn ({CATEGORIES[category]})'):
        render_market_graph(snapshot, analysis, view, target, category, selected_id)
        st.caption('Thống kê và Jaccard bên dưới dùng toàn ngành hàng trong snapshot, '
                   'độc lập với mẫu Graph và phân khúc đang chọn.')
        stats = load_retailer_stats(category)
        if not stats.empty:
            st.markdown('**Danh mục của các nhà bán lẻ**')
            st.dataframe(stats[['retailer', 'total_canonical_products', 'exclusive_count', 'competitive_count']].rename(columns={
                'retailer': 'Nhà bán lẻ', 'total_canonical_products': 'Số sản phẩm',
                'exclusive_count': 'Sản phẩm chỉ ghi nhận tại đây',
                'competitive_count': 'Sản phẩm có ở nhiều nơi bán',
            }), hide_index=True, **STRETCH_KW)
        jaccard = load_jaccard_matrix(category)
        if not jaccard.empty:
            st.markdown('**Mức trùng lặp sản phẩm giữa các nhà bán lẻ (%)**')
            for col in jaccard.columns[1:]:
                jaccard[col] = (pd.to_numeric(jaccard[col], errors='coerce') * 100).round(2)
            st.dataframe(jaccard, hide_index=True, **STRETCH_KW)
    with st.expander('06 — Phương pháp và chất lượng dữ liệu'):
        st.write('Phân khúc được nhóm theo cấu hình và khoảng giá. Mức quan tâm dựa trên đánh giá đã thu thập. '
                 'Cơ hội bổ sung cần có cả sự quan tâm và khoảng trống trong danh mục. '
                 'Cấu hình và giá tại nguồn được lấy từ cùng một bản ghi sản phẩm.')
        st.caption(f'Mã dữ liệu: {snapshot.snapshot_id}. Không có thời điểm khảo sát thống nhất. '
                   'Nguồn dữ liệu được kiểm tra trước khi phân tích.')
        st.json({'Mã dữ liệu': snapshot.snapshot_id, 'Tệp nguồn và mã kiểm tra': snapshot.inputs})
        st.dataframe(analysis.markets[['segment_label', 'hot_status', 'review_coverage', 'signal_source_count']].assign(
                         segment_label=analysis.markets.segment_label.map(segment_title),
                         hot_status=analysis.markets.hot_status.map(status_label),
                         review_coverage=analysis.markets.review_coverage.map(lambda v: f'{v:.0%}' if pd.notna(v) else 'Chưa đủ dữ liệu')).rename(columns={
                             'segment_label': 'Phân khúc', 'hot_status': 'Tình trạng dữ liệu',
                             'review_coverage': 'Tỷ lệ dòng máy có đánh giá', 'signal_source_count': 'Số nguồn đánh giá'}),
                     hide_index=True, **STRETCH_KW)
