"""Read-only, standalone Graph Python benchmark; excludes the app and browser."""

import argparse
import cProfile
import io
import json
from pathlib import Path
import platform
import pstats
import time

import networkx
import pandas
import streamlit

from src.evaluation_demo.market_decision_data import (
    input_signature, load_snapshot, analyze_snapshot, market_view,
)
from src.evaluation_demo.market_graph_data import POLICY_VERSION, build_graph_payload
from src.evaluation_demo.market_graph_view import (
    graph_signature, cached_evidence, cached_payload, cached_template, graph_html, WORK_DIR,
)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=Path('/tmp/graph-python-benchmark'))
    parser.add_argument('--target', default='Viettel')
    parser.add_argument('--category', choices=['laptop', 'smartphone'], default='laptop')
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=True)
    signature = input_signature()
    snapshot = load_snapshot(signature)
    analysis = analyze_snapshot(signature, args.target, args.category)
    view = market_view(analysis, snapshot.coverage, args.target)
    selected = view.opportunities.iloc[0].market_id if not view.opportunities.empty else None
    cases = [(30, 'Priority Opportunity', True), (75, 'Market Gap', False),
             (100, 'Market Overview', False), (180, 'Market Overview', False)]
    results = []
    for cap, mode, focus in cases:
        for kind, count in [('cold', 3), ('warm', 10)]:
            for iteration in range(count):
                if kind == 'cold':
                    cached_evidence.clear()
                    cached_payload.clear()
                    cached_template.clear()
                started = last = time.perf_counter()
                stages = {}

                def mark(name):
                    nonlocal last
                    now = time.perf_counter()
                    stages[name] = (now - last) * 1000
                    last = now

                listing_hash = snapshot.inputs['market/canonical_listings.jsonl']
                sig = graph_signature(WORK_DIR, args.category, listing_hash)
                mark('signature_ms')
                evidence = cached_evidence(sig, snapshot.segmented, args.category, listing_hash)
                mark('evidence_ms')
                payload = cached_payload((sig, POLICY_VERSION), snapshot, analysis, view, evidence,
                                         args.target, args.category, selected, mode, focus, cap)
                mark('payload_ms')
                html = graph_html(payload)
                mark('html_ms')
                results.append(dict(kind=kind, iteration=iteration, cap=cap, mode=mode,
                                    products=payload['sampling']['visible_products'],
                                    total_ms=(last-started)*1000, html_bytes=len(html.encode()), **stages))
            print(f'{mode}: cap {cap}, {kind} complete', flush=True)
    metadata = dict(snapshot=snapshot.snapshot_id, provenance=evidence['hashes'],
                    target=args.target, category=args.category, selected_id=selected,
                    versions=dict(python=platform.python_version(), streamlit=streamlit.__version__,
                                  networkx=networkx.__version__, pandas=pandas.__version__),
                    scope='Graph Python branch only; V2 already loaded; bare-mode Streamlit memory cache; '
                          'excludes app rerun, transport and browser layout', runs=results)
    (args.output/'component-benchmark.json').write_text(json.dumps(metadata, indent=2), encoding='utf-8')
    profile = cProfile.Profile()
    profile.runcall(build_graph_payload, snapshot, analysis, view, evidence, target=args.target,
                    category=args.category, selected_id=selected, mode='Market Overview', focus=False, cap=180)
    stream = io.StringIO()
    pstats.Stats(profile, stream=stream).sort_stats('cumulative').print_stats(25)
    (args.output/'profile.txt').write_text(stream.getvalue(), encoding='utf-8')


if __name__ == '__main__':
    main()
