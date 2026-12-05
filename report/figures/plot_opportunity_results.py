"""Rebuild figure 6.2 from the current pipeline, with editable SVG text.

Run from the repository root:
MPLCONFIGDIR=/tmp/graph-plot .venv/bin/python report/figures/plot_opportunity_results.py
"""

import hashlib
import json
import sys
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from src.market_graph.market_exports import file_hash, read_jsonl
from src.market_graph.market_opportunities import evidence_profiles, market_profiles, context_opportunities


def main():
    work, processed = ROOT / 'data/market_graph', ROOT / 'data/processed'
    paths = {
        **{f'market/{name}': work / name for name in (
            'canonical_products_segmented.csv', 'canonical_listings.jsonl',
            'laptop_benchmarks.jsonl', 'smartphone_benchmarks.jsonl')},
        **{f'processed/{name}': processed / name for name in (
            'products_cleaned.jsonl', 'products_processed.jsonl', 'listing_id_crosswalk.csv')},
    }
    hashes = {key: file_hash(path) for key, path in paths.items()}
    snapshot = hashlib.sha256(json.dumps(hashes, sort_keys=True).encode()).hexdigest()[:20]
    reference = json.loads((ROOT / 'report/analysis/chapter6_checks.json').read_text())
    if snapshot != reference['snapshot_id']:
        raise ValueError('Snapshot differs from the evidence record; recheck chapter 6 first.')
    products = pd.read_csv(work / 'canonical_products_segmented.csv')
    profiles = evidence_profiles(
        read_jsonl(work / 'canonical_listings.jsonl'),
        read_jsonl(processed / 'products_cleaned.jsonl'),
        read_jsonl(processed / 'products_processed.jsonl'),
        pd.read_csv(processed / 'listing_id_crosswalk.csv', dtype=str, keep_default_na=False),
        read_jsonl(work / 'laptop_benchmarks.jsonl') + read_jsonl(work / 'smartphone_benchmarks.jsonl'),
    )
    markets = market_profiles(products, profiles, snapshot_id=snapshot)
    opportunities = context_opportunities(markets, products, profiles, audience='retailer', target_retailer='Viettel')
    gaps = opportunities.loc[opportunities.opportunity_type.eq('gap') & opportunities.is_actionable_gap]
    data = markets.loc[markets.category.eq('laptop')].copy()
    data['actionable_gap'] = data.community_id.isin(gaps.community_id)
    data['display_group'] = [
        'missing' if status != 'ready' else 'gap' if gap else 'hot' if hot else 'other'
        for status, gap, hot in zip(data.hot_status, data.actionable_gap, data.is_hot)
    ]
    data['snapshot_id'] = snapshot
    assert data.display_group.eq('missing').sum() == 8
    assert data.display_group.eq('gap').sum() == 3
    with plt.rc_context({'font.family': 'DejaVu Sans', 'font.size': 11,
                         'svg.fonttype': 'none', 'pdf.fonttype': 42}):
        fig, ax = plt.subplots(figsize=(7.2, 3.1), layout='constrained')
        for group, label, color, marker in (
            ('other', 'Khác', '#677983', 'o'),
            ('hot', 'Nổi bật', '#176998', 's'),
            ('gap', 'Khoảng trống', '#ba461f', 'D'),
        ):
            rows = data.loc[data.display_group.eq(group)]
            ax.scatter(rows.model_count, rows.hot_score, s=rows.retailer_count * 18,
                       c=color, marker=marker, alpha=.95, linewidths=.6,
                       edgecolors='white', label=label, zorder=3)
        ax.axhline(75, color='#47545b', linestyle=(0, (4, 3)), linewidth=.9)
        ax.text(346, 76.5, 'Ngưỡng 75', ha='right', va='bottom', fontsize=10, color='#47545b')
        labels = {
            'laptop_niche_<10M': ('Ngách <10 triệu', (7, 4)),
            'laptop_c3': ('14–43 triệu\nASUS, Lenovo', (8, -14)),
            'laptop_c10': ('23–198 triệu\nApple, MSI', (3, -3)),
        }
        for row in data.loc[data.display_group.eq('gap')].itertuples():
            label, offset = labels[row.community_id]
            alignment = {'ha': 'right', 'va': 'top'} if row.community_id == 'laptop_c10' else {}
            ax.annotate(label, (row.model_count, row.hot_score), xytext=offset,
                        textcoords='offset points', fontsize=10.5, color='#8b351a',
                        zorder=4, **alignment)
        ax.set(xlabel='Số dòng máy trong phân khúc', ylabel='Phân vị mức quan tâm (0–100)',
               xlim=(0, 350), ylim=(0, 112), yticks=range(0, 101, 20))
        ax.tick_params(labelsize=10.5)
        ax.grid(axis='y', color='#d4dde2', linewidth=.6)
        ax.spines[['top', 'right']].set_visible(False)
        ax.legend(loc='upper center', bbox_to_anchor=(.5, 1.17), ncol=3, frameon=False,
                  fontsize=11, handletextpad=.45, columnspacing=1.6)
        output = Path(__file__).resolve().parent / '06_ket_qua_co_hoi_viettel_laptop'
        fig.savefig(output.with_suffix('.pdf'), metadata={'Title': 'Cơ hội Viettel/laptop', 'Subject': f'Snapshot {snapshot}'})
        fig.savefig(output.with_suffix('.svg'), metadata={'Title': 'Cơ hội Viettel/laptop', 'Description': f'Snapshot {snapshot}; 19/27 ready; 8 missing not plotted.'})
        plt.close(fig)
    assert hashes == {key: file_hash(path) for key, path in paths.items()}
    data.to_csv(ROOT / 'report/analysis/chapter6_figure_markets.csv', index=False)
    print(f'Snapshot {snapshot}: 19/27 markets plotted; 8 missing; 3 actionable gaps.')


if __name__ == '__main__':
    main()
