"""Explanatory charts with explicit missing-evidence handling."""

import json

import altair as alt
import pandas as pd
import streamlit as st

from src.evaluation_demo.market_labels import segment_title, status_label
from src.evaluation_demo.streamlit_compat import CHART_KW, STRETCH_KW


def opportunity_map_data(markets, selected_id=None):
    data = markets.copy()
    data['share_ratio'] = data.target_share / data.peer_median_share.where(data.peer_median_share.gt(0))
    data['selected'] = data.market_id.eq(selected_id)
    data['group'] = 'Phân khúc khác'
    data.loc[data.is_hot, 'group'] = 'Được quan tâm'
    data.loc[data.is_actionable_gap, 'group'] = 'Cơ hội bổ sung'
    data['exclusion_reason'] = ''
    data.loc[data.hot_score.isna(), 'exclusion_reason'] = 'Chưa đủ dữ liệu đánh giá mức quan tâm'
    valid = data.exclusion_reason.eq('')
    return data.loc[valid].copy(), data.loc[~valid].copy()


def coverage_chart_data(coverage, target, category, community_id):
    data = coverage.loc[coverage.category.eq(category) & coverage.community_id.eq(community_id)]
    selected = data.loc[data.seller_name.eq(target), 'share']
    peer = data.loc[~data.seller_name.eq(target), 'share']
    return pd.DataFrame({'Nhà bán lẻ': [target, 'Trung vị đối thủ'],
                         'share': [selected.iloc[0] if len(selected) else None, peer.median() if len(peer) else None]})


def performance_scatter_data(segmented, profiles, category, community_id=None, *, price_min=0, price_max=None):
    members = profiles.loc[profiles.category.eq(category)].merge(
        segmented.loc[segmented.category.eq(category), ['canonical_product_id', 'community_id']],
        on='canonical_product_id', validate='many_to_one')
    members = members.loc[members.price_vnd.ge(price_min) & members.price_vnd.le(price_max if price_max is not None else float('inf'))]
    usable = members.loc[members.cpu_benchmark_status.eq('verified') & members.cpu_score.gt(0) & members.cpu_metric.notna()]
    counts = usable.cpu_metric.value_counts()
    metric = sorted(counts.index, key=lambda key: (-counts[key], key))[0] if len(counts) else None
    points = usable.loc[usable.cpu_metric.eq(metric)].copy()
    points['selected'] = points.community_id.eq(community_id)
    points['price_million'] = points.price_vnd / 1e6
    return points, len(members) - len(points), metric


def _chart(data):
    # Inline values avoid Altair's default 5k-row limit without changing global settings.
    return alt.Chart(alt.Data(values=json.loads(data.to_json(orient='records'))))


def _style_market_chart(chart):
    dark = bool(st.session_state.get('dark_mode_toggle', False))
    if dark:
        return (
            chart.configure(background='#131E33')
            .configure_view(stroke=None, fill='#131E33')
            .configure_axis(labelColor='#CBD5E1', titleColor='#E2E8F0', gridColor='#253652',
                            domainColor='#3B5175', tickColor='#3B5175')
            .configure_legend(labelColor='#CBD5E1', titleColor='#E2E8F0')
            .configure_title(color='#F1F5F9')
        )
    return (
        chart.configure(background='#FFFFFF')
        .configure_view(stroke=None, fill='#FFFFFF')
        .configure_axis(labelColor='#334155', titleColor='#152C47', gridColor='#E2E8F0',
                        domainColor='#CBD5E1', tickColor='#CBD5E1')
        .configure_legend(labelColor='#334155', titleColor='#152C47')
        .configure_title(color='#152C47')
    )


def coverage_bar_chart(comparison):
    # An all-zero comparison is valid data, but must not produce a degenerate axis.
    upper = max(.01, float(comparison.share.max()) * 1.1)
    return _chart(comparison).mark_bar(color='#196A9F').encode(
        x=alt.X('share:Q', title='Tỷ trọng model trong toàn catalog ngành hàng', stack=None,
                scale=alt.Scale(domain=[0, upper]), axis=alt.Axis(format='.0%')),
        y=alt.Y('Nhà bán lẻ:N', sort=None, title=None),
        tooltip=['Nhà bán lẻ:N', alt.Tooltip('share:Q', format='.2%')]).properties(height=130)


def render_opportunity_map(view, analysis, coverage, target, category, selected):
    st.markdown('### 03 — Bản đồ cơ hội thị trường')
    selected_id = selected.market_id if selected is not None else None
    plotted, omitted = opportunity_map_data(view.markets, selected_id)
    if plotted.empty:
        st.info('Chưa có phân khúc đủ dữ liệu để đặt lên bản đồ cơ hội.')
    else:
        plotted['segment_label'] = plotted.segment_label.map(segment_title)
        plotted['opportunity_score'] = plotted.market_id.map(view.opportunities.set_index('market_id').opportunity_score)
        dark = bool(st.session_state.get('dark_mode_toggle', False))
        selected_stroke = '#F8FAFC' if dark else '#152B36'
        default_stroke = '#1E293B' if dark else 'white'
        rule_color = '#94A3B8' if dark else '#63727A'
        bubbles = _chart(plotted).mark_circle(opacity=.8).encode(
            x=alt.X('model_count:Q', title='Số dòng máy trong phân khúc', scale=alt.Scale(zero=True)),
            y=alt.Y('hot_score:Q', title='Mức quan tâm (/100)', scale=alt.Scale(domain=[0, 100])),
            size=alt.Size('retailer_count:Q', title='Số nhà bán lẻ', scale=alt.Scale(range=[60, 800])),
            color=alt.Color('group:N', title='Loại phân khúc', scale=alt.Scale(
                domain=['Cơ hội bổ sung', 'Được quan tâm', 'Phân khúc khác'], range=['#CE572E', '#196A9F', '#87969C'])),
            stroke=alt.condition('datum.selected', alt.value(selected_stroke), alt.value(default_stroke)),
            strokeWidth=alt.condition('datum.selected', alt.value(3), alt.value(1)),
            tooltip=[alt.Tooltip('segment_label:N', title='Phân khúc'),
                     alt.Tooltip('group:N', title='Cơ hội'),
                     alt.Tooltip('price_min:Q', title='Giá từ', format=',.0f'),
                     alt.Tooltip('price_max:Q', title='Giá đến', format=',.0f'),
                     alt.Tooltip('model_count:Q', title='Số dòng máy'),
                     alt.Tooltip('retailer_count:Q', title='Số nhà bán lẻ'),
                     alt.Tooltip('hot_score:Q', title='Mức quan tâm (/100)', format='.1f')])
        horizontal = _chart(pd.DataFrame({'threshold': [analysis.config['hot_percentile']]})).mark_rule(strokeDash=[4, 4], color=rule_color).encode(y='threshold:Q')
        st.altair_chart(_style_market_chart((bubbles + horizontal).properties(height=340)), theme=None, **CHART_KW)
        st.caption('Mỗi điểm là một phân khúc; điểm càng cao thì càng được quan tâm. '
                   'Điểm lớn hơn có nhiều nhà bán lẻ tham gia hơn. Cam: cơ hội bổ sung; viền đậm: phân khúc đang chọn.')
    if not omitted.empty:
        st.caption(f'{len(omitted)} phân khúc không đặt được lên bản đồ; dữ liệu thiếu được giữ riêng, không gán bằng 0.')
        st.dataframe(omitted[['segment_label', 'exclusion_reason']].assign(
            segment_label=omitted.segment_label.map(segment_title)).rename(columns={
            'segment_label': 'Phân khúc', 'exclusion_reason': 'Lý do chưa hiển thị'}),
            hide_index=True, **STRETCH_KW)
    if selected is not None:
        community_id = selected.community_id
    elif not view.markets.empty:
        choices = view.markets.set_index('market_id').segment_label.map(segment_title).to_dict()
        if st.session_state.get('market_detail') not in choices:
            st.session_state.pop('market_detail', None)
        mid = st.selectbox('Xem chi tiết phân khúc', list(choices), format_func=choices.get, key='market_detail')
        community_id = view.markets.set_index('market_id').loc[mid, 'community_id']
    else:
        return None
    return community_id


def render_segment_details(snapshot, view, target, category, community_id, low, high):
    with st.expander('04 — Phân tích chi tiết phân khúc'):
        if community_id is None:
            st.info('Chưa có phân khúc trong khoảng giá để xem chi tiết.')
            return
        selected = view.markets.loc[view.markets.community_id.eq(community_id)]
        st.dataframe(selected[['segment_label', 'model_count', 'retailer_count', 'hot_status']].assign(
            segment_label=selected.segment_label.map(segment_title), hot_status=selected.hot_status.map(status_label)).rename(columns={
            'segment_label': 'Phân khúc', 'model_count': 'Số dòng máy', 'retailer_count': 'Số nhà bán lẻ',
            'hot_status': 'Tình trạng dữ liệu'}), hide_index=True, **STRETCH_KW)
        st.caption('Màu đậm hơn: phân khúc chiếm tỷ lệ lớn hơn trong danh mục của nhà bán lẻ. Cột ★ là nhà bán lẻ đang xem.')
        heat = snapshot.coverage.loc[snapshot.coverage.category.eq(category)].merge(
            view.markets[['community_id', 'segment_label']], on='community_id', validate='many_to_one')
        heat['segment_label'] = heat.segment_label.map(segment_title)
        heat['Nhà bán lẻ'] = heat.seller_name.map(lambda seller: f'★ {seller}' if seller == target else seller)
        cell_stroke = '#1E293B' if bool(st.session_state.get('dark_mode_toggle', False)) else 'white'
        st.altair_chart(_style_market_chart(_chart(heat).mark_rect().encode(
            x=alt.X('Nhà bán lẻ:N', title=None), y=alt.Y('segment_label:N', title='Phân khúc'),
            color=alt.Color('share:Q', title='Tỷ lệ trong danh mục', scale=alt.Scale(scheme='blues', domain=[0, 1]), legend=alt.Legend(format='.0%')),
            stroke=alt.condition(f'datum.community_id == {json.dumps(community_id)}', alt.value('#CE572E'), alt.value(cell_stroke)),
            strokeWidth=alt.value(1), tooltip=[alt.Tooltip('segment_label:N', title='Phân khúc'), alt.Tooltip('seller_name:N', title='Nhà bán lẻ'),
                     alt.Tooltip('share:Q', title='Tỷ lệ trong danh mục', format='.1%')]
        ).properties(height=max(180, min(620, len(view.markets)*19)))), theme=None, **CHART_KW)
        points, omitted, metric = performance_scatter_data(snapshot.segmented, snapshot.profiles, category,
                                                          community_id, price_min=low, price_max=high)
        st.caption(f'So sánh giá và hiệu năng CPU theo cùng thang đo. '
                   f'{omitted} bản ghi chưa đủ dữ liệu so sánh nên không hiển thị. Điểm đậm thuộc phân khúc đang chọn.')
        if not points.empty:
            st.altair_chart(_style_market_chart(_chart(points).mark_circle().encode(
                x=alt.X('price_million:Q', title='Giá quan sát (triệu đồng)',
                        scale=alt.Scale(domain=[0, float(points.price_million.max()) * 1.05])),
                y=alt.Y('cpu_score:Q', title='Điểm hiệu năng CPU',
                        scale=alt.Scale(domain=[0, float(points.cpu_score.max()) * 1.05])),
                color=alt.Color('community_id:N', legend=None),
                opacity=alt.condition('datum.selected', alt.value(.9), alt.value(.15)),
                size=alt.condition('datum.selected', alt.value(65), alt.value(20)),
                tooltip=[alt.Tooltip('brand:N', title='Hãng'), alt.Tooltip('model_clean:N', title='Dòng máy'),
                         alt.Tooltip('cpu_score:Q', title='Điểm CPU'), alt.Tooltip('price_million:Q', title='Giá (triệu đồng)')]
            ).properties(height=320)), theme=None, **CHART_KW)
        else:
            st.info('Chưa đủ dữ liệu hiệu năng CPU theo cùng thang đo để so sánh.')
