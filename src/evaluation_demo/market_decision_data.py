"""Read-only V2 analysis and retailer views; legacy bundles remain independent."""

from dataclasses import dataclass
import hashlib
import json
from pathlib import Path

import pandas as pd
import streamlit as st

from src.market_graph.market_exports import ROOT, PROCESSED_INPUTS, file_hash, read_jsonl
from src.market_graph.market_opportunities import (
    MarketAnalysis, analyze_markets, evidence_profiles, model_key, token,
)


KINDS = ['Tất cả', 'Hot Market', 'Blind Spot', 'Underrepresented']
MARKET_INPUTS = ['canonical_products_segmented.csv', 'canonical_listings.jsonl',
                 'laptop_benchmarks.jsonl', 'smartphone_benchmarks.jsonl']


@dataclass(frozen=True)
class Snapshot:
    segmented: pd.DataFrame
    profiles: pd.DataFrame
    coverage: pd.DataFrame
    inputs: dict
    snapshot_id: str


@dataclass(frozen=True)
class MarketView:
    markets: pd.DataFrame
    opportunities: pd.DataFrame
    recommendations: pd.DataFrame
    kpis: dict


def input_signature(work_dir=ROOT / 'data/market_graph', processed_dir=ROOT / 'data/processed'):
    paths = {**{f'market/{name}': Path(work_dir) / name for name in MARKET_INPUTS},
             **{f'processed/{name}': Path(processed_dir) / name for name in PROCESSED_INPUTS}}
    return tuple((key, str(path), file_hash(path)) for key, path in paths.items())


def _check_signature(signature):
    if any(file_hash(path) != digest for _, path, digest in signature):
        raise ValueError('Dữ liệu snapshot đã thay đổi trong lúc đọc. Vui lòng tải lại.')


@st.cache_data(show_spinner=False, max_entries=2)
def load_snapshot(signature):
    _check_signature(signature)
    paths = {key: Path(path) for key, path, _ in signature}
    profiles = evidence_profiles(
        read_jsonl(paths['market/canonical_listings.jsonl']),
        read_jsonl(paths['processed/products_cleaned.jsonl']),
        read_jsonl(paths['processed/products_processed.jsonl']),
        pd.read_csv(paths['processed/listing_id_crosswalk.csv'], dtype=str, keep_default_na=False),
        read_jsonl(paths['market/laptop_benchmarks.jsonl']) + read_jsonl(paths['market/smartphone_benchmarks.jsonl']),
    )
    segmented = pd.read_csv(paths['market/canonical_products_segmented.csv'])
    _check_signature(signature)
    inputs = {key: digest for key, _, digest in signature}
    snapshot_id = hashlib.sha256(json.dumps(inputs, sort_keys=True).encode()).hexdigest()[:20]
    return Snapshot(segmented, profiles, catalog_coverage(segmented, profiles), inputs, snapshot_id)


@st.cache_data(show_spinner=False, max_entries=24)
def analyze_snapshot(signature, target, category, price_min=None, price_max=None, top_k=5, config_json='{}'):
    snapshot = load_snapshot(signature)
    return analyze_markets(snapshot.segmented, snapshot.profiles, audience='retailer',
                           target_retailer=target, category=category, price_min=price_min,
                           price_max=price_max, top_k=top_k, config=json.loads(config_json),
                           snapshot_id=snapshot.snapshot_id)


def catalog_coverage(segmented, profiles):
    """Model shares with the exact category catalog denominator used by V2."""
    catalog = profiles.copy()
    catalog['model_key'] = catalog.apply(model_key, axis=1)
    catalog = catalog.loc[catalog.brand.map(token).ne('') & catalog.model_clean.map(token).ne('')]
    totals = catalog.groupby(['category', 'seller_name']).model_key.nunique().rename('catalog_models').reset_index()
    members = catalog.merge(segmented[['canonical_product_id', 'category', 'community_id']].rename(
        columns={'category': 'segment_category'}), on='canonical_product_id', validate='many_to_one')
    members = members.loc[members.category.eq(members.segment_category)]
    counts = members.groupby(['category', 'community_id', 'seller_name']).model_key.nunique().rename('model_count')
    coverage = segmented[['category', 'community_id']].drop_duplicates().merge(totals, on='category')
    coverage = coverage.merge(counts, on=['category', 'community_id', 'seller_name'], how='left')
    coverage['model_count'] = coverage.model_count.fillna(0).astype(int)
    coverage['share'] = coverage.model_count / coverage.catalog_models
    return coverage


def market_view(analysis: MarketAnalysis, coverage, target, *, price_min=None, price_max=None, kind='Tất cả'):
    if kind not in KINDS:
        raise ValueError('Loại cơ hội không hợp lệ.')
    markets = analysis.markets.copy()
    low, high = price_min if price_min is not None else 0, price_max if price_max is not None else float('inf')
    markets = markets.loc[markets.price_min.le(high) & markets.price_max.ge(low)].copy()
    keys = ['category', 'community_id']
    target_shares = coverage.loc[coverage.seller_name.eq(target), [*keys, 'share']].rename(columns={'share': 'target_share'})
    peer_shares = coverage.loc[~coverage.seller_name.eq(target)].groupby(keys)['share'].median().rename('peer_median_share').reset_index()
    markets = markets.merge(target_shares, on=keys, how='left').merge(peer_shares, on=keys, how='left')
    ratio = markets.target_share / markets.peer_median_share.where(markets.peer_median_share.gt(0))
    markets['share_ratio'] = ratio
    markets['is_blind_spot'] = markets.target_share.eq(0) & markets.model_count.ge(analysis.config['min_models'])
    markets['is_underrepresented'] = markets.target_share.gt(0) & ratio.lt(analysis.config['underrepresentation_ratio'])
    markets['is_actionable_gap'] = markets.is_hot & (markets.is_blind_spot | markets.is_underrepresented)
    # V2 publishes hot/gap rows only for selected markets. All others remain visible on the map.
    opportunities = analysis.opportunities.loc[analysis.opportunities.market_id.isin(markets.market_id)].copy()
    ready = opportunities.loc[opportunities.status.eq('ready')].copy()
    if kind == 'Hot Market':
        ready = ready.loc[ready.opportunity_type.eq('hot')]
    elif kind in {'Blind Spot', 'Underrepresented'}:
        flag = 'is_blind_spot' if kind == 'Blind Spot' else 'is_underrepresented'
        ready = ready.loc[ready.opportunity_type.eq('gap') & ready.is_actionable_gap & ready[flag]]
    ready['_preferred_gap'] = ready.opportunity_type.eq('gap') & ready.is_actionable_gap
    ready = ready.sort_values(['_preferred_gap', 'opportunity_score', 'opportunity_id'], ascending=[False, False, True])
    ready = ready.drop_duplicates('market_id').drop(columns='_preferred_gap').reset_index(drop=True)
    ready['display_rank'] = range(1, len(ready) + 1)
    recommendations = analysis.recommendations.loc[analysis.recommendations.opportunity_id.isin(ready.opportunity_id)].copy()
    chosen = markets
    if kind in {'Blind Spot', 'Underrepresented'}:
        flag = 'is_blind_spot' if kind == 'Blind Spot' else 'is_underrepresented'
        chosen = markets.loc[markets[flag]]
    kpis = {'Market Segments': len(markets), 'Hot Markets': int(chosen.is_hot.sum()),
            'Actionable Gaps': int(chosen.is_actionable_gap.sum()), 'Recommendations': len(recommendations)}
    return MarketView(markets, ready, recommendations, kpis)
