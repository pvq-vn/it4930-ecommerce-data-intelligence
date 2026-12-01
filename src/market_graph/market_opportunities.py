"""Traceable retailer opportunities from the existing segmentation snapshot.

Canonical rows identify communities; only an observed listing supplies a priced
configuration. This module deliberately knows nothing about the price models/UI.
"""

from __future__ import annotations

import hashlib
import json
import math
import unicodedata
from collections import defaultdict
from dataclasses import dataclass

import pandas as pd


HARDWARE = ["brand", "model_clean", "cpu_model", "ram_gb", "storage_gb", "gpu_model",
            "screen_size_inch", "battery_wh", "battery_mah", "charger_watt", "camera_mp",
            "display_type_norm", "network_type_norm"]
EXTRA_HARDWARE = HARDWARE[7:]
ELIGIBLE = {"eligible_new_model", "eligible_new_configuration", "representative"}
PROFILE_COLUMNS = ["listing_record_id", "canonical_product_id", "category", "seller_name",
                   "product_name", "price_vnd", "review_count_normalized", *HARDWARE,
                   "processed_listing_id", "lineage_status", "imputed_fields", "source_path", "url"]
CANDIDATE_COLUMNS = [*PROFILE_COLUMNS, "opportunity_id", "candidate_id", "target_retailer",
                     "status", "reason", "review_signal", "price_distance", "model_key", "rank"]
OPPORTUNITY_COLUMNS = ["opportunity_id", "community_id", "category", "segment_label", "gap_type",
                       "target_retailer", "status", "reason", "product_count", "model_count",
                       "retailer_count", "retailers", "total_reviews", "reviews_per_product",
                       "review_signal_product_count", "price_min", "price_median", "price_max",
                       "candidate_count", "recommendation_count", "rank"]


def token(value):
    if value is None or pd.isna(value):
        return ""
    text = unicodedata.normalize("NFKC", str(value)).strip().casefold()
    return "" if text in {"unknown", "none", "nan", "n/a"} else " ".join(text.split())


def number(value, default=None):
    try:
        result = float(value)
        return result if math.isfinite(result) else default
    except (TypeError, ValueError):
        return default


def stable_id(*parts):
    return hashlib.sha256(json.dumps(parts, ensure_ascii=False).encode()).hexdigest()[:20]


def unique_index(records, key):
    grouped = defaultdict(list)
    for row in records:
        grouped[str(row.get(key, ""))].append(row)
    return grouped


def listing_profiles(graph, cleaned, processed, crosswalk):
    """Join by exact IDs/crosswalk. Ambiguity is preserved, never guessed away."""
    graphs = unique_index(graph, "listing_record_id")
    sources = unique_index(cleaned, "listing_record_id")
    procs = unique_index(processed, "listing_record_id")
    cross = unique_index(crosswalk.to_dict("records"), "listing_record_id_cleaned")
    result = []
    for listing_id in sorted(set(sources) | set(graphs)):
        records = sources.get(listing_id, [])
        original = sorted(records, key=lambda r: json.dumps(r, sort_keys=True, default=str))[0] if records else {}
        linked = graphs.get(listing_id, [])
        targets = {str(r["listing_record_id_processed"]) for r in cross.get(listing_id, [])}
        if listing_id in procs:
            targets.add(listing_id)
        status = "verified"
        if not records:
            status = "missing_original"
        elif len(records) != 1 or len(linked) > 1:
            status = "ambiguous_listing"
        elif len(targets) > 1:
            status = "ambiguous_crosswalk"
        processed_id = next(iter(targets)) if len(targets) == 1 else ""
        proc_rows = procs.get(processed_id, [])
        if status == "verified" and len(proc_rows) != 1:
            status = "ambiguous_processed" if proc_rows else "missing_processed"
        proc = proc_rows[0] if status == "verified" else {}
        graph_row = linked[0] if len(linked) == 1 else {}
        row = {key: original.get(key) for key in PROFILE_COLUMNS}
        row.update(listing_record_id=listing_id, category=original.get("category_clean", graph_row.get("category_clean")),
                   seller_name=original.get("seller_name", graph_row.get("seller_name")), canonical_product_id=graph_row.get("canonical_product_id"),
                   processed_listing_id=processed_id, lineage_status=status,
                   source_path="data/processed/products_cleaned.jsonl" if records else "", url=original.get("url", ""))
        row.update({field: proc.get(field) for field in EXTRA_HARDWARE})
        row["imputed_fields"] = json.dumps([
            field for field in HARDWARE[:7]
            if token(original.get(field)) != token(graph_row.get(field)) and graph_row
        ])
        result.append(row)
    return pd.DataFrame(result, columns=PROFILE_COLUMNS)


def model_key(row):
    return "|".join(token(row.get(field)) for field in ("category", "brand", "model_clean"))


def configuration_key(row):
    fields = ["cpu_model", "ram_gb", "storage_gb"]
    if row.get("category") == "laptop":
        fields.append("gpu_model")
    values = [number(row.get(f)) if f in {"ram_gb", "storage_gb"} else token(row.get(f)) for f in fields]
    return tuple(values) if all(v is not None and v != "" for v in values) else None


def candidate_status(row, target, presence, low, high):
    if row.get("lineage_status") != "verified":
        return "needs_verification", "Chưa đối chiếu duy nhất được listing nguồn."
    if not all(token(row.get(f)) for f in ("brand", "model_clean", "cpu_model")) or any(
        number(row.get(f), 0) <= 0 for f in ("ram_gb", "storage_gb")
    ):
        return "needs_verification", "Thiếu hãng, dòng máy, CPU, RAM hoặc bộ nhớ quan sát."
    price = number(row.get("price_vnd"), 0)
    if price <= 0 or not low <= price <= high:
        return "excluded", "Giá quan sát không hợp lệ hoặc ngoài dải phân khúc."
    if target == "ALL_MARKET":
        return "representative", "Cấu hình quan sát đại diện cho phân khúc có dấu hiệu ít cung."
    known = presence.get((token(target), model_key(row)), [])
    if not known:
        return "eligible_new_model", "Chưa thấy dòng máy này trong toàn danh mục nhà bán lẻ được khảo sát."
    config = configuration_key(row)
    existing = [configuration_key(other) for other in known]
    if config is None or None in existing:
        return "needs_verification", "Đã có dòng máy; chưa đủ cấu hình để xác nhận biến thể còn thiếu."
    if config in existing:
        return "already_present", "Đã thấy dòng máy và cấu hình trong danh mục nhà bán lẻ."
    return "eligible_new_configuration", "Đã có dòng máy, nhưng chưa thấy cấu hình này trong dữ liệu khảo sát."


def select_recommendations(candidates):
    """Re-rank within the observed-price filter, including alternate variants."""
    eligible = candidates.loc[candidates.status.isin(ELIGIBLE)].copy()
    if eligible.empty:
        return eligible
    eligible["_configuration_only"] = eligible.status.eq("eligible_new_configuration")
    eligible = eligible.sort_values(
        ["opportunity_id", "_configuration_only", "review_signal", "price_distance", "model_key",
         "canonical_product_id", "listing_record_id"], ascending=[True, True, False, True, True, True, True],
    ).drop_duplicates(["opportunity_id", "model_key"])
    eligible["rank"] = eligible.groupby("opportunity_id").cumcount() + 1
    return eligible.loc[eligible["rank"].le(5)].drop(columns="_configuration_only")


def build_opportunities(segmented, segments, holes, profiles):
    """Return every original gap, the auditable listing pool, and <=5 models/gap."""
    labels = defaultdict(list)
    for row in segments.to_dict("records"):
        labels[(row["category"], row["segment_label"])].append(row)
    presence = defaultdict(list)
    coverage = set()
    for row in profiles.to_dict("records"):
        presence[(token(row["seller_name"]), model_key(row))].append(row)
        coverage.add((row["category"], token(row["seller_name"])))
    pools = {cid: group for cid, group in profiles.groupby("canonical_product_id")}
    communities = {cid: group for cid, group in segmented.groupby("community_id")}
    opps, candidates, recommendations = [], [], []
    for gap in holes.to_dict("records"):
        category, target = gap["category"], gap["retailer"]
        matching = labels[(category, gap["segment_label"])]
        seg = matching[0] if len(matching) == 1 else {}
        community_id = seg.get("community_id", "")
        opportunity_id = stable_id(category, community_id or gap["segment_label"], gap["gap_type"], target)
        members = communities.get(community_id, segmented.iloc[:0])
        members = members.loc[members["category"].eq(category)]
        parts = [pools[cid] for cid in members.canonical_product_id if cid in pools]
        listings = pd.concat(parts, ignore_index=True) if parts else profiles.iloc[:0]
        observed = listings.loc[listings.category.eq(category)]
        sellers = sorted(set(observed.seller_name.dropna()))
        total_reviews = pd.to_numeric(members.get("total_reviews", pd.Series(dtype=float)), errors="coerce").fillna(0).clip(lower=0)
        low, median, high = (number(seg.get(f), 0) * 1e6 for f in ("price_min_m", "price_median_m", "price_max_m"))
        status, reason = "ready", "Khoảng trống được đối chiếu theo dữ liệu khảo sát."
        if len(matching) != 1:
            status, reason = "ambiguous_segment", "Nhãn phân khúc không ánh xạ duy nhất tới một nhóm sản phẩm."
        elif target != "ALL_MARKET" and (category, token(target)) not in coverage:
            status, reason = "unknown_coverage", "Chưa đủ dữ liệu ngành hàng của nhà bán lẻ để kết luận khoảng trống."
        elif target != "ALL_MARKET" and token(target) in {token(s) for s in sellers}:
            status, reason = "presence_conflict", "Dữ liệu hiện diện không khớp khoảng trống gốc; cần kiểm tra."
        opp = dict(opportunity_id=opportunity_id, community_id=community_id, category=category,
                   segment_label=gap["segment_label"], gap_type=gap["gap_type"], target_retailer=target,
                   status=status, reason=reason, product_count=len(members),
                   model_count=len({model_key(r) for r in observed.to_dict("records")}),
                   retailer_count=len(sellers), retailers="|".join(sellers), total_reviews=float(total_reviews.sum()),
                   reviews_per_product=float(total_reviews.sum()) / len(members) if len(members) else 0,
                   review_signal_product_count=int(total_reviews.gt(0).sum()), price_min=low,
                   price_median=median, price_max=high, candidate_count=0, recommendation_count=0)
        pool = []
        if status == "ready":
            for row in listings.to_dict("records"):
                row_status, row_reason = candidate_status(row, target, presence, low, high)
                if row.get("category") != category:
                    row_status, row_reason = "excluded", "Ngành hàng listing nguồn không khớp phân khúc."
                row.update(opportunity_id=opportunity_id, candidate_id=stable_id(opportunity_id, row["listing_record_id"]),
                           target_retailer=target, status=row_status, reason=row_reason,
                           review_signal=max(0, number(row.get("review_count_normalized"), 0)),
                           price_distance=abs(number(row.get("price_vnd"), 0) - median), model_key=model_key(row), rank=None)
                pool.append(row)
        pool_frame = pd.DataFrame(pool, columns=CANDIDATE_COLUMNS)
        selected = select_recommendations(pool_frame)
        ranks = selected.set_index("candidate_id")["rank"].to_dict()
        for row in pool:
            row["rank"] = ranks.get(row["candidate_id"])
        recommendations.extend(selected.to_dict("records"))
        opp.update(candidate_count=int(pool_frame.status.isin(ELIGIBLE).sum()), recommendation_count=len(selected))
        opps.append(opp)
        candidates.extend(pool)
    opportunities = pd.DataFrame(opps, columns=OPPORTUNITY_COLUMNS)
    if not opportunities.empty:
        opportunities = opportunities.sort_values(["category", "reviews_per_product", "total_reviews", "community_id", "opportunity_id"],
                                                   ascending=[True, False, False, True, True])
        opportunities["rank"] = opportunities.groupby("category").cumcount() + 1
    frames = [opportunities.reset_index(drop=True)]
    for rows in (candidates, recommendations):
        frame = pd.DataFrame(rows, columns=CANDIDATE_COLUMNS)
        frames.append(frame.sort_values(["opportunity_id", "candidate_id"]).reset_index(drop=True))
    return tuple(frames)


# V2 uses separate profiles and tables so schema-1 consumers retain their contract.
EVIDENCE_COLUMNS = ['source', 'review_observed', 'review_status', 'review_source_listing_id',
                    'availability_status', 'cpu_score', 'cpu_metric', 'cpu_bench_model',
                    'cpu_match_confidence', 'cpu_benchmark_status', 'gpu_score', 'gpu_metric',
                    'gpu_bench_model', 'gpu_match_confidence', 'gpu_benchmark_status', 'gpu_group']


def evidence_profiles(graph, cleaned, processed, crosswalk, benchmarks):
    """Build V2 profiles from original specs and uniquely joined source evidence.

    Processed review counts supply missingness; cleaned counts are retained only
    for audit. Benchmarks computed from different/imputed hardware are rejected.
    """
    from src.market_graph.perf_scores import is_discrete_gpu

    profiles = listing_profiles(graph, cleaned, processed, crosswalk)
    proc_index = unique_index(processed, 'listing_record_id')
    bench_index = unique_index(benchmarks, 'listing_record_id')
    originals = unique_index(cleaned, 'listing_record_id')
    result = []
    for row in profiles.to_dict('records'):
        original = originals.get(str(row['listing_record_id']), [])
        row['source'] = original[0].get('source') if len(original) == 1 else None
        proc = proc_index.get(str(row['processed_listing_id']), [])
        proc = proc[0] if len(proc) == 1 and row['lineage_status'] == 'verified' else {}
        review = number(proc.get('review_count_normalized'))
        row['review_observed'] = review if review is not None and review >= 0 else None
        row['review_status'] = 'missing' if row['review_observed'] is None else 'observed'
        if row['review_observed'] is not None and number(row.get('review_count_normalized')) != review:
            row['review_status'] = 'source_disagreement'
        row['review_source_listing_id'] = row['processed_listing_id'] if proc else None
        row['availability_status'] = proc.get('availability_status', 'unknown')
        matches = bench_index.get(str(row['listing_record_id']), [])
        bench = matches[0] if len(matches) == 1 else {}
        for component in ['cpu', 'gpu']:
            field = f'{component}_model'
            confidence = bench.get(f'{component}_match_confidence')
            score = number(bench.get('cpu_benchmark_score') if row['category'] == 'smartphone'
                           and component == 'cpu' else bench.get(f'{component}_perf_rating'))
            metric = bench.get('cpu_benchmark_metric') if row['category'] == 'smartphone' else f'notebookcheck_{component}_perf_rating'
            status = 'verified'
            if len(matches) > 1:
                status = 'ambiguous_benchmark'
            elif not bench:
                status = 'missing_benchmark'
            elif not token(row.get(field)) or token(row.get(field)) != token(bench.get(field)):
                status = 'hardware_mismatch'
            elif row['lineage_status'] != 'verified' or confidence not in {'high', 'medium'}:
                status = 'unverified_match'
            elif score is None or score <= 0 or not token(metric):
                status = 'missing_score'
            if row['category'] == 'smartphone' and component == 'gpu':
                status = 'not_applicable'
            row.update({f'{component}_score': score if status == 'verified' else None,
                        f'{component}_metric': metric if status == 'verified' else None,
                        f'{component}_bench_model': bench.get(f'{component}_bench_model'),
                        f'{component}_match_confidence': confidence,
                        f'{component}_benchmark_status': status})
        row['gpu_group'] = is_discrete_gpu(row.get('gpu_model'))
        result.append(row)
    return pd.DataFrame(result, columns=[*PROFILE_COLUMNS, *EVIDENCE_COLUMNS])


DEFAULT_ANALYSIS_CONFIG = {
    'hot_percentile': 75, 'review_coverage': 0.50, 'min_models': 5,
    'min_positive_models': 3, 'min_source_models': 5, 'min_market_cohort': 4,
    'underrepresentation_ratio': 0.50, 'max_gap_retailers': 2,
    'min_fit_score': 70, 'min_evidence_coverage': 0.70,
    'laptop_weights': {'price': .30, 'cpu': .30, 'gpu': .15, 'ram': .15, 'storage': .10},
    'smartphone_weights': {'price': .35, 'cpu': .35, 'ram': .15, 'storage': .15},
}
MARKET_COLUMNS = ['market_id', 'category', 'community_id', 'segment_label', 'product_count',
                  'model_count', 'retailer_count', 'retailers', 'signal_model_count',
                  'positive_model_count', 'review_coverage', 'signal_source_count',
                  'interest_index', 'hot_score', 'hot_status', 'is_hot',
                  'price_min', 'price_median', 'price_max', 'signal_mode', 'source_cohorts']


def analysis_config(config=None):
    """Return validated effective V2 thresholds; reject unknown keys/weights."""
    effective = json.loads(json.dumps(DEFAULT_ANALYSIS_CONFIG))
    if config is not None:
        if not isinstance(config, dict) or set(config) - set(effective):
            raise ValueError('Unknown analysis config keys; expected a JSON object.')
        effective.update(config)
    for key, value in effective.items():
        if key.endswith('_weights'):
            expected = set(DEFAULT_ANALYSIS_CONFIG[key])
            if not isinstance(value, dict) or set(value) != expected or any(
                isinstance(v, bool) or not isinstance(v, (int, float)) or number(v, -1) < 0 for v in value.values()
            ) or not math.isclose(sum(value.values()), 1.0):
                raise ValueError(f'{key} must contain {sorted(expected)} with nonnegative weights summing to 1.')
            effective[key] = {component: value[component] for component in DEFAULT_ANALYSIS_CONFIG[key]}
        elif key.startswith('min_') and key not in {'min_fit_score', 'min_evidence_coverage'} or key == 'max_gap_retailers':
            if type(value) is not int or value < 1:
                raise ValueError(f'{key} must be a positive integer.')
        else:
            maximum = 100 if key in {'hot_percentile', 'min_fit_score'} else 1
            if isinstance(value, bool) or not isinstance(value, (int, float)) or number(value) is None or not 0 <= value <= maximum:
                raise ValueError(f'{key} must be finite and between 0 and {maximum}.')
    return effective


def _validate_analysis_frames(segmented, profiles):
    for frame, required, name in [
        (segmented, {'canonical_product_id', 'community_id', 'category', 'segment_label', 'price_median'}, 'segmented'),
        (profiles, {'listing_record_id', 'canonical_product_id', 'category', 'seller_name', 'brand',
                    'model_clean', 'lineage_status', 'review_observed', 'price_vnd'}, 'profiles'),
    ]:
        if not required <= set(frame):
            raise ValueError(f'{name}: missing columns {sorted(required - set(frame))}')
    if segmented.canonical_product_id.isna().any() or segmented.canonical_product_id.duplicated().any():
        raise ValueError('segmented canonical_product_id must be unique and nonmissing.')
    if segmented[['community_id', 'category', 'segment_label']].isna().any().any():
        raise ValueError('Market identifiers must be nonmissing.')
    if not set(segmented.category) <= {'laptop', 'smartphone'}:
        raise ValueError('Only laptop and smartphone categories are supported.')
    from src.market_graph.bipartite_graph import min_price_for

    prices = pd.to_numeric(segmented.price_median, errors='coerce')
    if prices.isna().any() or not prices.map(math.isfinite).all() or (prices < segmented.category.map(min_price_for).astype(float)).any():
        raise ValueError('segmented price_median must be finite and meet the analysis price floor.')
    if segmented.groupby(['category', 'community_id']).segment_label.nunique().gt(1).any():
        raise ValueError('Each category/community must have one consistent segment_label.')
    if profiles.listing_record_id.isna().any() or profiles.listing_record_id.duplicated().any():
        raise ValueError('profiles listing_record_id must be unique and nonmissing.')


def _source_model_reviews(profiles):
    data = profiles.loc[profiles.lineage_status.eq('verified')].copy()
    data['model_key'] = data.apply(model_key, axis=1)
    data = data.loc[data.brand.map(token).ne('') & data.model_clean.map(token).ne('')]
    data['review_observed'] = data.review_observed.map(number)
    data = data.loc[data.review_observed.notna() & data.review_observed.ge(0)]
    data = data.sort_values(['seller_name', 'category', 'model_key', 'review_observed', 'listing_record_id'],
                            ascending=[True, True, True, False, True])
    data = data.drop_duplicates(['seller_name', 'category', 'model_key'])
    return data


def _model_signals(profiles, config):
    data = _source_model_reviews(profiles)
    pieces = []
    for _, source in data.groupby(['seller_name', 'category'], sort=True):
        if len(source) < config['min_source_models']:
            continue
        source = source.copy()
        source['signal'] = 0.0
        positive = source.review_observed.gt(0)
        source.loc[positive, 'signal'] = source.loc[positive, 'review_observed'].rank(method='average', pct=True) * 100
        pieces.append(source)
    if not pieces:
        return {}
    data = pd.concat(pieces, ignore_index=True)
    return {key: {'interest': float(group.signal.mean()), 'positive': bool(group.review_observed.gt(0).any()),
                  'sources': sorted(set(group.seller_name)),
                  'listing_ids': sorted(group.listing_record_id.tolist())}
            for key, group in data.groupby('model_key', sort=True)}


def _market_members(segmented, profiles):
    return profiles.merge(segmented[['canonical_product_id', 'community_id', 'category']].rename(
        columns={'category': 'segment_category'}), on='canonical_product_id', how='inner', validate='many_to_one')


def market_profiles(segmented, profiles, *, config=None, snapshot_id='snapshot'):
    """Measure every community, using review proxies before context/budget filters.

    Missing review evidence remains missing. Scores rank comparable communities
    within a category and do not measure sales or growth over time.
    """
    config = analysis_config(config)
    _validate_analysis_frames(segmented, profiles)
    signals = _model_signals(profiles, config)
    source_sizes = _source_model_reviews(profiles).groupby(['category', 'seller_name']).size().to_dict()
    members = _market_members(segmented, profiles)
    members = members.loc[members.category.eq(members.segment_category)].copy()
    members['model_key'] = members.apply(model_key, axis=1)
    groups = {(cat, cid): g for (cat, cid), g in members.groupby(['category', 'community_id'])}
    rows = []
    for (category, community), products in segmented.groupby(['category', 'community_id'], sort=True):
        listings = groups.get((category, community), members.iloc[:0])
        keys = sorted(set(listings.loc[listings.brand.map(token).ne('') & listings.model_clean.map(token).ne(''), 'model_key']))
        known = [signals[key] for key in keys if key in signals]
        sellers = sorted(set(listings.seller_name.dropna()))
        prices = pd.to_numeric(products.price_median, errors='coerce')
        prices = prices.loc[prices.gt(0) & prices.map(lambda v: math.isfinite(v))]
        coverage = len(known)/len(keys) if keys else 0
        enough = (len(keys) >= config['min_models'] and coverage >= config['review_coverage']
                  and sum(s['positive'] for s in known) >= config['min_positive_models'])
        rows.append(dict(market_id=stable_id(snapshot_id, category, community), category=category,
                         community_id=community, segment_label=sorted(products.segment_label)[0],
                         product_count=len(products), model_count=len(keys), retailer_count=len(sellers),
                         retailers='|'.join(sellers), signal_model_count=len(known),
                         positive_model_count=sum(s['positive'] for s in known), review_coverage=coverage,
                         signal_source_count=len({s for item in known for s in item['sources']}),
                         interest_index=sum(s['interest'] for s in known)/len(known) if known else None,
                         hot_score=None, hot_status='eligible_cohort' if enough else 'insufficient_evidence', is_hot=False,
                         price_min=prices.min(), price_median=prices.median(), price_max=prices.max(),
                         signal_mode='snapshot_review_proxy',
                         source_cohorts=json.dumps({seller: {
                             'model_count': int(source_sizes.get((category, seller), 0)),
                             'status': 'ready' if source_sizes.get((category, seller), 0) >= config['min_source_models']
                             else 'insufficient_source_cohort'} for seller in sellers}, sort_keys=True, ensure_ascii=False)))
    markets = pd.DataFrame(rows, columns=MARKET_COLUMNS)
    for _, cohort in markets.loc[markets.hot_status.eq('eligible_cohort')].groupby('category'):
        if len(cohort) < config['min_market_cohort']:
            markets.loc[cohort.index, 'hot_status'] = 'insufficient_market_cohort'
        elif cohort.interest_index.nunique() == 1:
            markets.loc[cohort.index, 'hot_status'] = 'undifferentiated'
        else:
            ranks = cohort.interest_index.rank(method='average', pct=True)*100
            markets.loc[cohort.index, 'hot_score'] = ranks
            markets.loc[cohort.index, 'hot_status'] = 'ready'
            markets.loc[cohort.index, 'is_hot'] = (ranks >= config['hot_percentile']) & cohort.interest_index.gt(0)
    return markets


CONTEXT_COLUMNS = [*MARKET_COLUMNS, 'opportunity_id', 'audience', 'target_retailer', 'opportunity_type',
                   'target_share', 'peer_median_share', 'is_blind_spot', 'is_underrepresented',
                   'low_model_supply', 'low_retailer_supply', 'supply_scarcity', 'gap_severity',
                   'is_actionable_gap', 'opportunity_score', 'status', 'reason',
                   'candidate_count', 'recommendation_count', 'rank']


def _context_target(profiles, audience, target):
    if audience not in {'individual', 'retailer'}:
        raise ValueError('audience must be individual or retailer.')
    if audience == 'individual':
        if target is not None:
            raise ValueError('individual audience requires target_retailer=None.')
        return None
    choices = {token(v): v for v in sorted(profiles.seller_name.dropna().unique()) if token(v)}
    if not token(target) or token(target) not in choices:
        raise ValueError(f'target_retailer must be observed; choices: {list(choices.values())}')
    return choices[token(target)]


def context_opportunities(markets, segmented, profiles, *, audience, target_retailer=None, config=None):
    """Interpret hot markets and observed catalog gaps for one audience.

    Catalog shares use the entire category catalog, independent of price filters.
    Unknown category coverage never implies a blind spot. Cold/uncertain gaps
    remain auditable without being presented as actionable opportunities.
    """
    config = analysis_config(config)
    target = _context_target(profiles, audience, target_retailer)
    catalog = profiles.copy()
    catalog['model_key'] = catalog.apply(model_key, axis=1)
    catalog = catalog.loc[catalog.brand.map(token).ne('') & catalog.model_clean.map(token).ne('')]
    totals = catalog.groupby(['category', 'seller_name']).model_key.nunique().to_dict()
    members = _market_members(segmented, catalog)
    members = members.loc[members.category.eq(members.segment_category)]
    counts = members.groupby(['category', 'community_id', 'seller_name']).model_key.nunique().to_dict()
    rows = []
    for market in markets.to_dict('records'):
        cat, cid = market['category'], market['community_id']
        sellers = sorted(seller for category, seller in totals if category == cat)
        cohort = markets.loc[markets.category.eq(cat) & markets.hot_status.eq('ready')]
        median_models = cohort.model_count.median() if len(cohort) else None
        max_models = cohort.model_count.max() if len(cohort) else None
        low_models = median_models is not None and market['model_count'] <= median_models
        low_sellers = market['retailer_count'] <= config['max_gap_retailers']
        scarcity = ((1-market['model_count']/max_models) + (1-market['retailer_count']/len(sellers)))/2 if max_models and sellers else None
        share, peer_share, severity = None, None, None
        blind, underrepresented = False, False
        coverage_known = audience == 'individual' or (cat, target) in totals
        if audience == 'retailer' and coverage_known:
            share = counts.get((cat, cid, target), 0)/totals[(cat, target)]
            peers = [counts.get((cat, cid, seller), 0)/totals[(cat, seller)] for seller in sellers if seller != target]
            peer_share = float(pd.Series(peers, dtype=float).median()) if peers else None
            blind = share == 0 and market['model_count'] >= config['min_models']
            underrepresented = bool(peer_share and 0 < share < config['underrepresentation_ratio']*peer_share)
            severity = 1.0 if blind else max(0.0, min(1.0, 1-share/peer_share)) if underrepresented else 0.0
        potential_gap = (blind or underrepresented) if audience == 'retailer' else bool(low_models or low_sellers)
        actionable = bool(potential_gap and market['is_hot'] and coverage_known)
        types = (['hot'] if market['is_hot'] else []) + (['gap'] if potential_gap or not coverage_known else [])
        for kind in types:
            status = 'ready'
            if not coverage_known:
                status, reason = 'unknown_coverage', 'Chưa có dữ liệu ngành hàng của nhà bán lẻ; chưa thể kết luận khoảng trống.'
            elif kind == 'hot':
                reason = 'Mức quan tâm tương đối cao trong snapshot; review không chứng minh tăng trưởng.'
            elif not actionable:
                status = 'low_interest' if market['hot_status'] == 'ready' else 'insufficient_evidence'
                reason = 'Ít hiện diện/cung quan sát nhưng chưa đủ tín hiệu quan tâm để coi là cơ hội nhập hàng.'
            elif audience == 'individual':
                reason = 'Mức quan tâm cao và ít ' + ('dòng máy' if low_models else 'sàn hiện diện') + ' trong catalog khảo sát.'
            else:
                reason = 'Chưa thấy dòng máy trong phân khúc của nhà bán lẻ.' if blind else 'Tỷ trọng danh mục trong phân khúc thấp so với trung vị đối thủ.'
            score = market['hot_score'] if kind == 'hot' else market['hot_score']*(severity if audience == 'retailer' else scarcity) if actionable else None
            rows.append({**market, 'opportunity_id': stable_id(market['market_id'], audience, target, kind),
                         'audience': audience, 'target_retailer': target, 'opportunity_type': kind,
                         'target_share': share, 'peer_median_share': peer_share, 'is_blind_spot': blind,
                         'is_underrepresented': underrepresented, 'low_model_supply': bool(low_models),
                         'low_retailer_supply': bool(low_sellers), 'supply_scarcity': scarcity,
                         'gap_severity': severity, 'is_actionable_gap': actionable,
                         'opportunity_score': score, 'status': status, 'reason': reason,
                         'candidate_count': 0, 'recommendation_count': 0, 'rank': None})
    result = pd.DataFrame(rows, columns=CONTEXT_COLUMNS)
    if len(result):
        result = result.sort_values(['category', 'opportunity_type', 'opportunity_score', 'opportunity_id'],
                                    ascending=[True, True, False, True], na_position='last').reset_index(drop=True)
        result['rank'] = result.groupby(['category', 'opportunity_type']).cumcount()+1
    return result


FIT_COMPONENTS = ['price', 'cpu', 'gpu', 'ram', 'storage']
V2_CANDIDATE_COLUMNS = [*PROFILE_COLUMNS, *EVIDENCE_COLUMNS, 'market_id', 'community_id', 'audience',
                        'target_retailer', 'opportunity_id', 'candidate_id', 'model_key', 'novelty_status',
                        'status', 'reason', 'model_interest_index', 'interest_source_listings', 'fit_score',
                        'evidence_coverage', *[f'{c}_{suffix}' for c in FIT_COMPONENTS for suffix in ['fit', 'reference']],
                        'cpu_reference_metric', 'gpu_reference_metric', 'component_weights', 'missing_components', 'rank']


@dataclass(frozen=True)
class MarketAnalysis:
    """V2 result tables; each recommendation is an eligible candidate row."""

    markets: pd.DataFrame
    opportunities: pd.DataFrame
    candidates: pd.DataFrame
    recommendations: pd.DataFrame
    config: dict
    snapshot_id: str


def _ratio_fit(value, reference):
    value, reference = number(value), number(reference)
    if value is None or reference is None or value <= 0 or reference <= 0:
        return None
    return min(value, reference)/max(value, reference)


def _usable_benchmark(row, component):
    return (row.get(f'{component}_benchmark_status') == 'verified'
            and row.get(f'{component}_match_confidence') in {'high', 'medium'}
            and number(row.get(f'{component}_score'), 0) > 0 and bool(token(row.get(f'{component}_metric'))))


def _fit_references(listings, market):
    observed = [row for row in listings if row.get('lineage_status') == 'verified'
                and all(token(row.get(f)) for f in ['brand', 'model_clean', 'cpu_model'])
                and all(number(row.get(f), 0) > 0 for f in ['ram_gb', 'storage_gb'])]
    configs = {}
    for row in sorted(observed, key=lambda r: r['listing_record_id']):
        # Model + actual hardware, independent of retailer/listing duplication.
        key = (model_key(row), token(row.get('cpu_model')), number(row.get('ram_gb')),
               number(row.get('storage_gb')), token(row.get('gpu_model')))
        configs.setdefault(key, []).append(row)
    references = {'price': market['price_median']}
    for component, field in [('ram', 'ram_gb'), ('storage', 'storage_gb')]:
        values = [rows[0][field] for rows in configs.values()]
        references[component] = float(pd.Series(values, dtype=float).median()) if values else None
    for component in ['cpu', 'gpu']:
        buckets = defaultdict(list)
        for rows in configs.values():
            by_metric = defaultdict(list)
            for row in rows:
                if _usable_benchmark(row, component):
                    group = row.get('gpu_group', 'unknown') if component == 'gpu' else 'all'
                    if component == 'gpu' and group == 'unknown':
                        continue
                    by_metric[(group, row[f'{component}_metric'])].append(row[f'{component}_score'])
            for key, values in by_metric.items():
                buckets[key].append(float(pd.Series(values, dtype=float).median()))
        selected = {}
        for group in sorted({group for group, _ in buckets}):
            metrics = sorted((metric for g, metric in buckets if g == group),
                             key=lambda metric: (-len(buckets[(group, metric)]), metric))
            metric = metrics[0]
            selected[group] = (metric, float(pd.Series(buckets[(group, metric)], dtype=float).median()))
        references[component] = selected
    return references


def _scored_candidate(row, market, opportunity, references, signals, presence, weights, config):
    status, reason = candidate_status(row, opportunity['target_retailer'] or 'ALL_MARKET', presence,
                                      market['price_min'], market['price_max'])
    if row['category'] != market['category']:
        status, reason = 'excluded', 'Ngành hàng listing không khớp phân khúc.'
    result = {**row, 'market_id': market['market_id'], 'community_id': market['community_id'],
              'audience': opportunity['audience'], 'target_retailer': opportunity['target_retailer'],
              'opportunity_id': opportunity['opportunity_id'], 'candidate_id': stable_id(opportunity['opportunity_id'], row['listing_record_id']),
              'model_key': model_key(row), 'novelty_status': status if opportunity['audience'] == 'retailer' else 'not_applicable',
              'rank': None, 'cpu_reference_metric': None, 'gpu_reference_metric': None,
              'component_weights': json.dumps(weights, sort_keys=True)}
    for component in FIT_COMPONENTS:
        value = row.get({'price': 'price_vnd', 'ram': 'ram_gb', 'storage': 'storage_gb'}.get(component, f'{component}_score'))
        if component in {'cpu', 'gpu'}:
            group = row.get('gpu_group', 'unknown') if component == 'gpu' else 'all'
            metric, reference = references[component].get(group, (None, None))
            result[f'{component}_reference_metric'] = metric
            if not _usable_benchmark(row, component) or row.get(f'{component}_metric') != metric:
                value = None
        else:
            reference = references[component]
        result[f'{component}_reference'] = reference
        result[f'{component}_fit'] = _ratio_fit(value, reference) if component in weights else None
    available = {c: weight for c, weight in weights.items() if result[f'{c}_fit'] is not None}
    coverage = sum(available.values())
    result['evidence_coverage'] = coverage
    result['fit_score'] = 100*sum(w*result[f'{c}_fit'] for c, w in available.items())/coverage if coverage else None
    missing = [c for c in weights if result[f'{c}_fit'] is None]
    result['missing_components'] = json.dumps(missing)
    signal = signals.get(result['model_key'], {})
    result['model_interest_index'] = signal.get('interest')
    result['interest_source_listings'] = json.dumps(signal.get('listing_ids', []))
    if status in ELIGIBLE:
        if result['cpu_fit'] is None or coverage + 1e-9 < config['min_evidence_coverage']:
            status, reason = 'needs_verification', 'Thiếu benchmark CPU cùng metric hoặc độ phủ bằng chứng chưa đạt ngưỡng.'
        elif result['fit_score'] + 1e-9 < config['min_fit_score']:
            status, reason = 'excluded', 'Độ phù hợp cấu hình thấp hơn ngưỡng.'
        elif status == 'representative':
            reason = 'Cấu hình quan sát đại diện phù hợp với thị trường.'
    details = []
    for component in weights:
        fit = result[f'{component}_fit']
        details.append(f'{component.upper()}: {fit:.3f}' if fit is not None else f'{component.upper()}: thiếu bằng chứng')
    score_text = f"{result['fit_score']:.2f}" if result['fit_score'] is not None else 'NA'
    result['status'] = status
    result['reason'] = (f"{reason} {'; '.join(details)}. Fit {score_text}/100; bằng chứng {coverage:.0%}; "
                        f"listing {row['listing_record_id']}.")
    return result


def analyze_markets(segmented, profiles, *, audience, target_retailer=None, category=None,
                    price_min=None, price_max=None, top_k=5, config=None, snapshot_id='snapshot'):
    """Analyze observed markets and recommend up to K distinct models/opportunity.

    ``profiles`` must be built by :func:`evidence_profiles`, before any filtering.
    This pure API raises ValueError for malformed context, thresholds or schemas;
    sparse evidence returns typed empty tables/statuses rather than invented fits.
    Benchmarks and review evidence are already attached to the input profiles.
    """
    config = analysis_config(config)
    if type(top_k) is not int or top_k < 1:
        raise ValueError('top_k must be a positive integer.')
    if category not in {None, 'laptop', 'smartphone'}:
        raise ValueError('category must be laptop or smartphone.')
    for value in [price_min, price_max]:
        if value is not None and (isinstance(value, bool) or number(value) is None or number(value) < 0):
            raise ValueError('Price bounds must be finite nonnegative numbers.')
    low = number(price_min, 0)
    high = number(price_max, math.inf)
    if low > high:
        raise ValueError('price_min must not exceed price_max.')
    markets = market_profiles(segmented, profiles, config=config, snapshot_id=snapshot_id)
    opportunities = context_opportunities(markets, segmented, profiles, audience=audience,
                                           target_retailer=target_retailer, config=config)
    if category:
        markets = markets.loc[markets.category.eq(category)].reset_index(drop=True)
        opportunities = opportunities.loc[opportunities.category.eq(category)]
    opportunities = opportunities.loc[opportunities.price_min.le(high) & opportunities.price_max.ge(low)].copy()
    signals = _model_signals(profiles, config)
    presence = defaultdict(list)
    for row in profiles.to_dict('records'):
        presence[(token(row['seller_name']), model_key(row))].append(row)
    members = _market_members(segmented, profiles)
    pools = {(cat, cid): g.to_dict('records') for (cat, cid), g in members.groupby(['segment_category', 'community_id'])}
    rows = []
    for opportunity in opportunities.to_dict('records'):
        if opportunity['status'] != 'ready':
            continue
        listings = pools.get((opportunity['category'], opportunity['community_id']), [])
        compatible = [r for r in listings if r['category'] == opportunity['category']]
        references = _fit_references(compatible, opportunity)
        weights = config[f"{opportunity['category']}_weights"]
        for row in listings:
            candidate = _scored_candidate(row, opportunity, opportunity, references, signals, presence, weights, config)
            if not low <= number(row.get('price_vnd'), -1) <= high:
                candidate.update(status='excluded', reason='Giá listing nằm ngoài ngân sách yêu cầu. '+candidate['reason'])
            rows.append(candidate)
    candidates = pd.DataFrame(rows, columns=V2_CANDIDATE_COLUMNS)
    selected = candidates.loc[candidates.status.isin(ELIGIBLE)].copy()
    selected['_configuration_only'] = selected.novelty_status.eq('eligible_new_configuration')
    selected = selected.sort_values(['opportunity_id', 'fit_score', 'evidence_coverage', 'model_interest_index',
                                     '_configuration_only', 'candidate_id'], ascending=[True, False, False, False, True, True],
                                    na_position='last').drop_duplicates(['opportunity_id', 'model_key'])
    selected['rank'] = selected.groupby('opportunity_id').cumcount()+1
    recommendations = selected.loc[selected['rank'].le(top_k)].drop(columns='_configuration_only')
    candidates['rank'] = candidates.candidate_id.map(recommendations.set_index('candidate_id')['rank'])
    opportunities['candidate_count'] = opportunities.opportunity_id.map(candidates.loc[candidates.status.isin(ELIGIBLE)].groupby('opportunity_id').size()).fillna(0).astype(int)
    opportunities['recommendation_count'] = opportunities.opportunity_id.map(recommendations.groupby('opportunity_id').size()).fillna(0).astype(int)
    opportunities.loc[opportunities.status.eq('ready') & opportunities.recommendation_count.eq(0), 'reason'] += ' Chưa có mẫu máy bổ sung đủ bằng chứng để đề xuất.'
    return MarketAnalysis(markets, opportunities.reset_index(drop=True),
                          candidates.sort_values(['opportunity_id', 'candidate_id']).reset_index(drop=True),
                          recommendations.sort_values(['opportunity_id', 'rank']).reset_index(drop=True), config, snapshot_id)
