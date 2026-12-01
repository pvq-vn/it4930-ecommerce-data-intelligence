"""Offline unit and contract tests for TV2 preprocessing & Star Schema outputs."""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd

from src.preprocessing.build_silver_v2 import (
    attr_extract,
    normalize_brand,
    parse_price_vnd,
    parse_total_sold,
)

ROOT = Path(__file__).resolve().parents[1]


def test_parse_price_vnd_respects_source_contract() -> None:
    assert parse_price_vnd(15_990_000, "cellphones") == (15_990_000.0, "OK")
    assert parse_price_vnd(18_490_000, "tgdd") == (18_490_000.0, "OK")
    assert parse_price_vnd("21.990.000đ", "hoanghamobile") == (21_990_000.0, "OK")
    assert parse_price_vnd("12,490,000 ₫", "viettelstore") == (12_490_000.0, "OK")
    assert parse_price_vnd(None, "fptshop") == (None, "FAILED")
    assert parse_price_vnd("not-a-price", "hoanghamobile") == (None, "FAILED")


def test_parse_total_sold_handles_vietnamese_units() -> None:
    assert parse_total_sold("Đã bán 1,5k") == (1500.0, "OK")
    assert parse_total_sold("Đã bán 250") == (250.0, "OK")
    assert parse_total_sold(None) == (None, "MISSING")


def test_normalize_brand_standardizes_aliases() -> None:
    assert normalize_brand("iphone") == "Apple"
    assert normalize_brand("ASUS") == "ASUS"
    assert normalize_brand("asus") == "ASUS"
    assert normalize_brand("Hewlett-Packard") == "HP"
    assert normalize_brand("   ") is None


def test_attr_extract_parses_specs_and_blocks_price_in_network() -> None:
    attrs = {
        "Dung lượng RAM": "16 GB",
        "Hỗ trợ RAM tối đa": "32 GB",
        "Ổ cứng": "512 GB SSD NVMe",
        "Kích thước màn hình": "15.6 inches",
        "Công nghệ màn hình": "Tấm nền IPS 144Hz",
        "Loại CPU": "Intel Core i5-13420H",
        "Card đồ họa": "NVIDIA GeForce RTX 4050",
        "Pin": "57.5 Wh",
        "Công suất sạc": "120 W",
        "Mạng di động": "18.990.000₫",
        "Màu sắc": "Đen",
    }
    extracted = attr_extract(attrs)
    assert extracted["installed_ram_gb"] == 16.0
    assert extracted["max_ram_gb"] == 32.0
    assert extracted["storage_gb"] == 512.0
    assert extracted["screen_size_inch"] == 15.6
    assert extracted["display_type_norm"] == "IPS"
    assert extracted["cpu_norm"] == "Intel Core i5-13420H"
    assert extracted["gpu_norm"] == "NVIDIA GeForce RTX 4050"
    assert extracted["battery_wh"] == 57.5
    assert extracted["charger_watt"] == 120.0
    assert extracted["network_type_norm"] is None
    assert extracted["color_norm"] == "Đen"


def test_processed_outputs_and_crosswalk_integrity() -> None:
    products_path = ROOT / "data" / "processed" / "products_processed.jsonl"
    reviews_path = ROOT / "data" / "processed" / "reviews_processed.jsonl"
    crosswalk_path = ROOT / "data" / "processed" / "listing_id_crosswalk.csv"

    with products_path.open(encoding="utf-8") as handle:
        prod_rows = [json.loads(line) for line in handle if line.strip()]
    with reviews_path.open(encoding="utf-8") as handle:
        rev_rows = [json.loads(line) for line in handle if line.strip()]

    assert len(prod_rows) == 10_316
    assert len(rev_rows) == 15_805
    prod_ids = {r["listing_record_id"] for r in prod_rows}
    rev_ids = {r["review_record_id"] for r in rev_rows}
    assert len(prod_ids) == 10_316
    assert len(rev_ids) == 15_805

    cw = pd.read_csv(crosswalk_path, dtype=str)
    assert len(cw) == 10_316
    assert cw["listing_record_id_cleaned"].is_unique
    assert cw["listing_record_id_processed"].isin(prod_ids).all()
