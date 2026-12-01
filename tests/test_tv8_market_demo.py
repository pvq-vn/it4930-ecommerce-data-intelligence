"""The market view reuses TV5 pricing without leaking observed prices/features."""

import json
from io import BytesIO
from importlib import import_module
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

ROOT = Path(__file__).resolve().parents[1]
DEMO = ROOT / "src/evaluation_demo"


@pytest.fixture(scope="module")
def api():
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(DEMO))
        yield import_module("market_opportunity_data")


@pytest.fixture(scope="module")
def splits():
    with pytest.MonkeyPatch.context() as patch:
        patch.syspath_prepend(str(DEMO))
        return import_module("demo_data").load_demo_data()


@pytest.mark.parametrize("category", ["laptop", "smartphone"])
def test_candidate_price_equals_direct_tv5_input(api, splits, category):
    bundle = api.load_market_bundle()
    candidate = bundle.recommendations.query("category == @category and target_retailer != 'ALL_MARKET'").iloc[0].to_dict()
    split = splits[category]
    target = candidate["target_retailer"]
    frame, warnings = api.candidate_frame(candidate, target, split)
    from demo_data import load_demo_model
    model = load_demo_model(category, "lgbm")
    benchmark = pd.read_csv(DEMO / "outputs/tables/table_10_1_model_benchmark_3d.csv")
    result = api.estimate_candidate(candidate, target, "lgbm", split, model, benchmark)
    assert result["predicted_price_vnd"] == pytest.approx(model.predict(frame)[0])
    assert np.isfinite(result["predicted_price_vnd"]) and result["predicted_price_vnd"] > 0
    assert not {"price_vnd", "price_median", "community_id", "opportunity_id", "listing_record_id"}.intersection(frame)
    for field in ["review_count_usable", "has_review_data", "is_out_of_stock"]:
        if field in frame:
            assert frame[field].isna().all()
    assert warnings  # This is a hypothetical listing, with unavailable target-specific features.
    payload = api.download_csv(pd.DataFrame([candidate]), {candidate["candidate_id"]: result}, target, "lgbm")
    downloaded = pd.read_csv(BytesIO(payload)).iloc[0]
    assert downloaded.predicted_price_vnd == pytest.approx(result["predicted_price_vnd"])
    assert downloaded.pricing_target == target and downloaded.pricing_status == "estimated"
    other_target = "FPT" if target != "FPT" else "Viettel"
    changed = api.download_csv(pd.DataFrame([candidate]), {candidate["candidate_id"]: result}, other_target, "lgbm")
    assert pd.read_csv(BytesIO(changed)).predicted_price_vnd.isna().all()


def test_target_and_configuration_are_part_of_request_key(api, splits):
    candidate = api.load_market_bundle().recommendations.iloc[0].to_dict()
    split = splits[candidate["category"]]
    a, _ = api.candidate_frame(candidate, "FPT", split)
    b, _ = api.candidate_frame(candidate, "Viettel", split)
    assert a.seller_name.iloc[0] != b.seller_name.iloc[0]
    key = api.pricing_key(candidate, "FPT", "lgbm", "modelhash")
    assert key != api.pricing_key(candidate, "Viettel", "lgbm", "modelhash")
    assert key != api.pricing_key({**candidate, "ram_gb": 64}, "FPT", "lgbm", "modelhash")
    assert key != api.pricing_key(candidate, "FPT", "rf", "modelhash")
    assert key != api.pricing_key(candidate, "FPT", "lgbm", "changedhash")


def test_invalid_candidates_and_unknown_target_are_rejected(api, splits):
    candidate = api.load_market_bundle().recommendations.iloc[0].to_dict()
    split = splits[candidate["category"]]
    with pytest.raises(ValueError):
        api.candidate_frame({**candidate, "ram_gb": -1}, "FPT", split)
    with pytest.raises(ValueError):
        api.candidate_frame({**candidate, "status": "needs_verification"}, "FPT", split)
    with pytest.raises(ValueError):
        api.candidate_frame(candidate, "ALL_MARKET", split)


def test_download_preserves_unpriced_state_and_escapes_formulas(api):
    rows = pd.DataFrame([dict(candidate_id="a", model_clean="=HYPERLINK(x)", price_vnd=123)])
    exported = pd.read_csv(BytesIO(api.download_csv(rows, {}, "FPT", "lgbm")))
    assert exported.predicted_price_vnd.isna().all()
    assert exported.pricing_status.iloc[0] == "not_estimated"
    assert exported.model_clean.iloc[0].startswith("'=")


def test_automatic_price_errors_do_not_block_other_products_or_csv(api, splits, monkeypatch):
    import market_tab

    rows = api.load_market_bundle().recommendations.query("category == 'laptop' and target_retailer == 'Viettel'").head(2).copy()
    rows.loc[rows.index[0], 'ram_gb'] = -1

    class Model:
        def predict(self, frame):
            return np.full(len(frame), 12345678.0)

    monkeypatch.setattr(market_tab, 'pricing_model', lambda *args: Model())
    monkeypatch.setattr(market_tab, 'pricing_splits', lambda: splits)
    market_tab.cached_prices.clear()
    results = market_tab.cached_prices(rows, 'Viettel', 'laptop', 'test-model', 'test-snapshot')
    failed, priced = rows.candidate_id.tolist()
    assert results[failed]['pricing_status'] == 'not_estimated'
    assert results[failed]['pricing_error']
    assert results[priced]['predicted_price_vnd'] == 12345678.0
    exported = pd.read_csv(BytesIO(api.download_csv(rows, results, 'Viettel', 'lgbm'))).set_index('candidate_id')
    assert pd.isna(exported.loc[failed, 'predicted_price_vnd'])
    assert exported.loc[failed, 'pricing_error']
    assert exported.loc[priced, 'predicted_price_vnd'] == 12345678.0

    def missing_model(*args):
        raise FileNotFoundError('missing model artifact')

    monkeypatch.setattr(market_tab, 'pricing_model', missing_model)
    unavailable = market_tab.cached_prices(rows, 'Viettel', 'laptop', 'missing-model', 'test-snapshot')
    assert set(unavailable) == set(rows.candidate_id)
    assert all(value['pricing_error'] == 'missing model artifact' for value in unavailable.values())
    market_tab.cached_prices.clear()


def test_loader_rejects_stale_input_and_tampered_tables(api, tmp_path):
    import shutil
    from src.market_graph.market_exports import MARKET_INPUTS

    source = ROOT / "data/market_graph"
    for name in [*MARKET_INPUTS, "canonical_products.csv"]:
        shutil.copy2(source / name, tmp_path / name)
    shutil.copytree(source / "reports", tmp_path / "reports")
    bundle = api.load_market_bundle(tmp_path)
    assert len(bundle.opportunities) == 94
    assert len(bundle.opportunities) == len(pd.read_csv(source / "structural_holes.csv"))
    assert bundle.manifest["counts"]["opportunities"] == len(bundle.opportunities)
    assert pd.api.types.is_numeric_dtype(bundle.candidates.ram_gb)
    path = tmp_path / "canonical_listings.jsonl"
    original = path.read_bytes()
    path.write_bytes(original + b"\n")
    with pytest.raises(ValueError, match="đồng bộ"):
        api.load_market_bundle(tmp_path)
    path.write_bytes(original)
    table = tmp_path / "reports/product_recommendations.csv"
    table.write_bytes(table.read_bytes() + b"\n")
    with pytest.raises(ValueError, match="đồng bộ"):
        api.load_market_bundle(tmp_path)


def test_market_tab_shows_observed_prices_without_model_pricing_or_jargon(api, monkeypatch):
    import market_tab

    def unexpected_pricing(*args, **kwargs):
        pytest.fail("The simplified TV4 view must not request model prices")

    monkeypatch.setattr(market_tab, "cached_prices", unexpected_pricing)
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_string(
        f"import sys\nsys.path.insert(0, {str(DEMO)!r})\n"
        "from market_tab import render_market_tab\nrender_market_tab()", default_timeout=60,
    ).run()
    assert not app.exception and not app.error
    assert app.selectbox(key="market_target").value == "Viettel"
    table = next(frame.value for frame in app.dataframe if 'Sản phẩm' in frame.value and 'CPU' in frame.value)
    assert 'Giá đề xuất' not in table and 'Giải thích' not in table
    assert 'Giá tại nguồn' in table and 'Mức phù hợp (/100)' in table
    assert not app.session_state['market_prices']
    assert {m.label for m in app.metric} == {'Phân khúc được quan tâm', 'Cơ hội bổ sung', 'Phân khúc đang xem', 'Lượt đề xuất'}
    assert 'Phân khúc được quan tâm' in app.selectbox(key='market_kind').options
    assert not any('Gap Severity' in frame.value for frame in app.dataframe)
    copy = ' '.join(x.value for group in (app.caption, app.markdown, app.info) for x in group)
    assert not any(term in copy for term in ['Hot Market', 'Actionable', 'Gap Severity', 'trung vị độ phủ', 'Giá đề xuất'])
    assert not any('sai số giá' in exp.label for exp in app.expander)
    assert not any(button.key == 'market_estimate' for button in app.button)
    assert not any(select.key in {'market_model', 'market_candidate'} for select in app.selectbox)
    assert len(app.metric) == 4  # No duplicated top-product card.
    app.selectbox(key="market_target").select("FPT").run()
    assert not app.exception and not app.error
    prices = app.session_state['market_prices']
    assert prices == {}
    app.number_input(key="market_price_max").set_value(0.1).run()
    assert not app.exception and app.info


def test_missing_market_artifact_has_recovery_message(api, monkeypatch):
    import market_tab
    from streamlit.testing.v1 import AppTest

    def missing():
        raise FileNotFoundError("missing market manifest")

    monkeypatch.setattr(market_tab, "input_signature", missing)
    app = AppTest.from_string(
        f"import sys\nsys.path.insert(0, {str(DEMO)!r})\n"
        "from market_tab import render_market_tab\nrender_market_tab()",
    ).run()
    assert not app.exception and app.warning


def test_all_recommendations_match_original_listing_and_price(api):
    originals = {r["listing_record_id"]: r for r in (
        json.loads(line) for line in (ROOT / "data/processed/products_cleaned.jsonl").read_text().splitlines()
    )}
    recommendations = api.load_market_bundle().recommendations
    for row in recommendations.to_dict("records"):
        source = originals[row["listing_record_id"]]
        for field in ["brand", "model_clean", "cpu_model", "ram_gb", "storage_gb", "price_vnd", "seller_name"]:
            assert row[field] == source[field], (row["candidate_id"], field)
    assert recommendations.groupby("opportunity_id").size().max() <= 5


def test_market_type_category_top_k_and_invalid_budget(api):
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_string(
        f"import sys\nsys.path.insert(0, {str(DEMO)!r})\n"
        "from market_tab import render_market_tab\nrender_market_tab()", default_timeout=60,
    ).run()
    app.selectbox(key="market_category").select("smartphone").run()
    assert not app.exception and not app.error
    app.selectbox(key="market_kind").select("Hot Market").run()
    assert not app.exception and not app.error
    app.selectbox(key="market_top_k").select(3).run()
    assert not app.exception and not app.error
    table = next(frame.value for frame in app.dataframe if 'Sản phẩm' in frame.value and 'CPU' in frame.value)
    assert 0 < len(table) <= 3
    app.number_input(key='market_price_min').set_value(20).run()
    app.number_input(key='market_price_max').set_value(10).run()
    assert not app.exception and app.info
    assert not app.session_state['market_prices']


def test_simplified_market_preserves_other_business_tabs():
    from streamlit.testing.v1 import AppTest

    app = AppTest.from_file(str(DEMO / "app.py"), default_timeout=90).run()
    assert not app.exception and not app.error
    assert len(app.tabs) >= 5
    table = next(frame.value for frame in app.tabs[1].dataframe if 'Sản phẩm' in frame.value and 'CPU' in frame.value)
    assert 'Giá đề xuất' not in table and 'Giải thích' not in table
    assert table['Giá tại nguồn'].str.endswith(' đ').all()
    app.selectbox(key="market_target").select("FPT").run()
    assert not app.exception and not app.error
    assert app.session_state['market_prices'] == {}
    assert "Giá niêm yết thực tế tại sàn" in {metric.label for metric in app.metric}
