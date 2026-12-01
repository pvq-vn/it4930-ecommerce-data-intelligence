"""File boundary for the retailer analysis; published tables share one manifest."""

from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path

import pandas as pd

from src.market_graph.market_opportunities import build_opportunities, listing_profiles


ROOT = Path(__file__).resolve().parents[2]
MARKET_INPUTS = ["canonical_products_segmented.csv", "louvain_segments.csv", "structural_holes.csv",
                 "canonical_listings.jsonl"]
PROCESSED_INPUTS = ["products_cleaned.jsonl", "products_processed.jsonl", "listing_id_crosswalk.csv"]
TABLE_FILES = {"opportunities": "market_opportunities.csv", "candidates": "product_candidates.csv",
               "recommendations": "product_recommendations.csv"}
SCHEMA_VERSION = 1
MANIFEST_FILE = "market_opportunities_manifest.json"


def file_hash(path):
    digest = hashlib.sha256()
    with Path(path).open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def input_paths(work_dir, processed_dir):
    paths = {**{f"market/{name}": Path(work_dir) / name for name in MARKET_INPUTS},
             **{f"processed/{name}": Path(processed_dir) / name for name in PROCESSED_INPUTS}}
    catalog = Path(work_dir) / "canonical_products.csv"
    if catalog.exists():
        paths["market/canonical_products.csv"] = catalog
    return paths


def read_jsonl(path):
    with Path(path).open(encoding="utf-8") as stream:
        return [json.loads(line) for line in stream if line.strip()]


def export_opportunities(work_dir, processed_dir=ROOT / "data/processed"):
    work_dir, processed_dir = Path(work_dir), Path(processed_dir)
    paths = input_paths(work_dir, processed_dir)
    fingerprints = {key: file_hash(path) for key, path in paths.items()}
    profiles = listing_profiles(
        read_jsonl(work_dir / "canonical_listings.jsonl"),
        read_jsonl(processed_dir / "products_cleaned.jsonl"),
        read_jsonl(processed_dir / "products_processed.jsonl"),
        pd.read_csv(processed_dir / "listing_id_crosswalk.csv", dtype=str),
    )
    frames = build_opportunities(
        *(pd.read_csv(work_dir / name) for name in MARKET_INPUTS[:3]), profiles,
    )
    reports = work_dir / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    outputs = {}
    for key, frame in zip(TABLE_FILES, frames):
        path = reports / TABLE_FILES[key]
        # Publish the manifest last: a partial write cannot look like a valid bundle.
        temporary = path.with_suffix(".csv.tmp")
        frame.to_csv(temporary, index=False, encoding="utf-8-sig")
        temporary.replace(path)
        outputs[TABLE_FILES[key]] = file_hash(path)
    manifest = {
        "schema_version": SCHEMA_VERSION,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "snapshot_label": "Snapshot trong bộ dữ liệu; không có thời điểm khảo sát thống nhất.",
        "inputs": fingerprints, "outputs": outputs,
        "counts": {key: len(frame) for key, frame in zip(TABLE_FILES, frames)},
        "lineage_status": profiles.lineage_status.value_counts().to_dict(),
        "rules": {"max_models_per_gap": 5, "review_signal": "max observed listing review count per eligible model",
                  "candidate_order": "new model, review descending, distance to segment median, stable IDs",
                  "minimum_specs": ["brand", "model_clean", "cpu_model", "ram_gb", "storage_gb"],
                  "legacy_gaps_preserved": True},
    }
    write_opportunity_report(reports, frames[0], frames[2])
    manifest_path = reports / MANIFEST_FILE
    temporary = manifest_path.with_suffix(".json.tmp")
    temporary.write_text(json.dumps(manifest, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(manifest_path)
    return manifest


def write_opportunity_report(reports, opportunities, recommendations):
    path = reports / "market_gaps_report.md"
    marker = "## Ứng viên bổ sung danh mục"
    original = path.read_text(encoding="utf-8") if path.exists() else "# Phân tích thị trường\n"
    lines = [original.split(marker)[0].rstrip(), "", marker, "",
             f"Đã đối chiếu {len(opportunities)} khoảng trống; có {len(recommendations)} gợi ý dòng máy/cấu hình.",
             "Review là tín hiệu tích lũy trong snapshot, không phải doanh số hoặc xu hướng tăng.",
             "Giá dưới đây là giá listing quan sát; tab Cơ hội kinh doanh hiển thị giá tại nguồn, không tự định giá.", ""]
    for opp in opportunities.to_dict("records"):
        lines += [f"### {opp['target_retailer']} · {opp['segment_label']}", "",
                  f"Trạng thái: {opp['status']}. {opp['reason']}",
                  f"Số dòng máy: {opp['model_count']}; review/sản phẩm: {opp['reviews_per_product']:.2f}; "
                  f"ứng viên đủ điều kiện: {opp['candidate_count']}."]
        rows = recommendations.loc[recommendations.opportunity_id.eq(opp["opportunity_id"])].sort_values("rank")
        if rows.empty:
            lines += ["Chưa có ứng viên đủ bằng chứng để đề xuất.", ""]
        for row in rows.to_dict("records"):
            lines += [f"- {row['brand']} {row['model_clean']} · {row['cpu_model']} · "
                      f"RAM {row['ram_gb']:g} GB / {row['storage_gb']:g} GB · "
                      f"{row['price_vnd']:,.0f} đ tại {row['seller_name']}. {row['reason']} "
                      f"Nguồn listing: `{row['listing_record_id']}`."]
        lines += [""]
    path.write_text("\n".join(lines), encoding="utf-8")


ANALYSIS_TABLE_FILES = {'markets': 'market_segments.csv', 'opportunities': 'market_opportunities.csv',
                        'candidates': 'product_candidates.csv', 'recommendations': 'product_recommendations.csv'}
ANALYSIS_REPORT_FILE = 'market_opportunities_report.md'


def _spreadsheet_safe(frame):
    output = frame.copy()
    for field in output.select_dtypes(include=['object', 'string']).columns:
        output[field] = output[field].map(lambda v: "'"+v if isinstance(v, str) and v.lstrip().startswith(('=', '+', '-', '@')) else v)
    return output


def _analysis_report(bundle, audience, target):
    import html

    def display(value):
        return html.escape(str(value)).replace('\n', ' ').replace('\r', ' ')

    lines = ['# Cơ hội thị trường trong snapshot', '',
             f'Đối tượng: {audience}; nhà bán lẻ: {display(target or "không áp dụng")}.',
             'Review là tín hiệu thay thế về mức quan tâm tích lũy, không phải doanh số hoặc xu hướng tăng trưởng.',
             'Snapshot không có thời điểm khảo sát thống nhất; ít cung chỉ tính trong catalog đã quan sát.',
             'Giá là giá listing khảo sát, chưa phải giá nhập hoặc lợi nhuận; chưa xác nhận khả năng cung ứng.',
             f'Snapshot ID: `{bundle.snapshot_id}`. Config hiệu lực:', '',
             '```json', json.dumps(bundle.config, ensure_ascii=False, sort_keys=True, indent=2), '```', '',
             f'{len(bundle.markets)} thị trường, {int(bundle.markets.is_hot.sum())} hot, '
             f'{len(bundle.opportunities)} mục cơ hội, {len(bundle.recommendations)} gợi ý theo cơ hội.', '',
             '## Bằng chứng của tất cả thị trường', '']
    for market in bundle.markets.to_dict('records'):
        interest = market['interest_index']
        lines.append(f"- {display(market['segment_label'])} (`{display(market['community_id'])}`): "
                     f"{market['model_count']} dòng máy, {market['retailer_count']} sàn; "
                     f"interest={interest}, hot={market['hot_score']}; coverage={market['review_coverage']:.0%}, "
                     f"{market['signal_source_count']} nguồn tín hiệu; {market['hot_status']}. "
                     f"Cohort từng sàn: {display(market['source_cohorts'])}.")
    for opportunity in bundle.opportunities.to_dict('records'):
        lines += ['', f"## {display(opportunity['segment_label'])} · {opportunity['opportunity_type']}", '',
                  f"Trạng thái: {opportunity['status']}. {display(opportunity['reason'])}",
                  f"Điểm cơ hội: {opportunity['opportunity_score']}; target share: {opportunity['target_share']}; "
                  f"peer median: {opportunity['peer_median_share']}; supply scarcity: {opportunity['supply_scarcity']}."]
        recs = bundle.recommendations.loc[bundle.recommendations.opportunity_id.eq(opportunity['opportunity_id'])]
        if recs.empty:
            lines.append('Chưa có ứng viên đủ bằng chứng để đề xuất.')
        for row in recs.to_dict('records'):
            lines += [f"- **{display(row['brand'])} {display(row['model_clean'])}**: "
                      f"{display(row['cpu_model'])}; RAM {row['ram_gb']:g} GB / {row['storage_gb']:g} GB; "
                      f"{row['price_vnd']:,.0f} đ tại {display(row['seller_name'])}.",
                      f"  {display(row['reason'])}"]
            for component in bundle.config[f"{row['category']}_weights"]:
                field = {'price': 'price_vnd', 'ram': 'ram_gb', 'storage': 'storage_gb'}.get(component, f'{component}_score')
                metric = row.get(f'{component}_reference_metric')
                lines.append(f"  {component.upper()}: giá trị={display(row.get(field))}; "
                             f"tham chiếu={display(row.get(f'{component}_reference'))}; metric={display(metric)}.")
            lines.append(f"  Novelty: {row['novelty_status']}; model interest: {row['model_interest_index']}; "
                         f"nguồn review listing: {display(row['interest_source_listings'])}.")
    return '\n'.join(lines)+'\n'


def export_market_analysis(work_dir, processed_dir=ROOT/'data/processed', *, audience,
                           target_retailer=None, category=None, price_min=None, price_max=None,
                           top_k=5, config=None, config_path=None, output_dir=None):
    """Export schema-2 analysis without changing Step 4 or schema-1 artifacts.

    All inputs/config are validated and outputs staged before publication. The
    manifest is published last; readers must verify its hashes to accept a bundle.
    """
    import tempfile
    from src.market_graph.market_opportunities import analyze_markets, evidence_profiles

    work_dir, processed_dir = Path(work_dir), Path(processed_dir)
    output_dir = Path(output_dir) if output_dir is not None else work_dir/'reports/opportunity_analysis'
    if output_dir.resolve() == (work_dir/'reports').resolve():
        raise ValueError('V2 output cannot overwrite the legacy reports directory.')
    paths = {**{f'market/{name}': work_dir/name for name in [
        'canonical_products_segmented.csv', 'canonical_listings.jsonl',
        'laptop_benchmarks.jsonl', 'smartphone_benchmarks.jsonl']},
        **{f'processed/{name}': processed_dir/name for name in PROCESSED_INPUTS}}
    fingerprints = {key: file_hash(path) for key, path in paths.items()}
    config_file_hash = None
    if config_path is not None:
        if config is not None:
            raise ValueError('Provide config or config_path, not both.')
        config_path = Path(config_path)
        config_bytes = config_path.read_bytes()
        config_file_hash = hashlib.sha256(config_bytes).hexdigest()
        config = json.loads(config_bytes)
    profiles = evidence_profiles(
        read_jsonl(work_dir/'canonical_listings.jsonl'), read_jsonl(processed_dir/'products_cleaned.jsonl'),
        read_jsonl(processed_dir/'products_processed.jsonl'),
        pd.read_csv(processed_dir/'listing_id_crosswalk.csv', dtype=str, keep_default_na=False),
        read_jsonl(work_dir/'laptop_benchmarks.jsonl') + read_jsonl(work_dir/'smartphone_benchmarks.jsonl'))
    snapshot_id = hashlib.sha256(json.dumps(fingerprints, sort_keys=True).encode()).hexdigest()[:20]
    bundle = analyze_markets(pd.read_csv(work_dir/'canonical_products_segmented.csv'), profiles,
                             audience=audience, target_retailer=target_retailer, category=category,
                             price_min=price_min, price_max=price_max, top_k=top_k, config=config, snapshot_id=snapshot_id)
    protected = {path.resolve() for path in paths.values()}
    if config_path is not None:
        protected.add(config_path.resolve())
    protected.update((work_dir/'reports'/name).resolve() for name in [*TABLE_FILES.values(), MANIFEST_FILE, 'market_gaps_report.md'])
    names = [*ANALYSIS_TABLE_FILES.values(), ANALYSIS_REPORT_FILE, MANIFEST_FILE]
    if any((output_dir/name).resolve() in protected for name in names):
        raise ValueError('Output would overwrite an input or legacy artifact.')
    output_dir.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='.analysis-', dir=output_dir) as temporary:
        staging = Path(temporary)
        for key, name in ANALYSIS_TABLE_FILES.items():
            _spreadsheet_safe(getattr(bundle, key)).to_csv(staging/name, index=False, encoding='utf-8-sig')
        target = bundle.opportunities.target_retailer.dropna()
        (staging/ANALYSIS_REPORT_FILE).write_text(_analysis_report(bundle, audience, target.iloc[0] if len(target) else target_retailer), encoding='utf-8')
        if fingerprints != {key: file_hash(path) for key, path in paths.items()}:
            raise ValueError('Inputs changed during analysis; outputs were not published.')
        if config_path is not None and file_hash(config_path) != config_file_hash:
            raise ValueError('Config changed during analysis; outputs were not published.')
        outputs = {name: file_hash(staging/name) for name in names if name != MANIFEST_FILE}
        manifest = {'schema_version': 2, 'snapshot_id': snapshot_id,
                    'generated_at': datetime.now(timezone.utc).isoformat(),
                    'snapshot_label': 'Snapshot không có thời điểm khảo sát thống nhất.',
                    'signal_mode': 'snapshot_review_proxy', 'audience': audience,
                    'target_retailer': target.iloc[0] if len(target) else target_retailer,
                    'filters': {'category': category, 'price_min': price_min, 'price_max': price_max, 'top_k': top_k},
                    'config': bundle.config,
                    'config_sha256': hashlib.sha256(json.dumps(bundle.config, sort_keys=True).encode()).hexdigest(),
                    'inputs': fingerprints, 'outputs': outputs,
                    'counts': {key: len(getattr(bundle, key)) for key in ANALYSIS_TABLE_FILES},
                    'lineage_status': profiles.lineage_status.value_counts().to_dict(),
                    'review_status': profiles.review_status.value_counts().to_dict()}
        if config_path is not None:
            manifest['config_file_sha256'] = config_file_hash
        (staging/MANIFEST_FILE).write_text(json.dumps(manifest, ensure_ascii=False, indent=2, allow_nan=False), encoding='utf-8')
        for name in names:  # manifest is intentionally last
            (staging/name).replace(output_dir/name)
    return manifest
