"""Assemble HEAD plus the explicit PR file list without changing the Git index."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile


ROOT = Path(__file__).resolve().parents[1]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--manifest', type=Path, default=ROOT / 'tests/fixtures/market_demo_candidate_files.json')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    destination = args.output.resolve()
    if destination == ROOT or ROOT in destination.parents:
        parser.error('Use a separate temporary directory outside the working tree.')
    if destination.exists() and any(destination.iterdir()):
        parser.error('Output must be empty; existing files are never deleted.')
    manifest = json.loads(args.manifest.read_text())
    paths = manifest['files']
    for name in paths:
        path = Path(name)
        if path.is_absolute() or '..' in path.parts or path.parts[0] in {'.codex', '.dsh', '.git', 'tmp'}:
            parser.error(f'Path outside PR scope: {name}')
        if not (ROOT / path).is_file() or (ROOT / path).is_symlink():
            parser.error(f'Missing file or source symlink: {name}')
    destination.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='demo-archive-') as temporary:
        archive = Path(temporary) / 'head.tar'
        subprocess.run(['git', 'archive', 'HEAD', '-o', str(archive)], cwd=ROOT, check=True)
        with tarfile.open(archive) as contents:
            contents.extractall(destination, filter='data')
    for name in paths:
        target = destination / name
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(ROOT / name, target)
    # Data and fitted model artifacts are committed by the project; no source
    # directory is linked back to the working tree to hide a missing PR module.
    evidence = {
        'head': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
        'files': {name: hashlib.sha256((destination / name).read_bytes()).hexdigest() for name in paths},
        'source_symlinks': [str(p.relative_to(destination)) for p in (destination / 'src').rglob('*') if p.is_symlink()],
    }
    if evidence['source_symlinks']:
        raise ValueError('Candidate source must not depend on working-tree symlinks.')
    (destination / 'candidate-evidence.json').write_text(json.dumps(evidence, indent=2))
    print(f'Prepared {len(paths)} explicit PR files over HEAD in {destination}')


if __name__ == '__main__':
    main()
