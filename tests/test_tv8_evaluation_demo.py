"""Regression checks for the IT4930 Market Intelligence & Fair-Value Analytics platform."""

from importlib import import_module
from pathlib import Path

import numpy as np
import pandas as pd
import pytest
from PIL import Image


ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "src" / "evaluation_demo"
OUTPUT = DEMO / "outputs"
CATEGORIES = {"laptop": (3227, 819), "smartphone": (3276, 810)}
MODELS = ("ridge", "rf", "lgbm")
EXPECTED_TABS = [
    "Tổng quan & Quy luật giá",
    "Cơ hội kinh doanh",
    "Tiếng nói khách hàng",
    "Thẩm định giá hợp lý",
    "Kiểm toán bất thường",
    "Đánh giá mô hình & XAI",
]
TABLES = {
    "table_10_1_model_benchmark_3d.csv": {"category", "model", "mae_vnd", "rmse_vnd", "r2", "mae_change_pct"},
    "table_10_2_ablation_and_tv7_sensitivity.csv": {"stage", "category", "model", "n_train", "n_test", "mae_vnd"},
    "table_10_3_error_by_price_tier.csv": {"segment", "n_test", "mae_vnd"},
    "table_10_4_error_by_brand_and_seller.csv": {"dimension", "segment", "n_test", "mae_vnd"},
    "table_10_5_error_by_stock_and_missingness.csv": {"dimension", "segment", "n_test", "mae_vnd"},
    "table_10_6_cross_store_generalization.csv": {"segment", "n_test", "mae_vnd"},
    "table_10_7_top20_worst_predictions_audit.csv": {"listing_record_id", "rank", "anomaly_severity", "absolute_error_vnd"},
}
FIGURES = [
    "fig_10_1_residual_and_actual_vs_pred.png",
    "fig_10_2_error_by_price_tier_and_seller.png",
    "fig_10_3_ablation_and_sensitivity_chart.png",
    "fig_10_4_shap_summary_laptop.png",
    "fig_10_5_shap_summary_smartphone.png",
    "fig_10_6_shap_waterfall_examples.png",
    "fig_10_7_monotonicity_sanity_check.png",
]
SCREENSHOTS = ["01_du_doan_gia.jpg", "02_so_sanh_mo_hinh.jpg", "03_phan_tich_sai_so.jpg", "04_giai_thich_mo_hinh.jpg"]
ALIAS_EXAMPLE = {
    "brand": "apple", "model_clean": "iphone 15 pro max", "seller_name": "fpt shop",
    "cpu_model": "apple a17 pro", "ram_gb": 8, "storage_gb": 256, "screen_size_inch": 6.7,
}


@pytest.fixture(scope="module")
def api():
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(DEMO))
        yield import_module("demo_data")


@pytest.fixture(scope="module")
def market_api():
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(DEMO))
        yield import_module("market_data")


@pytest.fixture(scope="module")
def splits(api):
    return api.load_demo_data()


@pytest.fixture(scope="module")
def models(api, splits):
    return {(category, key): api.load_demo_model(category, key) for category in splits for key in MODELS}


@pytest.fixture(scope="module")
def benchmark():
    return pd.read_csv(OUTPUT / "tables" / next(iter(TABLES))).set_index(["category", "model"])


@pytest.mark.parametrize("category", CATEGORIES)
def test_frozen_splits_are_disjoint_and_preserve_test_ids(splits, category):
    split = splits[category]
    assert (len(split.X_train), len(split.X_test)) == CATEGORIES[category]
    assert split.X_train.index.equals(split.y_train.index)
    assert split.X_test.index.equals(split.y_test.index)
    assert split.X_test.index.equals(split.test_metadata.index)
    assert set(split.train_metadata["source_parent_id"]).isdisjoint(split.test_metadata["source_parent_id"])
    assert not {"price_vnd", "source_parent_id", "listing_record_id"}.intersection(split.X_test.columns)
    assert split.train_metadata["listing_record_id"].is_unique
    assert split.test_metadata["listing_record_id"].is_unique
    assert not split.test_metadata["source_parent_id"].eq(split.test_metadata["listing_record_id"]).all()


@pytest.mark.parametrize("category", CATEGORIES)
@pytest.mark.parametrize("key", MODELS)
def test_tv5_model_reproduces_benchmark(models, splits, benchmark, category, key):
    split = splits[category]
    prediction = models[category, key].predict(split.X_test)
    assert prediction.shape == (CATEGORIES[category][1],)
    assert np.isfinite(prediction).all()
    error = prediction - split.y_test.to_numpy()
    row = benchmark.loc[category, key]
    assert np.abs(error).mean() == pytest.approx(row["mae_vnd"], rel=1e-8)
    assert np.sqrt(np.mean(error ** 2)) == pytest.approx(row["rmse_vnd"], rel=1e-8)


def test_apple_fpt_alias_preserves_reference_price(api, splits, models):
    category = "smartphone"
    aliased = api.prediction_frame(ALIAS_EXAMPLE, category, splits[category])
    canonical = api.prediction_frame({
        **ALIAS_EXAMPLE, "brand": "Apple", "model_clean": "iPhone 15 Pro Max",
        "seller_name": "FPT", "cpu_model": "Apple A17 Pro",
    }, category, splits[category])
    pd.testing.assert_frame_equal(aliased, canonical)
    price = models[category, "rf"].predict(aliased)[0]
    assert price == pytest.approx(25_862_396, abs=2)


@pytest.mark.parametrize("key", MODELS)
def test_demo_contributions_reconstruct_prediction(api, splits, models, key):
    category = "smartphone"
    split = splits[category]
    frame = api.prediction_frame(ALIAS_EXAMPLE, category, split)
    model = models[category, key]
    baseline, contributions = api.local_explanation(model, key, frame, split.X_train)
    assert contributions["feature"].is_unique
    assert np.isfinite(contributions["delta_vnd"]).all()
    assert baseline + contributions["delta_vnd"].sum() == pytest.approx(model.predict(frame)[0], rel=1e-7)


def test_nearby_catalog_is_ranked_independently_of_price(api, splits):
    catalog = api.build_catalog(splits)
    assert len(catalog) == 8132 and catalog["listing_record_id"].is_unique
    product = api.prediction_frame(ALIAS_EXAMPLE, "smartphone", splits["smartphone"]).iloc[0].to_dict()
    matches = api.similar_listings(catalog, "smartphone", product)
    alternative = api.similar_listings(catalog.assign(price_vnd=-catalog["price_vnd"]), "smartphone", product)
    assert len(matches) == 5
    assert matches["category_clean"].eq("smartphone").all()
    assert not matches.duplicated(["seller_name", "brand", "model_clean", "cpu_model", "gpu_model", "ram_gb", "storage_gb"]).any()
    assert matches["listing_record_id"].tolist() == alternative["listing_record_id"].tolist()


def test_catalog_enriches_tv7_audit_and_tv6_reviews(api, splits):
    catalog = api.build_catalog(splits)
    expected_cols = {
        "anomaly_type",
        "recommended_action",
        "combined_flag",
        "methods_agree",
        "has_review_data",
        "review_count_usable",
        "avg_sentiment_score",
        "avg_rating",
    }
    assert expected_cols <= set(catalog.columns)
    assert not catalog["anomaly_type"].isna().any()
    assert not catalog["recommended_action"].isna().any()
    assert set(catalog["anomaly_type"]).issubset({
        "none",
        "low_price_or_category_noise",
        "hardware_spec_error",
        "rare_valid_flagship",
        "spec_price_mismatch_review",
    })


def test_hardware_compatibility_blocks_invalid_cross_brand_specs(api, splits):
    apple_lap = api.build_compatibility_options(splits["laptop"].X_train, "laptop", brand="Apple")
    assert apple_lap["cpu_models"]
    assert not any(
        bad in cpu.casefold()
        for cpu in apple_lap["cpu_models"]
        for bad in ("snapdragon", "ryzen", "mediatek", "exynos")
    )
    assert not any(
        bad in gpu.casefold()
        for gpu in apple_lap["gpu_models"]
        for bad in ("rtx", "gtx", "geforce", "nvidia")
    )

    apple_phone = api.build_compatibility_options(splits["smartphone"].X_train, "smartphone", brand="Apple")
    assert apple_phone["cpu_models"]
    assert all("apple" in cpu.casefold() or cpu.casefold().startswith("a") for cpu in apple_phone["cpu_models"])
    assert not any("vnđ" in net.casefold() or "vnd" in net.casefold() for net in apple_phone["network_types"])

    asus_lap = api.build_compatibility_options(splits["laptop"].X_train, "laptop", brand="ASUS")
    samsung_phone = api.build_compatibility_options(splits["smartphone"].X_train, "smartphone", brand="Samsung")
    assert not any("apple" in cpu.casefold() for cpu in asus_lap["cpu_models"])
    assert not any("apple" in gpu.casefold() for gpu in asus_lap["gpu_models"])
    assert not any("apple" in cpu.casefold() for cpu in samsung_phone["cpu_models"])


@pytest.mark.parametrize("category", CATEGORIES)
def test_audit_listing_fair_value_is_consistent(api, splits, models, category):
    catalog = api.build_catalog(splits)
    row = catalog.loc[catalog["category_clean"].eq(category)].iloc[0]
    res = api.audit_listing_fair_value(row, splits[category], models[category, "lgbm"], mdape_pct=9.5)
    assert np.isfinite(res["fair_value_vnd"]) and res["fair_value_vnd"] > 0
    assert res["gap_vnd"] == pytest.approx(res["recorded_price_vnd"] - res["fair_value_vnd"], rel=1e-9)
    assert res["low_fair_vnd"] <= res["fair_value_vnd"] <= res["high_fair_vnd"]
    assert res["verdict"] in {"undervalued", "fair", "overvalued"}


def test_market_data_loaders_cover_all_tv1_to_tv7_pillars(market_api):
    kpis = market_api.load_platform_kpis()
    assert kpis["total_listings"] == 10_316
    assert kpis["total_reviews"] == 15_805
    assert kpis["usable_reviews"] == 14_869
    assert kpis["canonical_products"] == 4_414
    assert kpis["flagged_anomalies"] == 715

    eda_items = market_api.get_eda_items()
    assert len(eda_items) == 15
    for item in eda_items:
        assert item["figure_path"].is_file()
        assert item["question"] and item["finding"] and item["action"]

    slide_items = market_api.get_slide_overview_items()
    assert len(slide_items) == 4
    for item in slide_items:
        assert item["figure_path"].is_file()
        assert item["question"] and item["finding"] and item["action"]
        assert "Tab 3" not in item["action"]
    assert "Tab 4" in next(i["action"] for i in slide_items if i["key"] == "jaccard_overlap")

    pos_df = market_api.load_retailer_price_position_summary()
    assert list(pos_df.columns) == ["Nhà bán lẻ", "Lap. SP", "Lap. Win (%)", "Ph. SP", "Ph. Win (%)"]
    assert len(pos_df) == 5
    assert pos_df.iloc[0]["Nhà bán lẻ"] == "Hoàng Hà"
    assert pos_df.iloc[0]["Lap. Win (%)"] == pytest.approx(75.86, abs=0.01)

    holes = market_api.load_structural_holes()
    assert len(holes) == 94
    assert int(holes["gap_type"].eq("retailer_blind_spot").sum()) == 72
    assert int(holes["gap_type"].eq("underserved_high_demand").sum()) == 22

    flags = market_api.load_tv7_full_flags()
    type_summary = market_api.summarize_tv7_types(flags)
    assert len(flags) == 10_316
    assert int(type_summary["listing_count"].sum()) == 715
    assert len(type_summary) == 4

    tv6_charts = market_api.get_tv6_charts()
    assert len(tv6_charts) == 6 and all(c["figure_path"].is_file() for c in tv6_charts)


@pytest.mark.parametrize("filename", TABLES)
def test_report_tables_are_readable(filename):
    table = pd.read_csv(OUTPUT / "tables" / filename)
    assert not table.empty and TABLES[filename] <= set(table.columns)
    if filename.startswith("table_10_2"):
        assert table.groupby("stage").size().to_dict() == {stage: 6 for stage in ("S1", "S2", "S3", "S4", "S5a", "S5b")}
        assert not table.duplicated(["stage", "category", "model"]).any()
    if filename.startswith("table_10_7"):
        assert len(table) == 20 and table["listing_record_id"].is_unique


@pytest.mark.parametrize("filename", FIGURES)
def test_report_figures_are_valid_300_dpi_png(filename):
    with Image.open(OUTPUT / "figures" / filename) as image:
        assert image.format == "PNG"
        assert image.size[0] >= 2400
        assert image.info.get("dpi") == pytest.approx((300, 300), abs=0.5)
        image.verify()


@pytest.mark.parametrize("filename", SCREENSHOTS)
def test_demo_screenshots_are_valid_jpeg(filename):
    path = OUTPUT / "demo_screenshots" / filename
    if not path.is_file():
        pytest.skip("Local demo screenshots are gitignored on fresh clones")
    with Image.open(path) as image:
        assert image.format == "JPEG" and image.size[0] >= 1200
        image.verify()


def test_app_renders_six_tabs_and_supports_both_fair_value_modes():
    import re
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(DEMO / "app.py"), default_timeout=90).run()
    assert [tab.label for tab in app.tabs] == EXPECTED_TABS
    assert not app.exception and not app.error
    assert app.tabs[0].radio(key="tab1_overview_mode").value == "slide_highlights"
    assert len(app.tabs[0].subheader) == 4
    assert app.tabs[1].selectbox(key="market_target").value == "Viettel"

    graph_tab, review_tab = app.tabs[1], app.tabs[2]
    assert not graph_tab.radio
    assert not review_tab.radio
    assert any(select.label == "Chọn biểu đồ phân tích NLP chuyên sâu" for select in review_tab.selectbox)
    assert not any(select.label == "Chọn biểu đồ phân tích NLP chuyên sâu" for select in graph_tab.selectbox)
    assert any("Nhà bán lẻ – Sản phẩm chuẩn" in expander.label for expander in graph_tab.expander)
    assert all(not expander.proto.expanded for expander in graph_tab.expander)
    sections = [item.value for item in graph_tab.markdown if item.value.startswith('### ')]
    assert sections[:3] == ['### 01 — Cơ hội kinh doanh ưu tiên', '### 02 — Sản phẩm đề xuất',
                            '### 03 — Bản đồ cơ hội thị trường']

    app.selectbox(key="market_category").set_value("smartphone").run()
    assert not app.exception and not app.error
    assert any("Điện thoại" in expander.label and "Nhà bán lẻ – Sản phẩm chuẩn" in expander.label for expander in app.tabs[1].expander)
    app.selectbox(key="market_kind").set_value("Blind Spot").run()
    assert not app.exception and not app.error

    # Verify zero TV1-TV8 tags leak into rendered UI labels, metrics, or subheaders
    tv_pat = re.compile(r"\bTV[1-8]\b")
    for el in [*app.tabs, *app.metric, *app.subheader]:
        txt = getattr(el, "label", "") or getattr(el, "value", "")
        assert not tv_pat.search(str(txt)), f"Unexpected TV tag in UI element: {txt}"

    # Verify Tab 1 can switch from 4-chart slide highlights to full 15-chart EDA drill-down
    app.radio(key="tab1_overview_mode").set_value("full_eda").run()
    assert not app.exception and not app.error
    assert app.tabs[0].selectbox(key="eda_theme_selector").value == "market_price_discount"
    app.radio(key="tab1_overview_mode").set_value("slide_highlights").run()
    assert not app.exception and not app.error

    # Verify Light <-> Dark mode toggle works cleanly in both directions
    app.toggle(key="dark_mode_toggle").set_value(True).run()
    assert not app.exception and not app.error
    assert app.toggle(key="dark_mode_toggle").value is True
    app.toggle(key="dark_mode_toggle").set_value(False).run()
    assert not app.exception and not app.error
    assert app.toggle(key="dark_mode_toggle").value is False

    initial_metrics = {metric.label: metric.value for metric in app.metric}
    assert initial_metrics["Tổng sản phẩm thu thập"] == "10.316"
    assert initial_metrics["Tỷ lệ đánh giá 5 sao"] == "80,08%"
    assert "Giá niêm yết thực tế tại sàn" in initial_metrics
    assert "Giá hợp lý theo cấu hình (Fair Value)" in initial_metrics
    assert "Độ lệch (Thực tế − Hợp lý)" in initial_metrics

    app.radio(key="fair_value_mode").set_value("simulate_sku").run()
    assert not app.exception and not app.error
    next(button for button in app.button if button.label == "Dự đoán giá").click().run()
    assert not app.exception and not app.error
    sim_metrics = {metric.label: metric.value for metric in app.metric}
    assert sim_metrics["Giá dự đoán"] == "22.909.183 đ"


def test_acer_aspire_go_15_lifecycle_label_and_segment_comparables(api, splits, models):
    catalog = api.build_catalog(splits)
    acer = catalog.loc[
        catalog["category_clean"].eq("laptop")
        & catalog["product_name"].fillna("").str.contains("AG15-72P-54GY", na=False)
    ].iloc[0]
    audit = api.audit_listing_fair_value(acer, splits["laptop"], models["laptop", "lgbm"], mdape_pct=7.92)
    _, contrib = api.local_explanation(models["laptop", "lgbm"], "lgbm", audit["frame"], splits["laptop"].X_train)
    oos_label = contrib.loc[contrib["feature"].eq("is_out_of_stock"), "label"].iloc[0]
    assert "Đang mở bán" in oos_label and "Hết hàng" not in oos_label

    comps = api.similar_listings(catalog, "laptop", acer.to_dict(), limit=5)
    assert len(comps) == 5
    assert acer["listing_record_id"] not in set(comps["listing_record_id"])
    assert not comps["product_name"].str.contains("Nitro|Predator|ROG|TUF", case=False, na=False).any()


def test_asus_d415da_simulation_enriches_benchmarks_and_flags_conditional_ood(api, splits, models):
    p_base = {
        "brand": "ASUS",
        "model_clean": "D415DA",
        "seller_name": "CellphoneS",
        "cpu_model": "Ryzen 3 3250U",
        "ram_gb": 4,
        "storage_gb": 512,
        "screen_size_inch": 14.0,
        "battery_wh": 37.0,
        "gpu_model": "AMD Radeon Graphics",
    }
    frame_base, meta = api.build_simulation_frame(p_base, "laptop", splits["laptop"], lifecycle_mode="auto")
    pred_base = float(models["laptop", "lgbm"].predict(frame_base)[0])
    assert meta["lifecycle_inferred"] == "eol_auto"
    assert set(meta["enriched_benchmarks"]) == {"cpu_perf_rating", "gpu_perf_rating"}
    assert 8_000_000 <= pred_base <= 9_800_000  # Actual CellphoneS listing is 8.99M (previously 13.35M)

    p_ood = {**p_base, "ram_gb": 16, "storage_gb": 1024}
    frame_ood, _ = api.build_simulation_frame(p_ood, "laptop", splits["laptop"], lifecycle_mode="auto")
    pred_ood = float(models["laptop", "lgbm"].predict(frame_ood)[0])
    assert pred_ood < 16_000_000  # Previously extrapolated to 26.05M
    warnings = api.check_hardware_ood(p_ood, "laptop", splits["laptop"].X_train, splits["laptop"].y_train)
    assert any("Conditional OOD" in w for w in warnings)


def test_grouped_shap_eliminates_opposing_cpu_bars_and_clean_ux_labels(api, market_api, splits, models):
    import re

    tv_pat = re.compile(r"\bTV[1-8]\b")
    assert not any(tv_pat.search(lbl) for lbl in api.DISPLAY_LABELS.values())
    assert api.format_display_type("OLED|LED") == "OLED"
    assert api.format_availability("in_stock") == "Đang mở bán"
    assert api.format_availability("unknown") == "Đang niêm yết (chưa rõ tồn)"

    catalog = api.build_catalog(splits)
    phone = catalog.loc[catalog["category_clean"].eq("smartphone") & catalog["availability_status"].eq("in_stock")].iloc[0]
    audit = api.audit_listing_fair_value(phone, splits["smartphone"], models["smartphone", "lgbm"], mdape_pct=10.99)
    base, contrib = api.local_explanation(models["smartphone", "lgbm"], "lgbm", audit["frame"], splits["smartphone"].X_train)
    assert "cpu_soc_composite" in set(contrib["feature"])
    assert not {"cpu_benchmark_score", "cpu_passmark", "cpu_geekbench_5_multi"}.intersection(contrib["feature"])
    assert base + contrib["delta_vnd"].sum() == pytest.approx(audit["fair_value_vnd"], rel=1e-7)

    lda = market_api.load_tv6_lda_topics()
    stopwords = {"không", "được", "máy", "có", "mua", "mình"}
    for kw_str in lda["top_keywords"]:
        tokens = {t.strip().casefold() for t in str(kw_str).split(",")}
        assert stopwords.isdisjoint(tokens)


def test_cross_platform_plot_figures_renders_300_dpi_pngs(tmp_path):
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(DEMO))
        plotter = import_module("plot_figures")

    out_ablation = plotter.render_ablation_figure(figure_dir=tmp_path)
    out_diag = plotter.render_error_diagnostic_figures(figure_dir=tmp_path)
    out_xai = plotter.render_explainability_figures(figure_dir=tmp_path)
    all_paths = [out_ablation, *out_diag, *out_xai]
    assert len(all_paths) == 7
    for path in all_paths:
        assert path.is_file()
        with Image.open(path) as img:
            assert img.format == "PNG"
            assert img.size[0] >= 2400
            assert img.info.get("dpi") == pytest.approx((300, 300), abs=0.5)


def test_light_and_dark_mode_css_and_altair_styling(monkeypatch):
    import altair as alt

    monkeypatch.syspath_prepend(str(DEMO))
    app_mod = import_module("app")

    emitted = []
    monkeypatch.setattr(app_mod.st, "html", emitted.append)
    monkeypatch.setattr(app_mod, "_is_native_dark", lambda: True)

    app_mod.render_theme_css(dark=False)
    light_css = emitted[-1]
    assert "--ds-bg: #F8FAFC;" in light_css
    assert "--ds-ink: #0F2340;" in light_css
    assert "color-scheme: light;" in light_css
    assert '[data-baseweb="select"] > div' in light_css
    assert '[data-testid="stDataFrame"], [data-testid="stJson"]' in light_css
    assert '[data-testid="stMetricDelta"]' in light_css
    assert '[data-testid="stAlertContainer"]' in light_css
    assert "opacity: 1 !important;" in light_css
    assert "filter: invert(0.92)" in light_css

    monkeypatch.setattr(app_mod, "_is_native_dark", lambda: False)
    app_mod.render_theme_css(dark=False)
    native_light_css = emitted[-1]
    assert "filter: invert" not in native_light_css

    app_mod.render_theme_css(dark=True)
    dark_css = emitted[-1]
    assert "--ds-bg: #0B1220;" in dark_css
    assert "color-scheme: dark;" in dark_css
    assert "filter: invert(0.90)" in dark_css

    sample_chart = alt.Chart(pd.DataFrame({"x": [1, 2], "y": [3, 4]})).mark_bar().encode(x="x:Q", y="y:Q")
    light_spec = app_mod.style_altair_chart(sample_chart, dark=False).to_dict()
    dark_spec = app_mod.style_altair_chart(sample_chart, dark=True).to_dict()
    assert light_spec["config"]["background"] == "#FFFFFF"
    assert light_spec["config"]["axis"]["labelColor"] == "#334155"
    assert dark_spec["config"]["background"] == "#131E33"
    assert dark_spec["config"]["axis"]["labelColor"] == "#CBD5E1"

