"""Offline unit tests for TV5 Hedonic Fair-Value price prediction pipeline."""

from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
TV5_MODELS_DIR = ROOT / "src" / "price_prediction" / "models"


@pytest.fixture(scope="module")
def tv5_modules():
    if str(TV5_MODELS_DIR) not in sys.path:
        sys.path.insert(0, str(TV5_MODELS_DIR))
    import config
    import features

    return config, features


def test_leakage_columns_exclude_price_and_segment_signals(tv5_modules) -> None:
    config, _ = tv5_modules
    forbidden = {
        "discount_rate",
        "original_price_vnd",
        "community_id",
        "segment_label",
        "price_median",
        "combined_flag",
        "anomaly_severity",
    }
    assert forbidden <= set(config.LEAKAGE_COLS)
    all_model_features = set(
        config.LAPTOP_NUM_FEATURES
        + config.LAPTOP_CAT_FEATURES
        + config.SMARTPHONE_NUM_FEATURES
        + config.SMARTPHONE_CAT_FEATURES
    )
    assert forbidden.isdisjoint(all_model_features)


def test_is_corrupted_record_flags_desktop_brand_conflict_and_unknown_model(tv5_modules) -> None:
    _, features = tv5_modules
    df = pd.DataFrame(
        [
            {
                "category_clean": "laptop",
                "brand": "Apple",
                "model_clean": "iMac 24 M3",
                "product_name": "Apple iMac 24 inch M3 16GB/512GB",
                "screen_size_inch": 24.0,
                "price_vnd": 36_990_000.0,
            },
            {
                "category_clean": "smartphone",
                "brand": "Samsung",
                "model_clean": "iPhone 15",
                "product_name": "iPhone 15 128GB chính hãng",
                "screen_size_inch": 6.1,
                "price_vnd": 19_990_000.0,
            },
            {
                "category_clean": "laptop",
                "brand": "ASUS",
                "model_clean": "Unknown",
                "product_name": "Laptop ASUS mẫu thử",
                "screen_size_inch": 15.6,
                "price_vnd": 14_990_000.0,
            },
            {
                "category_clean": "laptop",
                "brand": "ASUS",
                "model_clean": "Vivobook 15",
                "product_name": "Laptop ASUS Vivobook 15 i5-13500H 16GB 512GB",
                "screen_size_inch": 15.6,
                "price_vnd": 16_490_000.0,
            },
        ]
    )
    mask = features._is_corrupted_record(df)
    assert mask.tolist() == [True, True, True, False]


def test_hardware_feature_engineer_fits_on_train_only_without_nan_outputs(tv5_modules) -> None:
    config, features = tv5_modules
    train = pd.DataFrame(
        [
            {
                "brand": "ASUS",
                "model_clean": "Vivobook 15",
                "seller_name": "CellphoneS",
                "cpu_model": "Intel Core i5-13500H",
                "gpu_model": "Intel Iris Xe Graphics",
                "ram_gb": 16.0,
                "storage_gb": 512.0,
                "screen_size_inch": 15.6,
                "battery_wh": 50.0,
                "charger_watt": 65.0,
                "availability_status": "in_stock",
                "cpu_perf_rating": 42.0,
                "gpu_perf_rating": 11.0,
                "hw_seller_count": 2.0,
                "has_review_data": 1.0,
                "review_count_usable": 12.0,
                "avg_sentiment_score": 0.8,
                "sentiment_positive_ratio": 0.85,
                "sentiment_net_score": 0.7,
            },
            {
                "brand": "Apple",
                "model_clean": "MacBook Air M3",
                "seller_name": "FPT",
                "cpu_model": "Apple M3",
                "gpu_model": "Apple 10-core GPU",
                "ram_gb": 16.0,
                "storage_gb": 512.0,
                "screen_size_inch": 13.6,
                "battery_wh": 52.6,
                "charger_watt": 35.0,
                "availability_status": "out_of_stock",
                "cpu_perf_rating": 55.0,
                "gpu_perf_rating": np.nan,
                "hw_seller_count": 4.0,
                "has_review_data": 0.0,
                "review_count_usable": 0.0,
                "avg_sentiment_score": np.nan,
                "sentiment_positive_ratio": np.nan,
                "sentiment_net_score": np.nan,
            },
        ]
    )
    engineer = features.HardwareFeatureEngineer("laptop", cat_dtype="object")
    transformed = engineer.fit_transform(train)
    assert set(config.LAPTOP_NUM_FEATURES + config.LAPTOP_CAT_FEATURES) <= set(transformed.columns)
    assert transformed["is_out_of_stock"].tolist() == [0.0, 1.0]
    assert np.isfinite(transformed["brand_sentiment_prior"]).all()


def test_price_predictor_validates_category_and_returns_positive_prices() -> None:
    from src.price_prediction.predictor import PricePredictor

    predictor = PricePredictor(laptop_model="lgbm", smartphone_model="lgbm")
    laptop_pred = predictor.predict(
        {
            "category": "laptop",
            "brand": "ASUS",
            "model_clean": "Vivobook 15",
            "seller_name": "CellphoneS",
            "ram_gb": 16,
            "storage_gb": 512,
            "cpu_model": "Intel Core i5-13500H",
            "gpu_model": "Intel Iris Xe Graphics",
            "screen_size_inch": 15.6,
        }
    )
    phone_pred = predictor.predict(
        {
            "category": "smartphone",
            "brand": "Apple",
            "model_clean": "iPhone 15 Pro Max",
            "seller_name": "FPT",
            "ram_gb": 8,
            "storage_gb": 256,
            "cpu_model": "Apple A17 Pro",
            "screen_size_inch": 6.7,
        }
    )
    assert laptop_pred["category"] == "laptop" and laptop_pred["predicted_price_vnd"] > 3_000_000
    assert phone_pred["category"] == "smartphone" and phone_pred["predicted_price_vnd"] > 5_000_000

    with pytest.raises(ValueError, match="category"):
        predictor.predict({"category": "tablet", "brand": "Apple"})
