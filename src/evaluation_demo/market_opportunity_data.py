"""Validated snapshot loading and the boundary from observed specs to TV5."""

from dataclasses import dataclass
import hashlib
import json
from pathlib import Path

import numpy as np
import pandas as pd

from src.market_graph.market_exports import (
    MANIFEST_FILE, ROOT, SCHEMA_VERSION, TABLE_FILES, file_hash, input_paths,
)
from src.market_graph.market_opportunities import (
    CANDIDATE_COLUMNS, ELIGIBLE, HARDWARE, OPPORTUNITY_COLUMNS, number, token,
)


DEFAULT_WORK_DIR = ROOT / "data/market_graph"
BENCHMARK_PATH = Path(__file__).parent / "outputs/tables/table_10_1_model_benchmark_3d.csv"


@dataclass(frozen=True)
class MarketBundle:
    opportunities: pd.DataFrame
    candidates: pd.DataFrame
    recommendations: pd.DataFrame
    products: pd.DataFrame
    segmented: pd.DataFrame
    manifest: dict
    fingerprint: str


def bundle_signature(work_dir=DEFAULT_WORK_DIR):
    """Cheap cache invalidation; load_market_bundle checks actual SHA-256 on miss."""
    work_dir = Path(work_dir)
    paths = [*input_paths(work_dir, ROOT / "data/processed").values(),
             work_dir / "reports" / MANIFEST_FILE,
             *(work_dir / "reports" / f for f in TABLE_FILES.values())]
    return tuple((str(p), p.stat().st_mtime_ns, p.stat().st_size) for p in paths)


def load_market_bundle(work_dir=DEFAULT_WORK_DIR, processed_dir=ROOT / "data/processed"):
    work_dir = Path(work_dir)
    reports = work_dir / "reports"
    manifest = json.loads((reports / MANIFEST_FILE).read_text(encoding="utf-8"))
    if manifest.get("schema_version") != SCHEMA_VERSION:
        raise ValueError("Phiên bản bảng phân tích chưa được hỗ trợ. Cần xuất lại kết quả.")
    paths = input_paths(work_dir, processed_dir)
    if set(manifest.get("inputs", {})) != set(paths) or any(
        file_hash(path) != manifest["inputs"][key] for key, path in paths.items()
    ):
        raise ValueError("Dữ liệu thị trường chưa đồng bộ với snapshot. Cần xuất lại kết quả phân tích.")
    frames = []
    for key, filename in TABLE_FILES.items():
        path = reports / filename
        if file_hash(path) != manifest.get("outputs", {}).get(filename):
            raise ValueError("Các bảng thị trường chưa đồng bộ; cần xuất lại cùng một lần chạy.")
        frame = pd.read_csv(path, keep_default_na=False)
        required = OPPORTUNITY_COLUMNS if key == "opportunities" else CANDIDATE_COLUMNS
        if not set(required) <= set(frame) or len(frame) != manifest.get("counts", {}).get(key):
            raise ValueError("Schema hoặc số dòng bảng thị trường không hợp lệ.")
        numeric = (set(OPPORTUNITY_COLUMNS) - {"opportunity_id", "community_id", "category", "segment_label", "gap_type",
                                               "target_retailer", "status", "reason", "retailers"}) if key == "opportunities" else {
            "ram_gb", "storage_gb", "screen_size_inch", "battery_wh", "battery_mah", "charger_watt", "camera_mp",
            "price_vnd", "review_count_normalized", "review_signal", "price_distance", "rank",
        }
        for field in numeric:
            frame[field] = pd.to_numeric(frame[field], errors="coerce")
        frames.append(frame)
    opportunities, candidates, recommendations = frames
    if (not opportunities.opportunity_id.is_unique or not candidates.candidate_id.is_unique
            or not recommendations.candidate_id.is_unique
            or not set(candidates.opportunity_id) <= set(opportunities.opportunity_id)
            or not set(recommendations.candidate_id) <= set(candidates.candidate_id)
            or not recommendations.status.isin(ELIGIBLE).all()
            or recommendations.groupby("opportunity_id").size().gt(5).any()
            or recommendations.duplicated(["opportunity_id", "model_key"]).any()):
        raise ValueError("Liên kết giữa cơ hội và ứng viên không hợp lệ.")
    products = pd.read_csv(work_dir / "canonical_products.csv")
    if not {"category", "brand", "model_clean", "retailers", "price_median", "canonical_product_id"} <= set(products):
        raise ValueError("Bảng danh mục thị trường không đủ trường để so sánh.")
    fingerprint = hashlib.sha256(json.dumps([manifest["inputs"], manifest["outputs"]], sort_keys=True).encode()).hexdigest()
    segmented = pd.read_csv(work_dir / "canonical_products_segmented.csv")
    return MarketBundle(*frames, products, segmented, manifest, fingerprint)


def candidate_frame(candidate, target, split):
    from demo_data import prediction_frame

    category = candidate.get("category")
    if category not in {"laptop", "smartphone"} or candidate.get("status") not in ELIGIBLE:
        raise ValueError("Ứng viên chưa đủ bằng chứng để định giá.")
    if not all(token(candidate.get(f)) for f in ["brand", "model_clean", "cpu_model"]) or any(
        number(candidate.get(f), 0) <= 0 for f in ["ram_gb", "storage_gb"]
    ):
        raise ValueError("Cấu hình thiếu hoặc có RAM/bộ nhớ không hợp lệ.")
    # A strict allowlist excludes price, graph labels and competitor review/stock.
    product = {field: candidate.get(field) or None for field in HARDWARE}
    product["seller_name"] = target
    frame = prediction_frame(product, category, split)
    if frame.seller_name.iloc[0] not in set(split.X_train.seller_name.dropna()):
        raise ValueError("Nhà bán lẻ chưa có trong dữ liệu huấn luyện; chưa thể định giá kịch bản này.")
    warnings = ["Kịch bản niêm yết giả định: thiếu review và tồn kho tại nhà bán lẻ mục tiêu; mô hình xử lý dữ liệu thiếu."]
    labels = {"brand": "thương hiệu", "model_clean": "dòng máy", "cpu_model": "CPU", "gpu_model": "GPU",
              "display_type_norm": "công nghệ màn hình", "network_type_norm": "mạng", "ram_gb": "RAM",
              "storage_gb": "bộ nhớ", "screen_size_inch": "kích thước màn hình"}
    for field in ("brand", "model_clean", "cpu_model", "gpu_model", "display_type_norm", "network_type_norm"):
        if field in frame and token(frame[field].iloc[0]) and frame[field].iloc[0] not in set(split.X_train[field].dropna()):
            warnings.append(f"Thông tin {labels[field]} chưa được quan sát trong dữ liệu huấn luyện.")
    for field in ("ram_gb", "storage_gb", "screen_size_inch"):
        value = number(candidate.get(field))
        known = pd.to_numeric(split.X_train[field], errors="coerce").dropna()
        if value is not None and not known.empty and (value < known.min() or value > known.max()):
            warnings.append(f"Thông số {labels[field]} nằm ngoài dải giá trị trong dữ liệu huấn luyện.")
    missing = [field for field in HARDWARE if not token(candidate.get(field))]
    if missing:
        warnings.append("Một số thông số phụ chưa có trong nguồn; mô hình sử dụng cách xử lý giá trị thiếu đã học.")
    return frame, warnings


def pricing_key(candidate, target, model_key, model_fingerprint):
    fields = {f: candidate.get(f) for f in ["candidate_id", "category", *HARDWARE]}
    fields = {k: None if v is None or pd.isna(v) else v for k, v in fields.items()}
    return hashlib.sha256(json.dumps([fields, target, model_key, model_fingerprint], sort_keys=True, default=str).encode()).hexdigest()


def estimate_candidate(candidate, target, model_key, split, model, benchmark):
    frame, warnings = candidate_frame(candidate, target, split)
    price = float(model.predict(frame)[0])
    if not np.isfinite(price) or price <= 0:
        raise ValueError("Giá mô hình trả về không hợp lệ.")
    rows = benchmark.loc[benchmark.category.eq(candidate["category"]) & benchmark.model.eq(model_key)]
    if len(rows) != 1 or number(rows.iloc[0].mdape_pct) is None:
        raise ValueError("Thiếu sai số tham chiếu của đúng mô hình và ngành hàng.")
    mdape = float(rows.iloc[0].mdape_pct) / 100
    return {"candidate_id": candidate["candidate_id"], "target_retailer": target, "model": model_key,
            "predicted_price_vnd": price, "reference_low_vnd": max(0, price * (1 - mdape)),
            "reference_high_vnd": price * (1 + mdape), "mdape_pct": mdape * 100,
            "warnings": warnings, "pricing_status": "estimated"}


def download_csv(rows, predictions, target, model_key):
    output = rows.copy()
    output["pricing_target"] = target
    output["pricing_model"] = model_key
    for field in ["predicted_price_vnd", "reference_low_vnd", "reference_high_vnd", "mdape_pct"]:
        output[field] = [predictions.get(cid, {}).get(field) if (
            predictions.get(cid, {}).get("target_retailer") == target
            and predictions.get(cid, {}).get("model") == model_key
        ) else None for cid in output.candidate_id]
    output["pricing_status"] = np.where(output.predicted_price_vnd.notna(), "estimated", "not_estimated")
    output["pricing_error"] = [predictions.get(cid, {}).get("pricing_error", "") for cid in output.candidate_id]
    # Spreadsheet downloads should not interpret catalog text as formulas.
    for column in output.select_dtypes(include=["object", "string"]).columns:
        output[column] = output[column].map(lambda v: "'" + v if isinstance(v, str) and v.lstrip().startswith(("=", "+", "-", "@")) else v)
    return output.to_csv(index=False).encode("utf-8-sig")
