"""Cross-platform Matplotlib renderer for Evaluation & XAI figures (fig_10_1 to fig_10_7).

Replaces the legacy Windows-only PowerShell System.Drawing scripts so all 300-DPI
evaluation charts can be reproduced identically on Windows, macOS, and Linux.

Usage:
    python src/evaluation_demo/plot_figures.py --group all
    python src/evaluation_demo/plot_figures.py --group ablation
    python src/evaluation_demo/plot_figures.py --group diagnostics
    python src/evaluation_demo/plot_figures.py --group explainability
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

OUTPUT_DIR = Path(__file__).resolve().parent / "outputs"
DEFAULT_TABLE_DIR = OUTPUT_DIR / "tables"
DEFAULT_FIGURE_DIR = OUTPUT_DIR / "figures"
DEFAULT_EXPLAIN_JSON = OUTPUT_DIR / "explainability_data.json"

PALETTE = {"ridge": "#196A9F", "rf": "#CE572E", "lgbm": "#008778"}
MODEL_NAMES = {"ridge": "Ridge", "rf": "Random Forest", "lgbm": "LightGBM"}
INK = "#172E43"
MUTED = "#536778"
GRID = "#DFE6EB"
DPI = 300


def _style_axis(ax) -> None:
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color(GRID)
    ax.spines["bottom"].set_color(GRID)
    ax.tick_params(colors=INK, labelsize=9)
    ax.grid(axis="y", color=GRID, linewidth=0.8, alpha=0.85)
    ax.set_axisbelow(True)


def render_ablation_figure(
    table_dir: Path = DEFAULT_TABLE_DIR,
    figure_dir: Path = DEFAULT_FIGURE_DIR,
) -> Path:
    """Render Figure 10.3: Feature ablation (S1->S4) and TV7 sensitivity (S5a/S5b)."""
    figure_dir.mkdir(parents=True, exist_ok=True)
    ablation_df = pd.read_csv(table_dir / "table_10_2_ablation_and_tv7_sensitivity.csv")
    charger_df = pd.read_csv(table_dir / "s2_charger_comparison.csv")
    charger_df = charger_df[charger_df["test_subset"] == "all"]

    lookup = {
        (row["stage"], row["category"], row["model"]): row
        for row in ablation_df.to_dict(orient="records")
    }
    for row in charger_df.to_dict(orient="records"):
        lookup[("S2A", row["category"], row["model"])] = row

    fig, axes = plt.subplots(2, 2, figsize=(9.4, 5.8), dpi=DPI, constrained_layout=True)
    fig.suptitle(
        "Model ablation and anomaly flag filtering",
        fontsize=12.5,
        fontweight="bold",
        color=INK,
        x=0.02,
        ha="left",
    )

    for row_idx, category in enumerate(("laptop", "smartphone")):
        label = category.title()
        ax_line, ax_bar = axes[row_idx, 0], axes[row_idx, 1]
        _style_axis(ax_line)
        _style_axis(ax_bar)

        stages = ["S1", "S2A", "S3", "S4"]
        x_line = np.arange(len(stages))
        for model in ("ridge", "rf", "lgbm"):
            vals = [
                float(lookup[(st, category, model)]["without_charger_mae_vnd" if st == "S2A" else "mae_vnd"]) / 1e6
                for st in stages
            ]
            ax_line.plot(
                x_line,
                vals,
                marker="o",
                linewidth=2.4,
                markersize=6,
                color=PALETTE[model],
                label=MODEL_NAMES[model] if row_idx == 0 else None,
            )
            if model == "lgbm":
                for xi, yi in zip(x_line, vals):
                    dy = -14 if (category == "laptop" and xi < 2) else 7
                    ax_line.annotate(
                        f"{yi:.2f}",
                        (xi, yi),
                        textcoords="offset points",
                        xytext=(0, dy),
                        ha="center",
                        fontsize=8.5,
                        fontweight="bold",
                        color=PALETTE[model],
                    )
        ax_line.margins(y=0.16)
        ax_line.set_xticks(x_line, stages)
        ax_line.set_ylabel("MAE (million VND)", color=MUTED, fontsize=9.5)
        ax_line.set_title(f"{label} | Feature ablation", color=INK, fontweight="bold", fontsize=10.5, loc="left")

        sens_stages = ["S5a (Selective)", "S5b (Drop all)"]
        x_bar = np.arange(len(sens_stages))
        width = 0.24
        for m_idx, model in enumerate(("ridge", "rf", "lgbm")):
            vals = [float(lookup[(st, category, model)]["mae_change_vs_s4_pct"]) for st in ("S5a", "S5b")]
            bars = ax_bar.bar(
                x_bar + (m_idx - 1) * width,
                vals,
                width=width,
                color=PALETTE[model],
            )
            if model == "lgbm":
                for b, v in zip(bars, vals):
                    offset_y = 3 if v >= 0 else -10
                    ax_bar.annotate(
                        f"{v:+.1f}%",
                        (b.get_x() + b.get_width() / 2, v),
                        textcoords="offset points",
                        xytext=(0, offset_y),
                        ha="center",
                        fontsize=8,
                        fontweight="bold",
                        color=PALETTE[model],
                    )
        ax_bar.margins(y=0.16)
        ax_bar.axhline(0.0, color=MUTED, linewidth=0.9)
        ax_bar.set_xticks(x_bar, sens_stages)
        ax_bar.set_ylabel("MAE change vs S4 (%)", color=MUTED, fontsize=9.5)
        ax_bar.set_title(f"{label} | Anomaly flag filtering", color=INK, fontweight="bold", fontsize=10.5, loc="left")

    handles, labels = axes[0, 0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="upper right", frameon=False, ncol=3, fontsize=9)
    out_path = figure_dir / "fig_10_3_ablation_and_sensitivity_chart.png"
    fig.savefig(out_path, dpi=DPI, facecolor="white")
    plt.close(fig)
    return out_path


def render_error_diagnostic_figures(
    table_dir: Path = DEFAULT_TABLE_DIR,
    figure_dir: Path = DEFAULT_FIGURE_DIR,
) -> list[Path]:
    """Render Figures 10.1 (actual vs predicted & residuals) and 10.2 (tier & seller MAE)."""
    figure_dir.mkdir(parents=True, exist_ok=True)
    preds = pd.read_csv(table_dir / "test_predictions.csv")
    tier_df = pd.read_csv(table_dir / "table_10_3_error_by_price_tier.csv")
    seller_df = pd.read_csv(table_dir / "table_10_4_error_by_brand_and_seller.csv")
    seller_df = seller_df[seller_df["dimension"] == "seller_name"]

    # Figure 10.1
    fig1, axes1 = plt.subplots(2, 2, figsize=(9.0, 5.7), dpi=DPI, constrained_layout=True)
    fig1.suptitle(
        "Price predictions and relative residuals",
        fontsize=13,
        fontweight="bold",
        color=INK,
        x=0.02,
        ha="left",
    )
    for row_idx, category in enumerate(("laptop", "smartphone")):
        sub_cat = preds[preds["category"] == category]
        ax_sc, ax_res = axes1[row_idx, 0], axes1[row_idx, 1]
        _style_axis(ax_sc)
        _style_axis(ax_res)
        for model in ("ridge", "rf", "lgbm"):
            sub = sub_cat[sub_cat["model"] == model]
            actual_col = "recorded_price_vnd" if "recorded_price_vnd" in sub.columns else "actual_price_vnd"
            actual_m = sub[actual_col] / 1e6
            pred_m = sub["predicted_price_vnd"] / 1e6
            pct_err = 100.0 * (pred_m - actual_m) / actual_m
            ax_sc.scatter(
                actual_m,
                pred_m,
                s=10,
                alpha=0.45,
                color=PALETTE[model],
                label=MODEL_NAMES[model] if row_idx == 0 else None,
            )
            ax_res.scatter(actual_m, np.clip(pct_err, -80, 80), s=10, alpha=0.45, color=PALETTE[model])
        lim = [1.0, 200.0]
        ax_sc.plot(lim, lim, "--", color=MUTED, linewidth=1.0)
        ax_sc.set_xscale("log")
        ax_sc.set_yscale("log")
        ax_sc.set_xlabel("Actual price (M VND)", color=MUTED, fontsize=8.5)
        ax_sc.set_ylabel("Predicted price (M VND)", color=MUTED, fontsize=8.5)
        ax_sc.set_title(f"{category.title()} | Actual vs Predicted", color=INK, fontweight="bold", fontsize=10, loc="left")

        ax_res.axhline(0.0, color=MUTED, linestyle="--", linewidth=1.0)
        ax_res.set_xscale("log")
        ax_res.set_xlabel("Actual price (M VND)", color=MUTED, fontsize=8.5)
        ax_res.set_ylabel("Relative error (%)", color=MUTED, fontsize=8.5)
        ax_res.set_title(f"{category.title()} | Relative residuals", color=INK, fontweight="bold", fontsize=10, loc="left")

    handles, labels = axes1[0, 0].get_legend_handles_labels()
    fig1.legend(handles, labels, loc="upper right", frameon=False, ncol=3, fontsize=9)
    out1 = figure_dir / "fig_10_1_residual_and_actual_vs_pred.png"
    fig1.savefig(out1, dpi=DPI, facecolor="white")
    plt.close(fig1)

    # Figure 10.2
    fig2, axes2 = plt.subplots(2, 2, figsize=(9.0, 5.7), dpi=DPI, constrained_layout=True)
    fig2.suptitle(
        "MAE by price tier and retailer",
        fontsize=13,
        fontweight="bold",
        color=INK,
        x=0.02,
        ha="left",
    )
    tier_order = ["under_10m", "10m_to_under_20m", "20m_to_35m", "over_35m"]
    tier_labels = ["<10M", "10–20M", "20–35M", ">35M"]
    for row_idx, category in enumerate(("laptop", "smartphone")):
        ax_t, ax_s = axes2[row_idx, 0], axes2[row_idx, 1]
        _style_axis(ax_t)
        _style_axis(ax_s)
        sub_t = tier_df[tier_df["category"] == category]
        x_t = np.arange(len(tier_order))
        w = 0.25
        for m_idx, model in enumerate(("ridge", "rf", "lgbm")):
            vals = []
            for seg in tier_order:
                hit = sub_t[(sub_t["model"] == model) & (sub_t["segment"] == seg)]
                vals.append(float(hit["mae_vnd"].iloc[0]) / 1e6 if not hit.empty else 0.0)
            ax_t.bar(
                x_t + (m_idx - 1) * w,
                vals,
                width=w,
                color=PALETTE[model],
                label=MODEL_NAMES[model] if row_idx == 0 else None,
            )
        ax_t.set_xticks(x_t, tier_labels)
        ax_t.set_ylabel("MAE (million VND)", color=MUTED, fontsize=8.5)
        ax_t.set_title(f"{category.title()} | By price tier", color=INK, fontweight="bold", fontsize=10, loc="left")

        sub_s = seller_df[seller_df["category"] == category]
        sellers = list(dict.fromkeys(sub_s["segment"].tolist()))
        x_s = np.arange(len(sellers))
        for m_idx, model in enumerate(("ridge", "rf", "lgbm")):
            vals = []
            for seg in sellers:
                hit = sub_s[(sub_s["model"] == model) & (sub_s["segment"] == seg)]
                vals.append(float(hit["mae_vnd"].iloc[0]) / 1e6 if not hit.empty else 0.0)
            ax_s.bar(x_s + (m_idx - 1) * w, vals, width=w, color=PALETTE[model])
        ax_s.set_xticks(x_s, sellers, rotation=15, ha="right")
        ax_s.set_ylabel("MAE (million VND)", color=MUTED, fontsize=8.5)
        ax_s.set_title(f"{category.title()} | By retailer", color=INK, fontweight="bold", fontsize=10, loc="left")

    handles, labels = axes2[0, 0].get_legend_handles_labels()
    fig2.legend(handles, labels, loc="upper right", frameon=False, ncol=3, fontsize=9)
    out2 = figure_dir / "fig_10_2_error_by_price_tier_and_seller.png"
    fig2.savefig(out2, dpi=DPI, facecolor="white")
    plt.close(fig2)
    return [out1, out2]


def render_explainability_figures(
    data_path: Path = DEFAULT_EXPLAIN_JSON,
    figure_dir: Path = DEFAULT_FIGURE_DIR,
) -> list[Path]:
    """Render Figures 10.4–10.7 from explainability_data.json."""
    figure_dir.mkdir(parents=True, exist_ok=True)
    data = json.loads(data_path.read_text(encoding="utf-8"))
    outputs: list[Path] = []

    # Figures 10.4 & 10.5 (Global SHAP)
    for summary in data["global"]:
        cat = summary["category"]
        fig_num = 4 if cat == "laptop" else 5
        features = summary["features"]
        labels = [f["label"] for f in features][::-1]
        means = [float(f["mean_abs"]) for f in features][::-1]

        fig, (ax_bee, ax_bar) = plt.subplots(
            1, 2, figsize=(9.6, 5.5), dpi=DPI, gridspec_kw={"width_ratios": [1.85, 1.0]}
        )
        fig.suptitle(
            f"Global TreeSHAP summary | {cat.title()} (n={summary['n_test']})",
            fontsize=13,
            fontweight="bold",
            color=INK,
            x=0.02,
            y=0.965,
            ha="left",
        )
        _style_axis(ax_bee)
        _style_axis(ax_bar)
        y_pos = np.arange(len(features))
        sc_mappable = None
        for idx, feat in enumerate(features[::-1]):
            pts = feat.get("points", [])
            num_x, num_y, num_c = [], [], []
            cat_x, cat_y = [], []
            for j, p in enumerate(pts):
                xv = float(p["shap"])
                off = float(p["offset"]) if p.get("offset") is not None else (-0.22 + 0.44 * (j / max(len(pts) - 1, 1)))
                yv = idx + off * 0.72
                cv = p.get("color_value", p.get("value"))
                if cv is None:
                    cat_x.append(xv)
                    cat_y.append(yv)
                else:
                    num_x.append(xv)
                    num_y.append(yv)
                    num_c.append(float(cv))
            if cat_x:
                ax_bee.scatter(cat_x, cat_y, color="#8D9EAE", s=8, alpha=0.55, edgecolors="none")
            if num_x:
                sc_mappable = ax_bee.scatter(
                    num_x, num_y, c=num_c, cmap="coolwarm", s=9, alpha=0.72, vmin=0, vmax=1, edgecolors="none"
                )
        ax_bee.axvline(0.0, color=MUTED, linewidth=0.9)
        ax_bee.set_yticks(y_pos, labels)
        ax_bee.set_xlabel("SHAP value (log1p space)", color=MUTED, fontsize=8.5)
        ax_bee.set_title("SHAP values by listing (blue=low, red=high, grey=categorical)", color=INK, fontweight="bold", fontsize=9.2, loc="left", pad=8)
        if sc_mappable is not None:
            cbar = fig.colorbar(sc_mappable, ax=ax_bee, fraction=0.03, pad=0.02)
            cbar.set_ticks([0.0, 1.0])
            cbar.set_ticklabels(["Low", "High"])
            cbar.ax.tick_params(labelsize=8, colors=MUTED)

        ax_bar.barh(y_pos, means, color=PALETTE["lgbm"], height=0.6)
        ax_bar.set_yticks(y_pos, [])
        ax_bar.set_xlabel("Mean |SHAP|", color=MUTED, fontsize=8.5)
        ax_bar.set_title("Mean absolute SHAP", color=INK, fontweight="bold", fontsize=9.5, loc="left", pad=8)

        fig.tight_layout(rect=[0.0, 0.0, 1.0, 0.91])
        out = figure_dir / f"fig_10_{fig_num}_shap_summary_{cat}.png"
        fig.savefig(out, dpi=DPI, facecolor="white", bbox_inches="tight", pad_inches=0.18)
        plt.close(fig)
        outputs.append(out)

    # Figure 10.6 (Local Grouped TreeSHAP Waterfall examples)
    locals_list = data.get("local_grouped", data["local"])
    fig_w, axes_w = plt.subplots(1, len(locals_list), figsize=(13.2, 5.4), dpi=DPI)
    if len(locals_list) == 1:
        axes_w = [axes_w]
    fig_w.suptitle(
        "Local grouped TreeSHAP explanations (CPU/GPU composite, million VND)",
        fontsize=13,
        fontweight="bold",
        color=INK,
        x=0.015,
        y=0.97,
        ha="left",
    )
    for ax, case in zip(axes_w, locals_list):
        _style_axis(ax)
        steps = case["steps"][::-1]
        y_pos = np.arange(len(steps))
        deltas = [float(s["delta_vnd"]) / 1e6 for s in steps]
        colors = ["#CE572E" if d >= 0 else "#196A9F" for d in deltas]
        bars = ax.barh(y_pos, deltas, color=colors, height=0.58)
        ax.axvline(0.0, color=MUTED, linewidth=0.9)
        ax.set_yticks(y_pos, [s["label"] for s in steps], fontsize=8.3)
        ax.set_xlabel("Contribution (million VND)", color=MUTED, fontsize=8.8)
        actual_m = f"{float(case['actual_vnd']) / 1e6:.1f}".replace(".", ",")
        base_m = f"{float(case['baseline_vnd']) / 1e6:.1f}".replace(".", ",")
        pred_m = f"{float(case['predicted_vnd']) / 1e6:.1f}".replace(".", ",")
        short_name = str(case.get("name", ""))
        if len(short_name) > 26:
            short_name = short_name[:24].rstrip() + "…"
        ax.set_title(
            f"{case['tier']} ({case['category'].title()})\n{short_name}\nThực tế {actual_m}M | Nền {base_m}M → Dự báo {pred_m}M",
            color=INK,
            fontweight="bold",
            fontsize=8.4,
            loc="left",
            pad=8,
        )
        lo = min(0.0, min(deltas))
        hi = max(0.0, max(deltas))
        span = max(hi - lo, 1.0)
        left_pad = span * 0.52 if lo < 0 else span * 0.08
        right_pad = span * 0.42 if hi > 0 else span * 0.12
        ax.set_xlim(lo - left_pad, hi + right_pad)
        for b, d in zip(bars, deltas):
            ha = "left" if d >= 0 else "right"
            dx = span * 0.04 if d >= 0 else -span * 0.04
            lbl = f"{d:+.2f}M".replace(".", ",")
            ax.text(
                d + dx,
                b.get_y() + b.get_height() / 2,
                lbl,
                va="center",
                ha=ha,
                fontsize=7.9,
                fontweight="bold",
                color=INK,
            )
    fig_w.tight_layout(rect=[0.0, 0.0, 1.0, 0.90], w_pad=2.4)
    out6 = figure_dir / "fig_10_6_shap_waterfall_examples.png"
    fig_w.savefig(out6, dpi=DPI, facecolor="white", bbox_inches="tight", pad_inches=0.18)
    plt.close(fig_w)
    outputs.append(out6)

    # Figure 10.7 (Monotonicity sweeps)
    sweeps = data["sweeps"]
    fig_m, axes_m = plt.subplots(2, 2, figsize=(9.0, 5.4), dpi=DPI, constrained_layout=True)
    fig_m.suptitle("Monotonicity sanity check (RAM & Storage)", fontsize=12.5, fontweight="bold", color=INK, x=0.02, ha="left")
    for idx, (ax, sw) in enumerate(zip(axes_m.flat, sweeps)):
        _style_axis(ax)
        grid = sw["grid"]
        for m in sw["models"]:
            mk = m["model"]
            ys = [float(v) / 1e6 for v in m["predictions_vnd"]]
            ax.plot(grid, ys, marker="o", linewidth=2.0, color=PALETTE[mk], label=MODEL_NAMES[mk] if idx == 0 else None)
        ax.set_xlabel(sw["field"], color=MUTED, fontsize=8.5)
        ax.set_ylabel("Predicted price (M VND)", color=MUTED, fontsize=8.5)
        ax.set_title(f"{sw['category'].title()} | {sw['field']}", color=INK, fontweight="bold", fontsize=9.5, loc="left")
    handles, labels = axes_m[0, 0].get_legend_handles_labels()
    fig_m.legend(handles, labels, loc="upper right", frameon=False, ncol=3, fontsize=9)
    out7 = figure_dir / "fig_10_7_monotonicity_sanity_check.png"
    fig_m.savefig(out7, dpi=DPI, facecolor="white")
    plt.close(fig_m)
    outputs.append(out7)
    return outputs


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--group",
        choices=("all", "ablation", "diagnostics", "explainability"),
        default="all",
    )
    parser.add_argument("--table-dir", type=Path, default=DEFAULT_TABLE_DIR)
    parser.add_argument("--figure-dir", type=Path, default=DEFAULT_FIGURE_DIR)
    parser.add_argument("--explain-json", type=Path, default=DEFAULT_EXPLAIN_JSON)
    args = parser.parse_args(argv)

    created: list[Path] = []
    if args.group in ("all", "diagnostics"):
        created.extend(render_error_diagnostic_figures(args.table_dir, args.figure_dir))
    if args.group in ("all", "ablation"):
        created.append(render_ablation_figure(args.table_dir, args.figure_dir))
    if args.group in ("all", "explainability"):
        created.extend(render_explainability_figures(args.explain_json, args.figure_dir))

    for path in created:
        print(path)


if __name__ == "__main__":
    main()
