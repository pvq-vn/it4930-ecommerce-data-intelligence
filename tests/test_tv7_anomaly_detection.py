"""Offline unit and contract tests for TV7 multi-layer anomaly detection."""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from src.anomaly_detection.detect_price_anomalies import ANOMALY_ACTIONS, detect

ROOT = Path(__file__).resolve().parents[1]


def test_detect_classifies_semantic_anomaly_types_without_dropping_rows() -> None:
    rows = []
    # 22 normal laptops from ASUS to form a valid brand comparison group (>=20)
    for i in range(22):
        rows.append(
            {
                "listing_record_id": f"lap_ok_{i}",
                "category": "laptop",
                "brand_norm": "ASUS",
                "source": "cellphones",
                "product_name": f"Laptop ASUS Vivobook 15 #{i}",
                "price_vnd": 16_000_000.0 + (i % 5) * 400_000.0,
                "installed_ram_gb": 16.0,
                "max_ram_gb": 32.0,
                "storage_gb": 512.0,
                "screen_size_inch": 15.6,
                "battery_wh": 50.0,
                "charger_watt": 65.0,
                "cpu_norm": "Intel Core i5-13420H",
                "gpu_norm": "Intel Iris Xe Graphics",
                "display_type_norm": "IPS",
                "operating_system_norm": "Windows 11",
                "network_type_norm": None,
            }
        )
    # 1. Category noise: Apple iMac mistakenly inside laptop category
    rows.append(
        {
            "listing_record_id": "lap_imac",
            "category": "laptop",
            "brand_norm": "Apple",
            "source": "cellphones",
            "product_name": "Apple iMac 24 inch M3 16GB 512GB",
            "price_vnd": 35_000_000.0,
            "installed_ram_gb": 16.0,
            "storage_gb": 512.0,
            "screen_size_inch": 15.6,
            "gpu_norm": "Apple 10-core GPU",
        }
    )
    # 2. Hardware spec error: 300-inch screen misparsed from 300 nits
    rows.append(
        {
            "listing_record_id": "lap_bad_screen",
            "category": "laptop",
            "brand_norm": "ASUS",
            "source": "fptshop",
            "product_name": "Laptop ASUS Zenbook 14 OLED",
            "price_vnd": 22_000_000.0,
            "installed_ram_gb": 16.0,
            "storage_gb": 512.0,
            "screen_size_inch": 300.0,
            "gpu_norm": "Intel Arc Graphics",
        }
    )
    # 3. Rare valid flagship: high-IQR price with RTX 4090 & 64GB RAM -> must preserve!
    rows.append(
        {
            "listing_record_id": "lap_flagship",
            "category": "laptop",
            "brand_norm": "ASUS",
            "source": "cellphones",
            "product_name": "Laptop ASUS ROG Strix SCAR 18 RTX 4090",
            "price_vnd": 119_990_000.0,
            "installed_ram_gb": 64.0,
            "max_ram_gb": 64.0,
            "storage_gb": 2048.0,
            "screen_size_inch": 18.0,
            "battery_wh": 90.0,
            "charger_watt": 330.0,
            "cpu_norm": "Intel Core i9-14900HX",
            "gpu_norm": "NVIDIA GeForce RTX 4090 16GB",
        }
    )

    result, summary = detect(pd.DataFrame(rows))
    assert len(result) == len(rows)  # flag-don't-drop invariant
    assert not summary.empty

    by_id = result.set_index("listing_record_id")
    assert by_id.at["lap_imac", "anomaly_type"] == "low_price_or_category_noise"
    assert by_id.at["lap_imac", "recommended_action"] == "filter_before_modeling"

    assert by_id.at["lap_bad_screen", "anomaly_type"] == "hardware_spec_error"
    assert by_id.at["lap_bad_screen", "recommended_action"] == "verify_or_correct_specs"

    assert by_id.at["lap_flagship", "anomaly_type"] == "rare_valid_flagship"
    assert by_id.at["lap_flagship", "recommended_action"] == "keep_with_log_transform"


def test_saved_anomaly_flags_artifact_matches_contract() -> None:
    flags_path = ROOT / "src" / "anomaly_detection" / "outputs" / "anomaly_flags.csv"
    flags = pd.read_csv(flags_path, keep_default_na=False)
    assert len(flags) == 10_316
    assert int(flags["combined_flag"].sum()) == 715
    assert set(flags["anomaly_type"]) <= set(ANOMALY_ACTIONS)
    assert int((flags["anomaly_type"] == "rare_valid_flagship").sum()) == 65
    assert (
        flags["recommended_action"].tolist()
        == flags["anomaly_type"].map(ANOMALY_ACTIONS).tolist()
    )
