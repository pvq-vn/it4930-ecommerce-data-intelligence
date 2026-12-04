"""Serve the integrated pricing models, enriched market catalog, and compatibility guardrails."""

from __future__ import annotations

import re
import sys
from pathlib import Path

import numpy as np
import pandas as pd

_THIS_DIR = str(Path(__file__).resolve().parent)
if _THIS_DIR not in sys.path:
    sys.path.insert(0, _THIS_DIR)

from explainability import explain_lightgbm, vnd_contributions
from model_loader import canonicalize_input, load_model
from prepare_test_data import REPO_ROOT, load_tv7_flags, prepare_tv5_splits


TV6_REVIEW_FEATURES_PATH = REPO_ROOT / "data" / "tv6" / "tv5_review_features.csv"
UNKNOWN_TOKENS = {"", "unknown", "n/a", "none", "null", "nan"}
DIRTY_NETWORK_RE = re.compile(r"\d[,.]\d{3}|vnđ|vnd", flags=re.IGNORECASE)
NON_APPLE_LAPTOP_CPU_RE = re.compile(
    r"snapdragon|mediatek|dimensity|helio|exynos|unisoc|kirin|tensor|ryzen|amd|pentium|celeron",
    flags=re.IGNORECASE,
)
NON_APPLE_GPU_RE = re.compile(r"rtx|gtx|geforce|nvidia|quadro", flags=re.IGNORECASE)
APPLE_SILICON_CPU_RE = re.compile(r"\bapple\s+[ma]\d|\b[ma][1-9]\b", flags=re.IGNORECASE)
DISCRETE_GPU_RE = re.compile(r"\b(?:rtx|gtx|geforce|quadro|radeon\s*rx|rx\s*\d{3,4}|arc\s*a\d{3})\b", flags=re.IGNORECASE)
GAMING_LINE_RE = re.compile(
    r"\b(?:gaming|nitro|predator|helios|triton|rog|strix|zephyrus|scar|tuf|legion|loq|victus|omen|"
    r"katana|raider|titan|cyborg|stealth|crosshair|sword|vector|pulse|bravo|alpha|alienware|aorus|g15|g16|redmagic)\b",
    flags=re.IGNORECASE,
)

CPU_COMPOSITE_FEATURES = {
    "cpu_model",
    "cpu_tier_score",
    "cpu_perf_rating",
    "cpu_benchmark_score",
    "cpu_geekbench_5_multi",
    "cpu_passmark",
}
GPU_COMPOSITE_FEATURES = {
    "gpu_model",
    "is_dedicated_gpu",
    "gpu_perf_rating",
}

DISPLAY_LABELS = {
    "brand": "Thương hiệu",
    "model_clean": "Dòng máy",
    "seller_name": "Nhà bán lẻ",
    "cpu_model": "Mẫu vi xử lý (CPU/SoC)",
    "gpu_model": "Mẫu card đồ họa (GPU)",
    "cpu_tier_score": "Phân cấp CPU",
    "cpu_soc_composite": "Vi xử lý & Hiệu năng (CPU/SoC)",
    "gpu_composite": "Đồ họa & Hiệu năng GPU",
    "ram_gb": "Dung lượng RAM",
    "storage_gb": "Dung lượng bộ nhớ",
    "ram_x_storage": "Tổ hợp RAM × Bộ nhớ",
    "screen_size_inch": "Kích thước màn hình",
    "display_type_norm": "Công nghệ màn hình",
    "network_type_norm": "Chuẩn kết nối mạng",
    "camera_mp": "Camera chính",
    "battery_wh": "Dung lượng pin (Wh)",
    "battery_mah": "Dung lượng pin (mAh)",
    "charger_watt": "Công suất sạc (W)",
    "is_ram_missing": "Khuyết thông tin RAM",
    "is_battery_missing": "Khuyết thông tin pin",
    "is_charger_missing": "Khuyết thông tin sạc",
    "is_out_of_stock": "Trạng thái vòng đời sản phẩm",
    "is_dedicated_gpu": "Trang bị card đồ họa rời",
    "is_rom_high": "Bộ nhớ từ 256 GB trở lên",
    "is_oled": "Tấm nền OLED / AMOLED",
    "cpu_perf_rating": "Điểm chuẩn hiệu năng CPU",
    "gpu_perf_rating": "Điểm chuẩn hiệu năng GPU",
    "cpu_benchmark_score": "Điểm chuẩn hiệu năng chip",
    "cpu_geekbench_5_multi": "Điểm đa nhân Geekbench",
    "cpu_passmark": "Điểm chuẩn PassMark CPU",
    "hw_seller_count": "Độ phủ niêm yết liên sàn",
    "has_review_data": "Độ phủ đánh giá thực tế",
    "review_count_usable": "Số lượng đánh giá hợp lệ",
    "avg_sentiment_score": "Điểm cảm xúc đánh giá TB",
    "sentiment_positive_ratio": "Tỷ lệ đánh giá tích cực",
    "sentiment_net_score": "Điểm cảm xúc ròng",
    "brand_sentiment_prior": "Chỉ số uy tín cảm xúc thương hiệu",
}

DISPLAY_TYPE_FRIENDLY = {
    "amoled|oled|ltpo|led": "LTPO AMOLED",
    "oled|ltpo|led": "LTPO OLED",
    "amoled|oled|led": "AMOLED / OLED",
    "oled|led": "OLED",
    "mini led|led": "Mini-LED",
    "ips|lcd|led": "IPS LCD",
    "ips|lcd": "IPS LCD",
    "ips|led": "IPS",
    "ips": "IPS",
    "lcd|tft|led": "TFT LCD",
    "lcd|tft": "TFT LCD",
    "tft|led": "TFT LCD",
    "lcd": "LCD",
}

AVAILABILITY_FRIENDLY = {
    "in_stock": "Đang mở bán",
    "out_of_stock": "Ngừng KD / Tạm hết",
    "unknown": "Đang niêm yết (chưa rõ tồn)",
}

LISTING_KEY = "listing_record_id"


def format_display_type(value: object) -> str:
    if value is None or pd.isna(value):
        return "Không rõ"
    raw = str(value).strip()
    if not raw or raw.casefold() in UNKNOWN_TOKENS:
        return "Không rõ"
    return DISPLAY_TYPE_FRIENDLY.get(raw.casefold(), raw.replace("|", " / "))


def format_availability(value: object) -> str:
    if value is None or pd.isna(value):
        return AVAILABILITY_FRIENDLY["unknown"]
    key = str(value).strip().casefold()
    return AVAILABILITY_FRIENDLY.get(key, AVAILABILITY_FRIENDLY["unknown"])


def _assign_cpu_tier(cpu: object) -> int:
    text = re.sub(r"[\s\-]+", "", str(cpu or "").lower())
    if any(k in text for k in ("i9", "r9", "ryzen9", "ultra9", "core9")):
        return 5
    if "apple" in text or text.startswith(("m1", "m2", "m3", "m4", "m5")):
        return 4
    if any(k in text for k in ("i7", "r7", "ryzen7", "ultra7", "core7")):
        return 3
    if any(k in text for k in ("i5", "r5", "ryzen5", "ultra5", "core5")):
        return 2
    if any(k in text for k in ("i3", "r3", "ryzen3", "ultra3", "core3")):
        return 1
    return 0


def _has_discrete_gpu(gpu: object, text_fallback: object = "") -> int:
    if gpu is not None and pd.notna(gpu):
        g = str(gpu).strip()
        if g and g.casefold() not in UNKNOWN_TOKENS:
            return int(bool(DISCRETE_GPU_RE.search(g)))
    return int(bool(DISCRETE_GPU_RE.search(str(text_fallback or ""))))


def _is_gaming_product(*texts: object) -> int:
    joined = " ".join(str(t) for t in texts if t is not None and pd.notna(t))
    return int(bool(GAMING_LINE_RE.search(joined)))


def load_demo_data():
    return prepare_tv5_splits()


def load_demo_model(category, model_key):
    return load_model(category, model_key)


def build_catalog(splits=None):
    """Use the 8,132 eligible listings enriched with audit flags and review context."""
    if splits is None:
        splits = load_demo_data()
    parts = []
    for category, split in splits.items():
        partitions = (
            (split.X_train, split.y_train, split.train_metadata),
            (split.X_test, split.y_test, split.test_metadata),
        )
        for raw, price, metadata in partitions:
            provenance = metadata[[LISTING_KEY, "product_name", "availability_status", "source_parent_id"]]
            parts.append(raw.join(provenance).assign(price_vnd=price, category_clean=category))
    catalog = pd.concat(parts, ignore_index=True)

    flags = load_tv7_flags([
        "anomaly_severity",
        "anomaly_reasons",
        "anomaly_type",
        "recommended_action",
        "combined_flag",
        "methods_agree",
    ])
    catalog = catalog.merge(flags, on=LISTING_KEY, how="left", validate="one_to_one")
    if catalog["anomaly_severity"].isna().any():
        raise ValueError("Bảng cờ kiểm toán thiếu một số dòng trong dữ liệu demo.")
    catalog["anomaly_reasons"] = catalog["anomaly_reasons"].fillna("")
    catalog["anomaly_type"] = catalog["anomaly_type"].replace("", "none").fillna("none")
    catalog["recommended_action"] = catalog["recommended_action"].replace("", "none").fillna("none")

    if TV6_REVIEW_FEATURES_PATH.is_file():
        tv6 = pd.read_csv(TV6_REVIEW_FEATURES_PATH, dtype={"source_parent_id": str})
        desired_tv6 = [
            "has_review_data",
            "review_count_usable",
            "review_count_last_90d",
            "avg_rating",
            "avg_sentiment_score",
            "sentiment_positive_ratio",
            "sentiment_negative_ratio",
            "sentiment_neutral_ratio",
            "sentiment_net_score",
            "aspect_sentiment_score_battery_power",
            "aspect_sentiment_score_performance_thermal",
            "aspect_sentiment_score_display_design",
            "aspect_sentiment_score_camera_audio",
            "aspect_sentiment_score_service_logistics",
        ]
        extra_cols = [col for col in desired_tv6 if col in tv6.columns and col not in catalog.columns]
        if extra_cols:
            tv6_sub = tv6[["source_parent_id", *extra_cols]].drop_duplicates(subset=["source_parent_id"])
            catalog = catalog.merge(tv6_sub, on="source_parent_id", how="left", validate="many_to_one")

    for col in ("has_review_data", "review_count_usable"):
        if col in catalog.columns:
            catalog[col] = pd.to_numeric(catalog[col], errors="coerce").fillna(0).astype(int)

    return catalog


def _clean_labels(series: pd.Series, *, clean_network: bool = False) -> list[str]:
    values = []
    for raw in series.dropna().unique():
        if not isinstance(raw, str):
            continue
        text = raw.strip()
        if not text or text.casefold() in UNKNOWN_TOKENS:
            continue
        if clean_network and DIRTY_NETWORK_RE.search(text):
            continue
        values.append(text)
    return sorted(set(values), key=str.casefold)


def _clean_numbers(series: pd.Series, *, as_int: bool = False) -> list[int | float]:
    nums = pd.to_numeric(series, errors="coerce")
    nums = nums[np.isfinite(nums) & (nums > 0)]
    if nums.empty:
        return []
    if as_int:
        return sorted({int(round(val)) for val in nums})
    return sorted({round(float(val), 1) for val in nums})


def _is_cpu_compatible(category: str, brand: str | None, cpu: str) -> bool:
    b = (brand or "").strip().casefold()
    c = cpu.strip().casefold()
    if b == "apple":
        if category == "smartphone":
            return "apple" in c or bool(re.match(r"^a\d+", c))
        return not bool(NON_APPLE_LAPTOP_CPU_RE.search(c))
    if b:
        if c.startswith("apple ") or bool(re.match(r"^m[1-9]\b|^a1[0-9]\b", c)):
            return False
    return True


def _is_gpu_compatible(category: str, brand: str | None, cpu_model: str | None, gpu: str, device_cpus: list[str] | None = None) -> bool:
    if category != "laptop":
        return True
    b = (brand or "").strip().casefold()
    g = gpu.strip().casefold()
    cpu_text = (cpu_model or "").strip().casefold()
    if b == "apple":
        if NON_APPLE_GPU_RE.search(g):
            return False
        apple_silicon = bool(APPLE_SILICON_CPU_RE.search(cpu_text)) or (
            bool(device_cpus) and all(APPLE_SILICON_CPU_RE.search(x) for x in device_cpus)
        )
        if apple_silicon:
            return "apple" in g
        return True
    if b and g.startswith("apple"):
        return False
    return True


def build_compatibility_options(
    frame: pd.DataFrame,
    category: str,
    brand: str | None = None,
    device: str | None = None,
    cpu_model: str | None = None,
) -> dict[str, object]:
    """Derive physically compatible hardware choices and tier-aware upgrade ceilings."""
    if category not in {"laptop", "smartphone"}:
        raise ValueError(f"Loai thiet bi khong ho tro: {category}")

    cat_df = frame.loc[frame["category_clean"].eq(category)] if "category_clean" in frame.columns else frame
    brands = _clean_labels(cat_df["brand"]) if "brand" in cat_df.columns else []
    sellers = _clean_labels(cat_df["seller_name"]) if "seller_name" in cat_df.columns else []

    if brand and "brand" in cat_df.columns:
        brand_df = cat_df.loc[cat_df["brand"].fillna("").astype(str).str.strip().str.casefold().eq(brand.strip().casefold())]
    else:
        brand_df = cat_df

    devices = _clean_labels(brand_df["model_clean"]) if "model_clean" in brand_df.columns else []
    if device and "model_clean" in brand_df.columns:
        dev_mask = brand_df["model_clean"].fillna("").astype(str).str.strip().str.casefold().eq(device.strip().casefold())
        device_df = brand_df.loc[dev_mask] if dev_mask.any() else brand_df
    else:
        device_df = brand_df

    fallback_used: dict[str, bool] = {}

    raw_dev_cpus = _clean_labels(device_df["cpu_model"]) if "cpu_model" in device_df.columns else []
    cpus = [c for c in raw_dev_cpus if _is_cpu_compatible(category, brand, c)]
    if not cpus and "cpu_model" in brand_df.columns:
        cpus = [c for c in _clean_labels(brand_df["cpu_model"]) if _is_cpu_compatible(category, brand, c)]
        fallback_used["cpu_model"] = True
    else:
        fallback_used["cpu_model"] = False

    gpus: list[str] = []
    if category == "laptop" and "gpu_model" in cat_df.columns:
        gpu_source = device_df
        if cpu_model and "cpu_model" in device_df.columns:
            cpu_mask = device_df["cpu_model"].fillna("").astype(str).str.strip().str.casefold().eq(cpu_model.strip().casefold())
            if cpu_mask.any():
                gpu_source = device_df.loc[cpu_mask]
        gpus = [
            g for g in _clean_labels(gpu_source["gpu_model"])
            if _is_gpu_compatible(category, brand, cpu_model, g, cpus)
        ]
        if not gpus:
            gpus = [
                g for g in _clean_labels(brand_df["gpu_model"])
                if _is_gpu_compatible(category, brand, cpu_model, g, cpus)
            ]
            fallback_used["gpu_model"] = True
        else:
            fallback_used["gpu_model"] = False

    def _numeric_choices(col: str, *, as_int: bool, default_bounds: tuple[float, float]):
        vals = _clean_numbers(device_df[col], as_int=as_int) if col in device_df.columns else []
        used_fb = False
        if not vals and col in brand_df.columns:
            vals = _clean_numbers(brand_df[col], as_int=as_int)
            used_fb = True
        if not vals and col in cat_df.columns:
            vals = _clean_numbers(cat_df[col], as_int=as_int)
            used_fb = True
        fallback_used[col] = used_fb
        bounds = (float(min(vals)), float(max(vals))) if vals else default_bounds
        return vals, bounds

    rams, ram_bounds = _numeric_choices("ram_gb", as_int=True, default_bounds=(4.0, 64.0) if category == "laptop" else (2.0, 24.0))
    storages, storage_bounds = _numeric_choices("storage_gb", as_int=True, default_bounds=(128.0, 4096.0) if category == "laptop" else (32.0, 1024.0))
    screens, screen_bounds = _numeric_choices("screen_size_inch", as_int=False, default_bounds=(11.0, 18.5) if category == "laptop" else (4.0, 8.5))

    # Tier-realistic upgrade ceilings (prevent pairing Celeron/Ryzen 3 with 128GB RAM / 8TB SSD)
    effective_cpu = cpu_model or (cpus[0] if cpus else None)
    if category == "laptop":
        tier = _assign_cpu_tier(effective_cpu)
        is_gaming_dev = _is_gaming_product(device, effective_cpu, " ".join(gpus))
        if tier <= 1 and not is_gaming_dev:
            tier_ram_max, tier_storage_max = 16, 1024
        elif tier == 2 and not is_gaming_dev:
            tier_ram_max, tier_storage_max = 32, 2048
        else:
            tier_ram_max, tier_storage_max = 128, 8192
        tier_ram_max = max(tier_ram_max, int(max(rams)) if rams else 16)
        tier_storage_max = max(tier_storage_max, int(max(storages)) if storages else 512)
    else:
        tier_ram_max = 24
        tier_storage_max = max(1024, int(max(storages)) if storages else 512)

    # Detect empirical lifecycle status of the device/CPU in training set
    eol_ratio = 0.0
    if "is_out_of_stock" in device_df.columns and len(device_df) > 0:
        eol_ratio = float(pd.to_numeric(device_df["is_out_of_stock"], errors="coerce").fillna(0).mean())

    displays: list[str] = []
    networks: list[str] = []
    if category == "smartphone":
        if "display_type_norm" in device_df.columns:
            displays = _clean_labels(device_df["display_type_norm"]) or _clean_labels(brand_df["display_type_norm"])
        if "network_type_norm" in device_df.columns:
            networks = _clean_labels(device_df["network_type_norm"], clean_network=True) or _clean_labels(
                brand_df["network_type_norm"], clean_network=True
            )

    return {
        "brands": brands,
        "devices": devices,
        "sellers": sellers,
        "cpu_models": cpus,
        "gpu_models": gpus,
        "ram_gb_options": rams,
        "storage_gb_options": storages,
        "screen_size_options": screens,
        "ram_bounds": ram_bounds,
        "storage_bounds": storage_bounds,
        "screen_bounds": screen_bounds,
        "tier_ram_max": tier_ram_max,
        "tier_storage_max": tier_storage_max,
        "eol_ratio": eol_ratio,
        "display_types": displays,
        "network_types": networks,
        "fallback_used": fallback_used,
    }


def audit_listing_fair_value(listing_row, split, model, mdape_pct: float = 10.0) -> dict[str, object]:
    """Compare a real market SKU's listed price against its Hedonic Fair Value."""
    row_dict = listing_row.to_dict() if hasattr(listing_row, "to_dict") else dict(listing_row)
    frame = pd.DataFrame([{col: row_dict.get(col) for col in split.X_train.columns}], columns=split.X_train.columns)
    fair_value = float(model.predict(frame)[0])
    recorded_price = float(row_dict["price_vnd"])
    band = max(0.0, float(mdape_pct)) / 100.0
    low_fair = max(0.0, fair_value * (1.0 - band))
    high_fair = fair_value * (1.0 + band)
    gap_vnd = recorded_price - fair_value
    gap_pct = 100.0 * gap_vnd / fair_value if fair_value > 0 else 0.0

    # Also compute active-market counterfactual when auditing an out_of_stock archived listing
    raw_oos = pd.to_numeric(row_dict.get("is_out_of_stock", 0), errors="coerce")
    is_oos = 0 if pd.isna(raw_oos) else int(raw_oos)
    active_ref_vnd = fair_value
    if is_oos == 1 and "is_out_of_stock" in frame.columns:
        active_frame = frame.copy()
        active_frame["is_out_of_stock"] = 0
        active_ref_vnd = float(model.predict(active_frame)[0])

    if gap_pct < -float(mdape_pct):
        verdict = "undervalued"
        verdict_label = "Giá hời / Thấp hơn mặt bằng cấu hình"
    elif gap_pct > float(mdape_pct):
        verdict = "overvalued"
        if is_oos == 1:
            verdict_label = "Cao hơn mặt bằng cùng vòng đời — có dấu hiệu lưu giá cũ khi ngừng KD"
        else:
            verdict_label = "Cao hơn mặt bằng cấu hình — kiểm tra định vị thương hiệu / chính sách sàn"
    else:
        verdict = "fair"
        verdict_label = "Hợp lý trong dải tham chiếu thị trường"

    return {
        "frame": frame,
        "recorded_price_vnd": recorded_price,
        "fair_value_vnd": fair_value,
        "active_fair_value_vnd": active_ref_vnd,
        "is_out_of_stock": is_oos,
        "low_fair_vnd": low_fair,
        "high_fair_vnd": high_fair,
        "gap_vnd": gap_vnd,
        "gap_pct": gap_pct,
        "band_pct": float(mdape_pct),
        "verdict": verdict,
        "verdict_label": verdict_label,
    }


def prediction_frame(product, category, split):
    """Map aliases to the trained labels and let the pipeline handle absent specifications."""
    trimmed = {
        key: (value.strip() or None) if isinstance(value, str) else value
        for key, value in product.items()
    }
    normalized = canonicalize_input(trimmed, category, split.X_train)
    normalized["category_clean"] = category
    return pd.DataFrame([normalized], columns=split.X_train.columns)


def build_simulation_frame(
    product: dict,
    category: str,
    split,
    *,
    lifecycle_mode: str = "auto",
) -> tuple[pd.DataFrame, dict[str, object]]:
    """Construct a hardware-consistent simulation frame enriched with real benchmarks & lifecycle."""
    frame = prediction_frame(product, category, split).copy()
    train = split.X_train
    meta: dict[str, object] = {"enriched_benchmarks": [], "lifecycle_inferred": "active"}

    brand_val = _name(frame["brand"].iloc[0]) if "brand" in frame.columns else ""
    model_val = _name(frame["model_clean"].iloc[0]) if "model_clean" in frame.columns else ""
    cpu_val = _name(frame["cpu_model"].iloc[0]) if "cpu_model" in frame.columns else ""
    gpu_val = _name(frame["gpu_model"].iloc[0]) if "gpu_model" in frame.columns else ""

    brand_mask = train["brand"].map(_name).eq(brand_val) if brand_val and "brand" in train.columns else pd.Series(False, index=train.index)
    dev_mask = brand_mask & train["model_clean"].map(_name).eq(model_val) if model_val and "model_clean" in train.columns else pd.Series(False, index=train.index)
    cpu_mask = train["cpu_model"].map(_name).eq(cpu_val) if cpu_val and "cpu_model" in train.columns else pd.Series(False, index=train.index)
    gpu_mask = train["gpu_model"].map(_name).eq(gpu_val) if gpu_val and "gpu_model" in train.columns else pd.Series(False, index=train.index)

    # 1. Populate real CPU/GPU benchmark features from matching CPU/GPU/device in X_train (never brand median!)
    cpu_bench_cols = ["cpu_perf_rating"] if category == "laptop" else ["cpu_benchmark_score", "cpu_geekbench_5_multi", "cpu_passmark"]
    for col in cpu_bench_cols:
        if col in frame.columns and pd.isna(frame[col].iloc[0]):
            src = train.loc[cpu_mask, col].dropna() if cpu_mask.any() else pd.Series(dtype=float)
            if src.empty and dev_mask.any():
                src = train.loc[dev_mask, col].dropna()
            if not src.empty:
                frame[col] = float(pd.to_numeric(src, errors="coerce").median())
                meta["enriched_benchmarks"].append(col)

    if category == "laptop" and "gpu_perf_rating" in frame.columns and pd.isna(frame["gpu_perf_rating"].iloc[0]):
        src = train.loc[gpu_mask, "gpu_perf_rating"].dropna() if gpu_mask.any() else pd.Series(dtype=float)
        if src.empty and dev_mask.any():
            src = train.loc[dev_mask, "gpu_perf_rating"].dropna()
        if not src.empty:
            frame["gpu_perf_rating"] = float(pd.to_numeric(src, errors="coerce").median())
            meta["enriched_benchmarks"].append("gpu_perf_rating")

    if category == "laptop" and "charger_watt" in frame.columns and pd.isna(frame["charger_watt"].iloc[0]) and dev_mask.any():
        cw = pd.to_numeric(train.loc[dev_mask, "charger_watt"], errors="coerce").dropna()
        if not cw.empty:
            frame["charger_watt"] = float(cw.median())

    if "hw_seller_count" in frame.columns and pd.isna(frame["hw_seller_count"].iloc[0]):
        ram_num = pd.to_numeric(frame["ram_gb"].iloc[0], errors="coerce")
        rom_num = pd.to_numeric(frame["storage_gb"].iloc[0], errors="coerce")
        exact_hw = dev_mask & pd.to_numeric(train["ram_gb"], errors="coerce").eq(ram_num) & pd.to_numeric(train["storage_gb"], errors="coerce").eq(rom_num)
        if exact_hw.any():
            frame["hw_seller_count"] = float(pd.to_numeric(train.loc[exact_hw, "hw_seller_count"], errors="coerce").median())
        else:
            frame["hw_seller_count"] = 1.0

    # 2. Resolve lifecycle status (avoid giving a +3M "2026 new release" bonus to 100%-EOL 2020 hardware)
    if "is_out_of_stock" in frame.columns:
        if lifecycle_mode == "active":
            frame["is_out_of_stock"] = 0
            meta["lifecycle_inferred"] = "active"
        elif lifecycle_mode == "eol":
            frame["is_out_of_stock"] = 1
            meta["lifecycle_inferred"] = "eol"
        else:
            ref_pool = train.loc[dev_mask] if dev_mask.any() else (train.loc[cpu_mask] if cpu_mask.any() else pd.DataFrame())
            if not ref_pool.empty:
                oos_rate = float(pd.to_numeric(ref_pool["is_out_of_stock"], errors="coerce").fillna(0).mean())
                meta["observed_eol_rate"] = oos_rate
                if oos_rate >= 0.95:
                    frame["is_out_of_stock"] = 1
                    meta["lifecycle_inferred"] = "eol_auto"
                else:
                    frame["is_out_of_stock"] = 0
                    meta["lifecycle_inferred"] = "active_auto"
            else:
                frame["is_out_of_stock"] = 0
                meta["lifecycle_inferred"] = "active_auto"

    return frame, meta


def check_hardware_ood(
    product: dict,
    category: str,
    train: pd.DataFrame,
    y_train: pd.Series | None = None,
) -> list[str]:
    """Check both marginal and conditional hardware co-occurrence OOD risks."""
    warnings: list[str] = []
    ram = pd.to_numeric(product.get("ram_gb"), errors="coerce")
    rom = pd.to_numeric(product.get("storage_gb"), errors="coerce")
    train_ram = pd.to_numeric(train["ram_gb"], errors="coerce")
    train_rom = pd.to_numeric(train["storage_gb"], errors="coerce")

    marginal_missing = []
    if pd.notna(ram) and not train_ram.eq(float(ram)).any():
        marginal_missing.append(f"RAM {int(ram)} GB")
    if pd.notna(rom) and not train_rom.eq(float(rom)).any():
        marginal_missing.append(f"bộ nhớ {int(rom)} GB")
    if marginal_missing:
        warnings.append(
            f"Tập huấn luyện chưa từng xuất hiện mức {' và '.join(marginal_missing)}. "
            "Dự đoán đang ngoại suy ngoài miền dữ liệu thực tế."
        )

    if category == "laptop" and pd.notna(ram) and pd.notna(rom):
        cpu = product.get("cpu_model")
        gpu = product.get("gpu_model")
        tier = _assign_cpu_tier(cpu)
        disc_gpu = _has_discrete_gpu(gpu, product.get("model_clean"))
        train_tiers = train["cpu_model"].map(_assign_cpu_tier)
        train_disc = [
            _has_discrete_gpu(g, m)
            for g, m in zip(train.get("gpu_model", pd.Series(index=train.index)), train.get("model_clean", pd.Series(index=train.index)))
        ]
        peer_mask = train_tiers.eq(tier) & pd.Series(train_disc, index=train.index).eq(disc_gpu)
        peers = train.loc[peer_mask]
        if not peers.empty:
            p_ram = pd.to_numeric(peers["ram_gb"], errors="coerce")
            p_rom = pd.to_numeric(peers["storage_gb"], errors="coerce")
            exact_combo = (p_ram.eq(float(ram)) & p_rom.eq(float(rom))).sum()
            max_peer_ram = float(p_ram.max()) if p_ram.notna().any() else np.inf
            max_peer_prod = float((p_ram * p_rom).quantile(0.98)) if (p_ram.notna() & p_rom.notna()).any() else np.inf
            if exact_combo == 0 and (float(ram) > max_peer_ram or float(ram * rom) > max_peer_prod):
                price_note = ""
                if y_train is not None:
                    peer_prices = y_train.loc[peers.index]
                    price_note = (
                        f" Mặt bằng giá thực tế của phân khúc vi xử lý này trên thị trường chỉ nằm trong khoảng "
                        f"**{peer_prices.quantile(0.05)/1e6:.1f} – {peer_prices.quantile(0.95)/1e6:.1f} triệu đ**."
                    )
                warnings.append(
                    f"**Cảnh báo tổ hợp cấu hình hiếm / lệch phân khúc (Conditional OOD):** "
                    f"Không có mẫu laptop cùng phân cấp CPU (`{cpu or 'Phổ thông'}`) và loại GPU tương ứng trong tập huấn luyện "
                    f"đi kèm tổ hợp **{int(ram)} GB RAM / {int(rom)} GB SSD** (mức RAM tối đa quan sát ở nhóm này là {int(max_peer_ram)} GB). "
                    f"Biến tương tác `RAM × Bộ nhớ` có thể kéo giá dự đoán sang phân khúc máy cao cấp hơn.{price_note}"
                )
    return warnings


def _name(value):
    return "" if pd.isna(value) else str(value).strip().casefold()


def similar_listings(catalog, category, product, limit=5):
    """Rank comparable SKUs strictly by hardware segment, GPU/CPU class, and RAM/ROM (100% price-independent)."""
    if limit < 0:
        raise ValueError("limit must be nonnegative")
    candidates = catalog.loc[catalog["category_clean"].eq(category)].copy()
    exclude_id = product.get(LISTING_KEY)
    if exclude_id is not None and str(exclude_id) in set(candidates[LISTING_KEY].astype(str)):
        other_rows = candidates.loc[candidates[LISTING_KEY].astype(str).ne(str(exclude_id))]
        if len(other_rows) >= max(1, limit):
            candidates = other_rows

    brand = _name(product.get("brand"))
    model = _name(product.get("model_clean"))
    seller = _name(product.get("seller_name"))
    same_brand = candidates["brand"].map(_name).eq(brand) & bool(brand)
    same_model = candidates["model_clean"].map(_name).eq(model) & bool(model)
    if brand:
        same_model &= same_brand
    other_seller = candidates["seller_name"].map(_name).ne(seller) if seller else pd.Series(True, index=candidates.index)

    # Segment & GPU/CPU tier matching (prevents matching Office Aspire/Vivobook with Gaming Nitro/ROG/TUF)
    if category == "laptop":
        prod_disc_gpu = _has_discrete_gpu(product.get("gpu_model"), f"{product.get('model_clean', '')} {product.get('product_name', '')}")
        prod_gaming = _is_gaming_product(product.get("model_clean"), product.get("product_name"), product.get("gpu_model"))
        prod_tier = _assign_cpu_tier(product.get("cpu_model"))

        cand_disc_gpu = pd.Series(
            [
                _has_discrete_gpu(g, f"{m} {n}")
                for g, m, n in zip(
                    candidates.get("gpu_model", pd.Series(index=candidates.index)),
                    candidates.get("model_clean", pd.Series(index=candidates.index)),
                    candidates.get("product_name", pd.Series(index=candidates.index)),
                )
            ],
            index=candidates.index,
        )
        cand_gaming = pd.Series(
            [
                _is_gaming_product(m, n, g)
                for m, n, g in zip(
                    candidates.get("model_clean", pd.Series(index=candidates.index)),
                    candidates.get("product_name", pd.Series(index=candidates.index)),
                    candidates.get("gpu_model", pd.Series(index=candidates.index)),
                )
            ],
            index=candidates.index,
        )
        cand_tier = candidates["cpu_model"].map(_assign_cpu_tier)

        gpu_mismatch = (cand_disc_gpu != prod_disc_gpu).astype(int)
        seg_mismatch = (cand_gaming != prod_gaming).astype(int)
        tier_diff = (cand_tier - prod_tier).abs()
        bench_col = "cpu_perf_rating"
    else:
        gpu_mismatch = pd.Series(0, index=candidates.index)
        seg_mismatch = pd.Series(0, index=candidates.index)
        tier_diff = pd.Series(0, index=candidates.index)
        bench_col = "cpu_benchmark_score"

    bench_dist = pd.Series(0.0, index=candidates.index)
    if bench_col in candidates.columns:
        target_bm = pd.to_numeric(product.get(bench_col), errors="coerce")
        if pd.isna(target_bm) and same_model.any():
            target_bm = pd.to_numeric(candidates.loc[same_model, bench_col], errors="coerce").median()
        if pd.notna(target_bm) and np.isfinite(target_bm) and target_bm > 0:
            obs_bm = pd.to_numeric(candidates[bench_col], errors="coerce")
            obs_bm = obs_bm.where(obs_bm.gt(0) & np.isfinite(obs_bm))
            bench_dist = (np.log2(obs_bm) - np.log2(target_bm)).abs().fillna(1.5)

    missing = pd.Series(0, index=candidates.index)
    distance = pd.Series(0.0, index=candidates.index)
    for field in ("ram_gb", "storage_gb"):
        desired = pd.to_numeric(product.get(field), errors="coerce")
        if pd.isna(desired) or not np.isfinite(desired) or desired <= 0:
            continue
        observed = pd.to_numeric(candidates[field], errors="coerce")
        observed = observed.where(observed.gt(0) & np.isfinite(observed))
        missing += observed.isna().astype(int)
        distance += (np.log2(observed) - np.log2(desired)).abs().fillna(0)

    total_hw_dist = distance + 0.65 * bench_dist
    ranked = candidates.assign(
        _model=same_model,
        _gpu_mis=gpu_mismatch,
        _seg_mis=seg_mismatch,
        _tier_diff=tier_diff,
        _brand=same_brand,
        _other_seller=other_seller,
        _missing=missing,
        _distance=total_hw_dist,
    )
    ranked = ranked.sort_values(
        ["_model", "_gpu_mis", "_seg_mis", "_brand", "_tier_diff", "_missing", "_distance", "_other_seller", LISTING_KEY],
        ascending=[False, True, True, False, True, True, True, False, True],
    )
    configuration = ["seller_name", "brand", "model_clean", "cpu_model", "gpu_model", "ram_gb", "storage_gb"]
    drop_cols = ["_model", "_gpu_mis", "_seg_mis", "_tier_diff", "_brand", "_other_seller", "_missing", "_distance"]
    return ranked.drop_duplicates(configuration).head(limit).drop(columns=drop_cols)


def _ridge_feature_groups(preprocessor):
    """Map each transformed column back to its source feature after one-hot encoding."""
    numeric, categorical = preprocessor.transformers_[:2]
    encoder, cat_fields = categorical[1:]
    groups = list(numeric[2])
    for index, (field, values) in enumerate(zip(cat_fields, encoder.categories_)):
        dropped = encoder.drop_idx_ is not None and encoder.drop_idx_[index] is not None
        groups.extend([field] * (len(values) - int(dropped)))
    return groups


def _permutation_shap(estimator, instance, reference_rows, count=128):
    """Approximate interventional SHAP with deterministic, complete feature orders."""
    rng = np.random.default_rng(42)
    instance = np.asarray(instance).ravel()
    reference_rows = np.asarray(reference_rows)
    width = instance.size
    references = reference_rows[rng.integers(len(reference_rows), size=count)]
    orders = np.stack([rng.permutation(width) for _ in range(count)])
    paths = np.empty((count, width + 1, width))
    for i, order in enumerate(orders):
        state = references[i].copy()
        paths[i, 0] = state
        for j, feature in enumerate(order, 1):
            state[feature] = instance[feature]
            paths[i, j] = state
    raw = estimator.predict(paths.reshape(-1, width)).reshape(count, width + 1)
    phi = np.zeros(width)
    np.add.at(phi, orders.ravel(), np.diff(raw, axis=1).ravel() / count)
    return phi, float(raw[:, 0].mean())


def _contextual_feature_label(feature: str, frame: pd.DataFrame) -> str:
    """Provide polarity-accurate Vietnamese labels for binary lifecycle/hardware flags."""
    row = frame.iloc[0]
    if feature == "is_out_of_stock":
        v = pd.to_numeric(row.get("is_out_of_stock", 0), errors="coerce")
        oos = 0 if pd.isna(v) else int(v)
        return "Vòng đời: Ngừng KD / Cuối vòng đời" if oos == 1 else "Vòng đời: Đang mở bán (thế hệ mới)"
    if feature == "has_review_data":
        v = pd.to_numeric(row.get("has_review_data", 0), errors="coerce")
        has_rev = 0 if pd.isna(v) else int(v)
        return "Độ phủ: Đã có đánh giá thực tế" if has_rev == 1 else "Độ phủ: Chưa có đánh giá (máy mới)"
    return DISPLAY_LABELS.get(feature, feature)


def local_explanation(model, model_key, frame, background, *, group_correlated: bool = True):
    """Return a VND baseline and grouped, signed contributions for one prediction."""
    if len(frame) != 1:
        raise ValueError("Giải thích cục bộ cần đúng một dòng đầu vào.")
    approximated = False
    if model_key == "lgbm":
        features, phis, bases, predictions = explain_lightgbm(model, frame)
        names, phi, base_log = features.columns, phis[0], float(bases[0])
        prediction = float(predictions[0])
    elif model_key in {"ridge", "rf"}:
        steps = model.regressor_.named_steps
        engineer, preprocessor, estimator = (steps[key] for key in ("features_engineer", "preprocessor", "model"))
        transformed = preprocessor.transform(engineer.transform(frame))
        if model_key == "ridge":
            if background is None or background.empty:
                raise ValueError("Ridge cần tập train để tính mức tham chiếu.")
            center = np.asarray(preprocessor.transform(engineer.transform(background)).mean(axis=0)).ravel()
            row = transformed.toarray() if hasattr(transformed, "toarray") else transformed
            phi = estimator.coef_.ravel() * (np.asarray(row).ravel() - center)
            base_log = float(estimator.intercept_ + estimator.coef_.ravel() @ center)
            names = _ridge_feature_groups(preprocessor)
        else:
            try:
                from shap import TreeExplainer
            except ImportError:
                if background is None or background.empty:
                    raise ValueError("Random Forest cần tập train để tính mức tham chiếu.") from None
                references = preprocessor.transform(engineer.transform(background))
                phi, base_log = _permutation_shap(estimator, transformed, references)
                approximated = True
            else:
                explainer = TreeExplainer(estimator, feature_perturbation="tree_path_dependent")
                phi = np.asarray(explainer.shap_values(transformed)).ravel()
                base_log = float(np.asarray(explainer.expected_value).item())
            names = [name.split("__", 1)[-1] for name in preprocessor.get_feature_names_out()]
        prediction = float(model.predict(frame)[0])
    else:
        raise ValueError(f"Mô hình không được hỗ trợ: {model_key}")

    if group_correlated:
        mapped_names = [
            "cpu_soc_composite" if n in CPU_COMPOSITE_FEATURES
            else ("gpu_composite" if n in GPU_COMPOSITE_FEATURES else n)
            for n in names
        ]
    else:
        mapped_names = list(names)

    grouped = pd.Series(phi, index=mapped_names).groupby(level=0, sort=False).sum()
    baseline, delta = vnd_contributions(base_log, grouped.to_numpy())
    if not np.isclose(baseline + delta.sum(), prediction, rtol=1e-7, atol=1e-4):
        raise ValueError("Tổng đóng góp không khớp giá dự đoán.")
    contributions = grouped.rename_axis("feature").rename("shap_log").reset_index()
    contributions["label"] = contributions["feature"].map(lambda f: _contextual_feature_label(f, frame))
    contributions["delta_vnd"] = delta
    contributions = contributions.sort_values("delta_vnd", key=abs, ascending=False, kind="stable").reset_index(drop=True)
    contributions.attrs["approximated"] = approximated
    return baseline, contributions
