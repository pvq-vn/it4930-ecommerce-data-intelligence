"""Lazy TV4 graph renderer. Widget state and CSS stay inside the graph boundary."""

import hashlib
import json
from pathlib import Path

import networkx as nx
import streamlit as st
import streamlit.components.v1 as components

from src.market_graph.market_exports import ROOT, file_hash
from src.evaluation_demo.market_graph_data import (
    MODES, POLICY_VERSION, build_graph_payload, prepare_graph_context, read_graph_evidence,
)
from src.evaluation_demo.market_graph_embed import graph_asset_signature, inline_graph_assets
from src.evaluation_demo.market_labels import MODE_LABELS, segment_title


TEMPLATE = Path(__file__).parent/'templates/market_graph.html'
WORK_DIR = ROOT/'data/market_graph'


def graph_signature(work_dir, category, expected_listing_hash):
    paths = [Path(work_dir)/f'bipartite_market_graph_{category}.gexf', Path(work_dir)/'canonical_listings.jsonl']
    signature = tuple((str(p), file_hash(p)) for p in paths)
    if signature[1][1] != expected_listing_hash:
        raise ValueError('Graph và snapshot không cùng listing nguồn. Vui lòng tải lại dữ liệu.')
    return signature


@st.cache_data(show_spinner=False, max_entries=4)
def cached_evidence(signature, segmented, category, expected_listing_hash):
    result = read_graph_evidence(signature[0][0], signature[1][0], segmented, category, expected_listing_hash)
    if result['hashes']['gexf'] != signature[0][1]:
        raise ValueError('Graph đã đổi trong lúc đọc. Vui lòng thử lại.')
    return result


@st.cache_data(show_spinner=False, max_entries=24)
def cached_payload(signature, snapshot, analysis, view, _evidence, target, category, selected_id, mode, focus, cap):
    return build_graph_payload(snapshot, analysis, view, _evidence, target=target, category=category,
                               selected_id=selected_id, mode=mode, focus=focus, cap=cap)


@st.cache_data(show_spinner=False, max_entries=2)
def cached_template(template_hash, asset_signature):
    text = TEMPLATE.read_text(encoding='utf-8')
    if hashlib.sha256(text.encode()).hexdigest() != template_hash:
        raise ValueError('Template graph đã đổi trong lúc đọc.')
    result = inline_graph_assets(text)
    if graph_asset_signature() != asset_signature:
        raise ValueError('Asset graph đã đổi trong lúc đọc.')
    return result


def graph_html(payload):
    template = cached_template(file_hash(TEMPLATE), graph_asset_signature())
    # JSON is inert data; escape '<' so product text cannot terminate the script element.
    data = json.dumps(payload, ensure_ascii=False, allow_nan=False).replace('<', '\\u003c').replace('>', '\\u003e').replace('&', '\\u0026')
    return template.replace('__GRAPH_PAYLOAD__', data)


def _value(value, percent=False):
    if value is None:
        return 'Chưa đủ dữ liệu'
    return f'{value:.1%}' if percent else f'{value:.2f}'


def render_summary(summary):
    if summary is None:
        st.caption('Chưa có phân khúc hợp lệ được chọn. Đồ thị sẽ hiển thị phạm vi hiện hành.')
        return
    rank = summary.get('display_rank')
    st.markdown(f'**{segment_title(summary["segment_label"])}**')
    st.caption(' · '.join([
        f'Mức quan tâm: {_value(summary.get("hot_score"))}/100',
        f'Ưu tiên: #{int(rank)}' if rank is not None else 'Không nằm trong bảng ưu tiên',
    ]))


# All widgets/containers belong to this fragment. Parent filter changes still
# run the app and pass fresh context; graph controls rerun only this boundary.
# https://docs.streamlit.io/1.45.0/develop/api-reference/execution-flow/st.fragment
@st.fragment
def render_market_graph(snapshot, analysis, view, target, category, selected_id, work_dir=WORK_DIR):
    """Nothing graph-specific is read/hashed/constructed while the toggle is off."""
    try:
        initial = prepare_graph_context(snapshot, analysis, view, target=target, category=category, selected_id=selected_id)
    except ValueError as exc:
        st.warning(f'Chưa hiển thị được đồ thị: {exc}')
        return
    render_summary(initial['summary'])
    enabled = st.toggle('Hiển thị đồ thị', value=False, key='tv4_graph_enabled')
    if not enabled:
        st.caption('Mở đồ thị để xem nơi đang niêm yết sản phẩm và bằng chứng cho đề xuất của phân khúc này.')
        return
    # Streamlit removes widget keys while the lazy branch is absent. Keep only
    # graph preferences in a separate session key so reopening restores intent.
    preferences = st.session_state.setdefault('tv4_graph_preferences', {'mode': MODES[0], 'focus': True})
    st.session_state.setdefault('tv4_graph_mode', preferences['mode'])
    st.session_state.setdefault('tv4_graph_focus', preferences['focus'])
    controls = st.columns([2, 1])
    mode = controls[0].selectbox('Chế độ xem', MODES, format_func=MODE_LABELS.get, key='tv4_graph_mode')
    # Overview explicitly opens the wider scope; user can still focus it manually.
    last_mode = st.session_state.get('tv4_graph_last_mode')
    if last_mode != mode:
        if mode in {'Market Overview', 'Priority Opportunity'} or last_mode is None:
            st.session_state['tv4_graph_focus'] = mode != 'Market Overview'
        st.session_state['tv4_graph_last_mode'] = mode
    focus = controls[1].checkbox('Tập trung phân khúc đang chọn', key='tv4_graph_focus')
    preferences.update(mode=mode, focus=focus)
    options = [20, 30, 40] if focus else ([50, 75, 100, 180] if mode == 'Market Overview' else [50, 75, 100])
    budget = st.selectbox('Giới hạn sản phẩm minh họa', options, index=1 if focus or mode != 'Market Overview' else 2,
                          key=f'tv4_graph_cap_{"focus" if focus else "overview" if mode == "Market Overview" else "exploration"}')
    try:
        with st.spinner('Đang kiểm tra nguồn và bố trí đồ thị…'):
            signature = graph_signature(work_dir, category, snapshot.inputs['market/canonical_listings.jsonl'])
            evidence = cached_evidence(signature, snapshot.segmented, category, snapshot.inputs['market/canonical_listings.jsonl'])
            payload = cached_payload((signature, POLICY_VERSION), snapshot, analysis, view, evidence,
                                     target, category, selected_id, mode, focus, budget)
            # Keep the documented small fallback when the parent has no selection.
            if payload['context']['fallback_reason'] and payload['context']['selected_id'] is None:
                payload = cached_payload((signature, POLICY_VERSION), snapshot, analysis, view, evidence,
                                         target, category, selected_id, mode, focus, 50)
            html = graph_html(payload)
    except (OSError, ValueError, KeyError, nx.NetworkXException) as exc:
        st.warning(f'Chưa hiển thị được đồ thị: {exc}')
        st.caption('Bạn vẫn có thể xem bảng cơ hội và sản phẩm phía trên. Kiểm tra tệp nguồn rồi thử lại.')
        if st.button('Thử tải đồ thị lại', key='tv4_graph_retry'):
            cached_evidence.clear()
            cached_payload.clear()
            cached_template.clear()
            st.rerun()
        return
    if payload['context']['fallback_reason']:
        st.info(payload['context']['fallback_reason'])
    if payload['context']['notice']:
        st.info(payload['context']['notice'])
    category_label = {'laptop': 'Laptop', 'smartphone': 'Điện thoại'}[category]
    st.caption(f'Đồ thị: {MODE_LABELS[payload["context"]["mode"]]} · {target} · {category_label}. '
               'Chọn sản phẩm để xem cấu hình, nơi đang bán và đề xuất bổ sung.')
    if mode != 'Priority Opportunity' and st.session_state.get('market_kind', 'Tất cả') != 'Tất cả':
        st.caption('Bộ lọc loại cơ hội áp dụng cho bảng ưu tiên; chế độ đồ thị này vẫn giữ cả phân khúc chưa được đề xuất.')
    if hasattr(st, 'iframe'):
        st.iframe(html, height=800, alt=f'Đồ thị {MODE_LABELS[payload["context"]["mode"]]}: {target}, {category_label}')
    else:
        components.html(html, height=800, scrolling=False)
    if payload['sampling']['omitted_recommendations']:
        st.caption('Một số đề xuất nằm ngoài mẫu minh họa. Xem đầy đủ tại mục 02 hoặc tập trung phân khúc.')
    st.caption('Đồ thị chỉ hiển thị một mẫu sản phẩm. Đường đứt là đề xuất, chưa phải sản phẩm đang bán tại nhà bán lẻ mục tiêu.')
    with st.expander('Nguồn dữ liệu của đồ thị'):
        st.caption(f'Mã dữ liệu: {snapshot.snapshot_id} · Mã kiểm tra đồ thị: {evidence["hashes"]["gexf"][:12]}. '
                   'Mức quan tâm dựa trên đánh giá đã thu thập, không phải số lượng bán ra.')
