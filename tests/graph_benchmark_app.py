"""Test-only wrapper around the real six-tab app; never a deployment entry point."""

from pathlib import Path
import os
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / 'src/evaluation_demo')]

import streamlit as st
import app
import market_tab
from src.evaluation_demo import market_graph_view as graph

# Reproduce the pre-fix boundary for the graph-off filter comparison without
# editing production source. This switch exists only in this test entry point.
if os.environ.get('GRAPH_BENCH_DISABLE_FRAGMENT') == '1':
    market_tab.render_market_graph = graph.render_market_graph.__wrapped__

app.main()
st.session_state['benchmark_full_runs'] = st.session_state.get('benchmark_full_runs', 0) + 1
st.text(f'benchmark-full-runs={st.session_state["benchmark_full_runs"]}')
if st.button('Clear Graph caches (benchmark only)'):
    # Only use with Graph off. V2/app caches remain warm: cold below refers
    # specifically to graph evidence/payload/template caches, not app startup.
    graph.cached_evidence.clear()
    graph.cached_payload.clear()
    graph.cached_template.clear()
