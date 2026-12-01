"""Read-only graph projections. All business scores and decisions come from V2."""

from collections import defaultdict
from pathlib import Path
import json
import math
from xml.etree.ElementTree import ParseError

import networkx as nx
import pandas as pd

from src.market_graph.market_exports import file_hash, read_jsonl
from src.market_graph.market_opportunities import MARKET_COLUMNS, CONTEXT_COLUMNS, V2_CANDIDATE_COLUMNS


MODES = ('Priority Opportunity', 'Market Overview', 'Market Hotspot', 'Market Gap')
DEFAULT_CAPS = {'focus': 30, 'exploration': 75, 'overview': 100}
POLICY_VERSION = 'business-evidence-v1'


def json_safe(value):
    """Preserve unknowns as JSON null, including numpy/pandas scalar values."""
    if isinstance(value, dict):
        return {str(k): json_safe(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [json_safe(v) for v in value]
    if hasattr(value, 'item'):
        value = value.item()
    if value is None or (isinstance(value, float) and not math.isfinite(value)) or value is pd.NA:
        return None
    return value


def _require(frame, columns, name, unique=None):
    missing = set(columns) - set(frame.columns)
    if missing:
        raise ValueError(f'{name}: thiếu trường V2 {sorted(missing)}')
    if unique and (frame[unique].isna().any() or frame[unique].duplicated().any()):
        raise ValueError(f'{name}: ID thiếu hoặc trùng ({unique})')


def validate_analysis(snapshot, analysis, view, target, category):
    if category not in {'laptop', 'smartphone'} or analysis.snapshot_id != snapshot.snapshot_id:
        raise ValueError('Graph và phân tích không cùng snapshot/ngành hàng.')
    _require(snapshot.segmented, ['canonical_product_id', 'category', 'community_id'], 'segmented', 'canonical_product_id')
    _require(analysis.markets, MARKET_COLUMNS, 'markets', 'market_id')
    _require(analysis.opportunities, CONTEXT_COLUMNS, 'opportunities', 'opportunity_id')
    _require(analysis.candidates, V2_CANDIDATE_COLUMNS, 'candidates', 'candidate_id')
    _require(analysis.recommendations, V2_CANDIDATE_COLUMNS, 'recommendations', 'candidate_id')
    _require(view.markets, MARKET_COLUMNS, 'view.markets', 'market_id')
    _require(view.opportunities, [*CONTEXT_COLUMNS, 'display_rank'], 'view.opportunities', 'market_id')
    _require(view.recommendations, V2_CANDIDATE_COLUMNS, 'view.recommendations', 'candidate_id')
    markets = analysis.markets.set_index('market_id')
    opportunities = analysis.opportunities.set_index('opportunity_id')
    for row in analysis.opportunities.itertuples():
        if row.market_id not in markets.index:
            raise ValueError('Cơ hội không có market nguồn.')
        market = markets.loc[row.market_id]
        if (row.category, row.community_id) != (market.category, market.community_id):
            raise ValueError('Community/ngành hàng của cơ hội không khớp.')
        if row.audience != 'retailer' or row.target_retailer != target:
            raise ValueError('Graph chỉ nhận phân tích retailer đúng target.')
    candidates = analysis.candidates.set_index('candidate_id')
    for frame in (analysis.recommendations, view.recommendations):
        for row in frame.to_dict('records'):
            if row['candidate_id'] not in candidates.index or row['opportunity_id'] not in opportunities.index:
                raise ValueError('Đề xuất thiếu candidate/opportunity nguồn.')
            source = {**candidates.loc[row['candidate_id']].to_dict(), 'candidate_id': row['candidate_id']}
            if json_safe(source) != json_safe(row):
                raise ValueError('Đề xuất không khớp candidate V2.')
            opp = opportunities.loc[row['opportunity_id']]
            if (opp.status != 'ready' or row['status'] not in {'eligible_new_model', 'eligible_new_configuration'}
                    or row['audience'] != 'retailer' or row['target_retailer'] != target
                    or (row['market_id'], row['community_id'], row['category']) != (opp.market_id, opp.community_id, opp.category)):
                raise ValueError('Không được dựng cạnh đề xuất cho candidate không hợp lệ.')
    for row in view.opportunities.to_dict('records'):
        if row['opportunity_id'] not in opportunities.index:
            raise ValueError('Priority view không thuộc phân tích V2.')
        original = opportunities.loc[row['opportunity_id']].to_dict()
        if row['status'] != 'ready' or any(json_safe(row[k]) != json_safe(v) for k, v in original.items()):
            raise ValueError('Priority view khác dữ liệu V2.')
    if not set(view.markets.market_id) <= set(markets.index):
        raise ValueError('Phân khúc đang xem không thuộc snapshot.')
    for row in view.markets.to_dict('records'):
        original = markets.loc[row['market_id']].to_dict()
        if any(json_safe(row[k]) != json_safe(v) for k, v in original.items()):
            raise ValueError('Chỉ số market hiển thị khác phân tích V2.')
    if not set(view.recommendations.opportunity_id) <= set(view.opportunities.opportunity_id):
        raise ValueError('Đề xuất không thuộc priority view.')


def read_graph_evidence(gexf_path, listings_path, segmented, category, expected_listing_hash):
    """Validate the full distribution graph against the exact canonical listings."""
    gexf_path, listings_path = Path(gexf_path), Path(listings_path)
    before = {'gexf': file_hash(gexf_path), 'canonical_listings': file_hash(listings_path)}
    if before['canonical_listings'] != expected_listing_hash:
        raise ValueError('Listing nguồn đã đổi so với snapshot. Vui lòng tải lại dữ liệu.')
    try:
        graph = nx.read_gexf(gexf_path)
    except (ParseError, nx.NetworkXException) as exc:
        raise ValueError('Tệp GEXF không hợp lệ. Kiểm tra lại nguồn graph.') from exc
    if graph.is_directed() or graph.is_multigraph():
        raise ValueError('Graph phân phối phải là graph hai phía đơn, vô hướng.')
    products = {n for n, d in graph.nodes(data=True) if d.get('node_type') == 'product'}
    retailers = set(graph) - products
    expected = set(segmented.loc[segmented.category.eq(category), 'canonical_product_id'])
    if products != expected or any(graph.nodes[n].get('category') != category for n in products):
        raise ValueError('GEXF và segmented không cùng sản phẩm/ngành hàng.')
    if any(graph.nodes[n].get('node_type') != 'retailer' for n in retailers):
        raise ValueError('Loại node không hợp lệ.')
    observed = defaultdict(list)
    for row in read_jsonl(listings_path):
        cid = row.get('canonical_product_id')
        if cid in products:
            if row.get('category_clean', row.get('category')) != category or row.get('seller_name') not in retailers:
                raise ValueError('Listing và graph khác ngành hàng/nhà bán lẻ.')
            price = row.get('price_vnd')
            if not isinstance(price, (int, float)) or not math.isfinite(price) or price <= 0:
                raise ValueError('Giá listing nguồn không hợp lệ.')
            observed[(row['seller_name'], cid)].append(price)
    actual = set()
    for u, v, attrs in graph.edges(data=True):
        ret, cid = (u, v) if u in retailers else (v, u)
        if ret not in retailers or cid not in products:
            raise ValueError('Cạnh không phải retailer–product.')
        actual.add((ret, cid))
        prices = observed.get((ret, cid), [])
        if (not prices or attrs.get('listing_count') != len(prices)
                or attrs.get('price_min') != min(prices)
                or attrs.get('price_median') != float(pd.Series(prices).median())):
            raise ValueError('Giá/số listing trên cạnh không khớp nguồn canonical.')
    if actual != set(observed):
        raise ValueError('Thiếu/thừa quan hệ phân phối so với listing nguồn.')
    if before != {'gexf': file_hash(gexf_path), 'canonical_listings': file_hash(listings_path)}:
        raise ValueError('Dữ liệu graph thay đổi trong lúc đọc.')
    return {'graph': graph, 'hashes': before, 'category': category}


def prepare_graph_context(snapshot, analysis, view, *, target, category, selected_id=None,
                          mode='Priority Opportunity', focus=True):
    validate_analysis(snapshot, analysis, view, target, category)
    if mode not in MODES:
        raise ValueError('Chế độ graph không hợp lệ.')
    markets = view.markets.loc[view.markets.category.eq(category)].copy()
    selected = markets.loc[markets.market_id.eq(selected_id)]
    priority = view.opportunities.loc[view.opportunities.category.eq(category)].sort_values('display_rank')
    raw = analysis.opportunities.loc[analysis.opportunities.category.eq(category)]
    effective, fallback, notice = mode, '', ''
    if mode == 'Priority Opportunity' and (selected.empty or selected_id not in set(priority.market_id)):
        effective = 'Market Overview'
        fallback = ('Đang xem Tổng quan thị trường của phân khúc này vì chưa có cơ hội hợp lệ.' if not selected.empty
                    else 'Chưa có phân khúc hợp lệ được chọn; đang xem Tổng quan thị trường trong phạm vi hiện hành.')
    if effective == 'Priority Opportunity':
        eligible = set(priority.market_id)
    elif effective == 'Market Hotspot':
        eligible = set(markets.loc[markets.is_hot & markets.hot_status.eq('ready'), 'market_id'])
    elif effective == 'Market Gap':
        eligible = set(raw.loc[raw.opportunity_type.eq('gap'), 'market_id'])
    else:
        eligible = set(markets.market_id)
    scoped = markets.loc[markets.market_id.isin(eligible)]
    if focus and not selected.empty:
        scoped = scoped.loc[scoped.market_id.eq(selected_id)]
        if scoped.empty:
            notice = 'Phân khúc đang chọn không thuộc chế độ này. Chọn Tổng quan thị trường để xem sản phẩm và nơi đang bán.'
    if scoped.empty and not notice:
        notice = 'Không có phân khúc phù hợp trong phạm vi hiện hành.'
    rows = []
    for market in scoped.sort_values('market_id').to_dict('records'):
        context = raw.loc[raw.market_id.eq(market['market_id'])]
        preferred = priority.loc[priority.market_id.eq(market['market_id'])]
        if effective == 'Market Gap':
            chosen = context.loc[context.opportunity_type.eq('gap')]
        elif effective == 'Market Hotspot':
            chosen = context.loc[context.opportunity_type.eq('hot')]
        else:
            chosen = preferred if not preferred.empty else context.loc[context.opportunity_type.eq('gap')]
            if chosen.empty:
                chosen = context.head(1)
        if not chosen.empty:
            market.update(chosen.iloc[0].to_dict())
        if not preferred.empty:
            market['display_rank'] = preferred.iloc[0].display_rank
        rows.append(market)
    summary = next((r for r in rows if r['market_id'] == selected_id), None)
    # A selected market outside a mode still has an honest contextual summary.
    if summary is None and not selected.empty:
        summary = selected.iloc[0].to_dict()
        selected_context = raw.loc[raw.market_id.eq(selected_id)]
        selected_priority = priority.loc[priority.market_id.eq(selected_id)]
        chosen = selected_priority if not selected_priority.empty else selected_context.loc[selected_context.opportunity_type.eq('gap')]
        if not chosen.empty:
            summary.update(chosen.iloc[0].to_dict())
    context = dict(mode=effective, requested_mode=mode, focus=focus, target=target, category=category,
                   selected_id=selected_id if not selected.empty else None,
                   snapshot_id=analysis.snapshot_id, fallback_reason=fallback, notice=notice,
                   config=analysis.config)
    return json_safe({'context': context, 'market_rows': rows, 'summary': summary})


def build_graph_payload(snapshot, analysis, view, evidence, *, target, category, selected_id=None,
                        mode='Priority Opportunity', focus=True, cap=None, show_opportunities=None,
                        selected_candidate_id=None):
    selection = prepare_graph_context(snapshot, analysis, view, target=target, category=category,
                                      selected_id=selected_id, mode=mode, focus=focus)
    context, rows = selection['context'], selection['market_rows']
    graph = evidence['graph']
    if evidence['category'] != category or evidence['hashes']['canonical_listings'] != snapshot.inputs['market/canonical_listings.jsonl']:
        raise ValueError('Bằng chứng graph không cùng context/snapshot.')
    scope = 'focus' if focus and context['selected_id'] else ('overview' if context['mode'] == 'Market Overview' else 'exploration')
    if cap is None:
        cap = 50 if context['fallback_reason'] and context['selected_id'] is None else DEFAULT_CAPS[scope]
    if type(cap) is not int or not 0 <= cap <= 180:
        raise ValueError('Số product hiển thị phải là số nguyên từ 0 đến 180.')
    members = snapshot.segmented.loc[snapshot.segmented.category.eq(category)].set_index('canonical_product_id')
    mids = {r['market_id'] for r in rows}
    communities = {r['community_id'] for r in rows}
    community_by_id = members.community_id.to_dict()
    ids_by_community = defaultdict(list)
    for cid, community in sorted(community_by_id.items()):
        if community in communities:
            ids_by_community[community].append(cid)
    product_ids = sorted(cid for ids in ids_by_community.values() for cid in ids)
    if not set(product_ids) <= set(graph):
        raise ValueError('Thiếu canonical product trong graph nguồn.')
    if context['mode'] == 'Priority Opportunity':
        opportunities = view.opportunities.loc[view.opportunities.market_id.isin(mids)].sort_values('display_rank')
        recommendations = view.recommendations
    else:
        opportunities = analysis.opportunities.loc[analysis.opportunities.market_id.isin(mids)]
        kind = 'hot' if context['mode'] == 'Market Hotspot' else 'gap'
        opportunities = opportunities.loc[opportunities.opportunity_type.eq(kind) & opportunities.status.eq('ready')]
        recommendations = analysis.recommendations
    if context['fallback_reason']:
        opportunities = opportunities.iloc[:0]
    recommendations = recommendations.loc[recommendations.opportunity_id.isin(opportunities.opportunity_id)]
    opportunity_order = {oid: i for i, oid in enumerate(opportunities.opportunity_id)}
    recs = sorted(recommendations.to_dict('records'), key=lambda r: (r['market_id'] != context['selected_id'], opportunity_order[r['opportunity_id']], r['rank'], r['candidate_id']))
    recs = [r for r in recs if r['canonical_product_id'] in product_ids]
    chosen, reasons = [], {}

    def keep(cid, reason):
        if cid in product_ids and cid not in reasons and len(chosen) < cap:
            chosen.append(cid)
            reasons[cid] = reason

    selected_candidate = next((r for r in recs if r['candidate_id'] == selected_candidate_id), None)
    if selected_candidate:
        keep(selected_candidate['canonical_product_id'], 'Cấu hình đang chọn')
    for rec in recs:
        keep(rec['canonical_product_id'], f'Đề xuất V2 #{rec["rank"]}')
    ordered_markets = sorted(rows, key=lambda r: (not bool(r.get('is_actionable_gap')), -(r.get('hot_score') or 0), r['market_id']))
    queues = []
    for market in ordered_markets:
        ids = ids_by_community[market['community_id']]
        ordered = sorted(ids, key=lambda cid: (not graph.has_edge(target, cid), -graph.degree(cid), cid))
        # One target example, one peer example, and competitive/exclusive evidence before filling.
        representatives = []
        for predicate in (lambda cid: graph.has_edge(target, cid),
                          lambda cid: any(ret != target for ret in graph.neighbors(cid)),
                          lambda cid: graph.degree(cid) > 1, lambda cid: graph.degree(cid) == 1):
            example = next((cid for cid in ordered if predicate(cid)), None)
            if example is not None and example not in representatives:
                representatives.append(example)
        queues.append(representatives + [cid for cid in ordered if cid not in representatives])
    while any(queues) and len(chosen) < cap:
        for queue in queues:
            if queue:
                keep(queue.pop(0), 'Bằng chứng phân phối của phân khúc')
    kept = set(chosen)
    market_by_community = {r['community_id']: r for r in rows}
    # Convert each retained source/candidate once, rather than slicing wide
    # DataFrames twice per product (notably expensive with Arrow-backed columns).
    sources_by_id, audits_by_id = defaultdict(list), defaultdict(list)
    profiles = snapshot.profiles.loc[
        snapshot.profiles.category.eq(category) & snapshot.profiles.canonical_product_id.isin(kept)
    ].sort_values('listing_record_id')
    for source in profiles.to_dict('records'):
        sources_by_id[source['canonical_product_id']].append(source)
    audits = analysis.candidates.loc[analysis.candidates.canonical_product_id.isin(kept)].sort_values('candidate_id')
    for candidate in audits.to_dict('records'):
        audits_by_id[(candidate['canonical_product_id'], candidate['opportunity_id'])].append(candidate)
    nodes = []
    for retailer, attrs in sorted(graph.nodes(data=True)):
        if attrs.get('node_type') == 'retailer':
            nodes.append(dict(id=f'retailer:{retailer}', label=retailer, node_type='retailer',
                              target=retailer == target, degree=graph.degree(retailer)))
    if target not in graph:
        nodes.append(dict(id=f'retailer:{target}', label=target, node_type='retailer', target=True, degree=0))
    for cid in sorted(kept):
        market = market_by_community[community_by_id[cid]]
        sources = sources_by_id[cid]
        product_recs = [r for r in recs if r['canonical_product_id'] == cid]
        label = graph.nodes[cid].get('label', cid)
        nodes.append(dict(id=f'product:{cid}', canonical_product_id=cid, label=label, node_type='product',
                          degree=graph.degree(cid), community_id=market['community_id'], market_id=market['market_id'],
                          price_median=graph.nodes[cid].get('price_median'), market=market,
                          sources=sources, recommendations=product_recs,
                          candidate_audit=audits_by_id[(cid, market.get('opportunity_id'))],
                          inclusion_reason=reasons[cid]))
    observed_edges = []
    for cid in sorted(kept):
        for retailer in sorted(graph.neighbors(cid)):
            observed_edges.append(dict(id=f'observed:{retailer}:{cid}', **{'from': f'retailer:{retailer}', 'to': f'product:{cid}'},
                                       relation_type='observed', **{k: graph[retailer][cid][k] for k in ('price_min', 'price_median', 'listing_count')}))
    if show_opportunities is None:
        show_opportunities = context['mode'] == 'Priority Opportunity'
    available_proposals = [dict(id=f'opportunity:{r["candidate_id"]}', **{'from': f'retailer:{target}', 'to': f'product:{r["canonical_product_id"]}'},
                     relation_type='opportunity', candidate_id=r['candidate_id'], opportunity_id=r['opportunity_id'], candidate=r)
                for r in recs if r['canonical_product_id'] in kept]
    proposed = available_proposals if show_opportunities else []
    sampling = dict(policy=POLICY_VERSION, scope=scope, cap=cap, total_products=len(product_ids), visible_products=len(kept),
                    total_recommendations=len(recs), visible_recommendations=sum(r['canonical_product_id'] in kept for r in recs),
                    omitted_recommendations=sum(r['canonical_product_id'] not in kept for r in recs),
                    observed_edges=len(observed_edges), opportunity_edges=len(proposed))
    return json_safe({**selection, 'nodes': nodes, 'observed_edges': observed_edges, 'opportunity_edges': proposed,
                      'available_opportunity_edges': available_proposals, 'sampling': sampling, 'provenance': evidence['hashes']})
