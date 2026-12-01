"""Make generated PyVis reports self-contained when embedded as iframe srcdoc."""

from pathlib import Path
import hashlib

from bs4 import BeautifulSoup
import pyvis


ASSETS = {
    'lib/bindings/utils.js': 'bindings/utils.js',
    'https://cdnjs.cloudflare.com/ajax/libs/vis-network/9.1.2/dist/vis-network.min.js': 'vis-9.1.2/vis-network.min.js',
    'https://cdnjs.cloudflare.com/ajax/libs/vis-network/9.1.2/dist/dist/vis-network.min.css': 'vis-9.1.2/vis-network.css',
}


def graph_asset_signature():
    """Content hashes invalidate HTML caches when the installed pinned assets change."""
    assets_dir = Path(pyvis.__file__).parent / 'lib'
    return tuple((name, hashlib.sha256((assets_dir / name).read_bytes()).hexdigest())
                 for name in sorted(set(ASSETS.values())))


def inline_graph_assets(html_doc):
    """Use the pinned assets shipped by PyVis; never fetch a URL while rendering."""
    soup = BeautifulSoup(html_doc, 'html.parser')
    assets_dir = Path(pyvis.__file__).parent / 'lib'
    for tag in soup.select('script[src], link[href]'):
        url = tag.get('src') or tag.get('href')
        if url in ASSETS:
            replacement = soup.new_tag('script' if tag.name == 'script' else 'style')
            replacement.string = (assets_dir / ASSETS[url]).read_text(encoding='utf-8')
            tag.replace_with(replacement)
        elif url.startswith('https://cdn.jsdelivr.net/npm/bootstrap@5.0.0-beta3/'):
            # Reports without menus do not use Bootstrap JS; graph styles are inline.
            tag.decompose()
    if soup.select('script[src], link[href]'):
        raise ValueError('Graph chứa asset ngoài danh sách phiên bản hỗ trợ.')
    return str(soup)
