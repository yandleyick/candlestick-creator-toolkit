"""Upgrade an existing FMHY launcher while keeping the old applications intact."""
import argparse
import datetime
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

from install_windows import LOCK, REPO


def read(path):
    return json.loads(path.read_text(encoding='utf-8-sig'))


def write(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def catalog_files(root, pending, release, lock, paths):
    catalog = read(root / 'catalog.json')
    packages = {item['slug']: item for item in lock['packages']}
    if {item['slug'] for item in catalog['selected']} != packages.keys():
        raise ValueError('Unexpected catalog. Use a standalone install for a different package set.')
    for row in catalog['selected']:
        k = row['slug']
        package = packages[k]
        first = next(iter(package['commands']), None)
        row.update(version=package['version'], url=package['source'],
                   checksum=package['checksum_status'], status='Unpacked',
                   path=paths[first] if first else str(release / k),
                   verification='Package hash checked. See the release folder for the exact file list.')
    catalog['stats']['date'] = lock['recorded_on']
    catalog['stats']['disk_bytes_before_reports'] = sum(
        p.stat().st_size for p in release.rglob('*') if p.is_file())
    for key in ('checks_passed', 'help_responses'):
        catalog['stats'].pop(key, None)
    write(pending / 'catalog.json', catalog)
    html = (root / 'Start Here.html').read_text(encoding='utf-8')
    marker = '<script id="catalog-data" type="application/json">'
    start = html.index(marker) + len(marker)
    end = html.index('</script>', start)
    html = html[:start] + json.dumps(catalog, ensure_ascii=False).replace('<', r'\u003c') + html[end:]
    date = datetime.date.fromisoformat(lock['recorded_on']).strftime('%d %b %Y').upper()
    html = html.replace('20 OCT 2026', date).replace('new tools', 'portable tools').replace('including downloads', 'in current release')
    (pending / 'Start Here.html').write_text(html, encoding='utf-8')
    note = (f"Candlestick Creator Toolkit | {lock['recorded_on']}\n\n"
            f"Active release: {release}\n"
            "Run toolkit.ps1 list for the current command paths. Open Launch for applications.\n"
            "The file packages.json in the active release records the current downloads and hashes.\n"
            "Older files under evidence describe the original install. The current map is evidence/tool-paths.json.\n"
            "Previous applications are retained. To roll back, copy the files under previous back into this folder.\n")
    (pending / 'READ ME.txt').write_text(note, encoding='utf-8')


def activate(root, release, lock):
    old = read(root / 'evidence/tool-paths.json')
    fresh = read(release.parent.parent / 'evidence/tool-paths.json')
    fresh.update({k: v for k, v in old.items() if k not in fresh})
    previous, pending = release / 'previous', release / 'pending'
    previous.mkdir()
    (pending / 'evidence').mkdir(parents=True)
    (pending / 'Launch').mkdir()
    mapping = pending / 'evidence/tool-paths.json'
    write(mapping, fresh)
    catalog_files(root, pending, release, lock, fresh)
    launcher = (root / 'toolkit.ps1').read_text(encoding='utf-8-sig')
    if 'tool-paths.json' not in launcher:
        raise ValueError('Unrecognized toolkit.ps1')
    launcher = launcher.replace("Join-Path $toolkitRoot 'apps\\dotnet-core'",
                                "Split-Path -Parent $toolPaths['dotnet']")
    (pending / 'toolkit.ps1').write_text(launcher, encoding='utf-8')
    powershell = shutil.which('pwsh.exe') or (Path(os.environ['SystemRoot']) /
                                             'System32/WindowsPowerShell/v1.0/powershell.exe')
    subprocess.run([powershell, '-NoProfile', '-NonInteractive', '-File',
                    REPO / 'scripts/windows_shortcuts.ps1', '-Mapping', mapping,
                    '-Destination', pending / 'Launch'], check=True)
    files = [f for f in pending.rglob('*') if f.is_file() and f != mapping] + [mapping]
    applied = []
    try:
        for f in files:
            rel = f.relative_to(pending)
            target, backup = root / rel, previous / rel
            target.parent.mkdir(exist_ok=True)
            if target.exists():
                backup.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(target, backup)
            f.replace(target)
            applied.append(rel)
    except BaseException:
        for rel in reversed(applied):
            if (previous / rel).is_file():
                shutil.copy2(previous / rel, root / rel)
            else:
                (root / rel).unlink()
        raise
    print('Updated launcher, catalog and shortcuts. Backup:', previous)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, required=True)
    p.add_argument('--cache', type=Path)
    p.add_argument('--offline', action='store_true')
    p.add_argument('--models', action='store_true')
    a = p.parse_args()
    root = a.root.resolve()
    current = read(root / 'evidence/tool-paths.json')
    if not all((root / f).is_file() for f in ('toolkit.ps1', 'catalog.json', 'Start Here.html')):
        p.error('Expected an existing FMHY toolkit. For a new copy use install_windows.py.')
    lock = read(LOCK)
    existing = Path(current['ffmpeg']).parents[3] / 'packages.json'
    if existing.is_file() and read(existing) == lock and (not a.models or (existing.parent / 'models').is_dir()) and all(
            Path(current.get(key, '')).is_file() for r in lock['packages'] for key in r['commands']):
        print('This release is already active.')
        return
    builds = root / 'releases'
    builds.mkdir(exist_ok=True)
    bundle = Path(tempfile.mkdtemp(prefix='kit-', dir=builds))
    cmd = [sys.executable, REPO / 'scripts/install_windows.py', '--root', bundle]
    if a.cache:
        cmd += ['--cache', a.cache.resolve()]
    if a.offline:
        cmd.append('--offline')
    if a.models:
        cmd.append('--models')
    subprocess.run(cmd, check=True)
    release, = (bundle / 'releases').iterdir()
    activate(root, release, lock)


if __name__ == '__main__':
    main()
