"""The PyVis iframe must work from srcdoc without localhost asset fallbacks/CDNs."""

from pathlib import Path

from bs4 import BeautifulSoup
import pytest


@pytest.mark.parametrize('category', ['laptop', 'smartphone'])
def test_embedded_graph_inlines_local_versioned_assets_without_changing_artifact(category):
    from src.evaluation_demo.market_graph_embed import inline_graph_assets

    path = Path(__file__).resolve().parents[1] / 'data/market_graph/reports' / f'bipartite_market_graph_{category}.html'
    original = path.read_text()
    embedded = inline_graph_assets(original)
    soup = BeautifulSoup(embedded, 'html.parser')
    assert not soup.select('script[src], link[href]')
    assert 'vis-network' in embedded and 'function neighbourhoodHighlight' in embedded
    assert 'nodes = new vis.DataSet' in embedded and 'new vis.Network' in embedded
    assert path.read_text() == original


def test_unknown_asset_is_rejected_instead_of_fetching_a_url():
    from src.evaluation_demo.market_graph_embed import inline_graph_assets
    with pytest.raises(ValueError, match='asset'):
        inline_graph_assets('<script src="https://example.invalid/other.js"></script>')
