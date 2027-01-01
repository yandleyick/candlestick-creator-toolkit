"""Install the locked x64 portable builds side by side. Requires Python 3.11+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile
from urllib.request import Request, urlopen
import zipfile

import tool_list
from windows_shortcuts import shortcuts

REPO = Path(__file__).resolve().parents[1]
LOCK = REPO / 'catalog' / 'fmhy-package-lock.json'


def verify(path, record):
    if path.stat().st_size != record['size_bytes']:
        raise ValueError(f'Unexpected size for {path.name}')
    for algorithm, expected in [('sha256', record['sha256']), ('sha512', record.get('expected_sha512'))]:
        if expected:
            with path.open('rb') as stream:
                actual = hashlib.file_digest(stream, algorithm).hexdigest()
            if actual != expected:
                raise ValueError(f'{algorithm} mismatch for {path.name}')


def acquire(record, cache, offline):
    path = cache / record['filename']
    if path.parent != cache or not record['url'].startswith('https://'):
        raise ValueError('Invalid package location')
    if not path.exists():
        if offline:
            raise FileNotFoundError(path)
        request = Request(record['url'], headers={'User-Agent': 'Candlestick-Toolkit/1.0'})
        with tempfile.TemporaryDirectory(dir=cache) as tmp:
            partial = Path(tmp) / path.name
            with urlopen(request, timeout=120) as response, partial.open('xb') as out:
                if not response.geturl().startswith('https://'):
                    raise ValueError('Unexpected download redirect')
                shutil.copyfileobj(response, out)
            verify(partial, record)
            partial.rename(path)
    else:
        verify(path, record)
    return path


def vulkan_files(bundle, cache, offline):
    """Keep only the ten required model files from the upstream distribution."""
    folder = cache / 'ncnn'
    folder.mkdir(exist_ok=True)
    files = []
    missing = []
    for item in bundle['files']:
        target = folder / item['filename']
        if target.parent != folder:
            raise ValueError('Invalid model path')
        if target.exists():
            verify(target, item)
        else:
            missing.append((target, item))
        files.append(target)
    if missing:
        if offline:
            raise FileNotFoundError(missing[0][0])
        with tempfile.TemporaryDirectory(dir=cache) as temp:
            with zipfile.ZipFile(acquire(bundle, Path(temp), False)) as z:
                for target, item in missing:
                    partial = Path(temp) / target.name
                    with z.open('models/' + target.name) as src, partial.open('xb') as out:
                        shutil.copyfileobj(src, out)
                    verify(partial, item)
                    partial.replace(target)
    return files


def unpack(record, archive, folder, paths):
    folder.mkdir()
    if archive.suffix == '.exe':
        target, = record['commands'].values()
        shutil.copyfile(archive, folder / target)
    elif archive.suffix == '.zip':
        with zipfile.ZipFile(archive) as z:
            z.extractall(folder)
    elif archive.name.endswith('.tar.xz') and record['slug'] == 'gifski':
        # The publisher ships multiple platforms together. Copy just the CLI.
        dest = folder / 'win' / 'gifski.exe'
        dest.parent.mkdir()
        with tarfile.open(archive, 'r:xz') as tar:
            member = tar.getmember('win/gifski.exe')
            if not member.isfile() or member.size > 100 * 1024 * 1024:
                raise ValueError('Unexpected Gifski archive')
            with tar.extractfile(member) as src, dest.open('xb') as out:
                shutil.copyfileobj(src, out)
    elif archive.name.endswith('.tar.gz'):
        # Only regular files and directories are needed in these Windows archives.
        with tarfile.open(archive, 'r:gz') as tar:
            for entry in tar:
                target = (folder / entry.name).resolve()
                if not target.is_relative_to(folder.resolve()) or ':' in entry.name:
                    raise ValueError('Invalid archive path')
                if entry.isdir():
                    target.mkdir(parents=True, exist_ok=True)
                elif entry.isfile():
                    target.parent.mkdir(parents=True, exist_ok=True)
                    with tar.extractfile(entry) as src, target.open('xb') as out:
                        shutil.copyfileobj(src, out)
                else:
                    raise ValueError('Unexpected link in download')
    elif archive.suffix == '.7z':
        # PeaZip is the first verified ZIP in the lock.
        subprocess.run([paths['7z'], 'x', archive, '-o' + str(folder), '-y', '-bso0'], check=True)
    else:
        raise ValueError(f'Unsupported archive {archive.name}')
    if record.get('marker'):
        marker = folder / record['marker']
        if record['slug'] == 'blender':
            marker.mkdir(exist_ok=True)
        else:
            marker.touch(exist_ok=True)
    if record['slug'] == 'exiftool':
        exe = folder / record['commands']['exiftool']
        shutil.copyfile(exe.with_name('exiftool(-k).exe'), exe)
    if record['slug'] == 'vscode':
        (folder / 'data').mkdir(exist_ok=True)
    for name, relative in record['commands'].items():
        binary = folder / relative
        with binary.open('rb') as stream:
            if stream.read(2) != b'MZ':
                raise ValueError(f'Invalid executable {binary}')
        paths[name] = str(binary)


def smoke_test(paths, versions, folder):
    def output(name, *args):
        return subprocess.run([paths[name], *args], check=True, capture_output=True,
                              timeout=60, text=True, errors='replace').stdout

    dotnet = output('dotnet', '--list-runtimes')
    for slug, framework in [('dotnet-core', 'Microsoft.NETCore.App'),
                            ('dotnet-desktop', 'Microsoft.WindowsDesktop.App')]:
        if f'{framework} {versions[slug]} ' not in dotnet:
            raise RuntimeError(f'Missing {framework}')
    if 'capframex' in paths:
        config = Path(paths['capframex']).with_suffix('.runtimeconfig.json')
        for runtime in json.loads(config.read_text(encoding='utf-8-sig'))['runtimeOptions']['frameworks']:
            line = '.'.join(runtime['version'].split('.')[:2])
            if f"{runtime['name']} {line}." not in dotnet:
                raise RuntimeError(f"CapFrameX needs {runtime['name']} {line}")
    for name, args in [('oxipng', ['--version']), ('gifski', ['--version']),
                       ('handbrake', ['--version']), ('mkvmerge', ['--version']),
                       ('pandoc', ['--version']), ('typst', ['--version']),
                       ('sqlite3', ['--version']), ('duckdb', ['--version']),
                       ('ruff', ['--version']), ('resvg', ['--version']),
                       ('rg', ['--version']), ('git', ['--version']), ('node', ['--version'])]:
        if name in paths:
            output(name, *args)
    for tool in ('ffmpeg', 'ffprobe'):
        if not output(tool, '-version').startswith(f"{tool} version {versions['ffmpeg']}-"):
            raise RuntimeError(f'Unexpected {tool} build')
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        clip = Path(tmp) / 'test.mp4'
        output('ffmpeg', '-nostdin', '-v', 'error', '-f', 'lavfi', '-i',
               'testsrc2=s=320x180:r=30', '-t', '1', '-c:v', 'libx264', '-threads', '2', clip)
        frames = output('ffprobe', '-v', 'error', '-count_frames', '-show_entries',
                        'stream=nb_read_frames', '-of', 'csv=p=0', clip)
        if frames.strip() != '30':
            raise RuntimeError('FFmpeg round trip failed')
        if 'mkvmerge' in paths:
            mkv = Path(tmp) / 'remux.mkv'
            output('mkvmerge', '-o', mkv, clip)
            info = json.loads(output('mkvmerge', '-J', mkv))
            if not any(track['type'] == 'video' for track in info['tracks']):
                raise RuntimeError('MKVToolNix round trip failed')


def publish(root, folder, paths, lock, standalone=True):
    evidence = root / 'evidence'
    evidence.mkdir(exist_ok=True)
    mapping = evidence / 'tool-paths.json'
    merged = {}
    if mapping.exists():
        merged = json.loads(mapping.read_text(encoding='utf-8-sig'))
        shutil.copyfile(mapping, folder / 'previous-tool-paths.json')
    merged.update(paths)
    html = tool_list.page(lock, merged)
    start = folder / 'Start Here.html'
    start.write_text(html, encoding='utf-8')
    (folder / 'packages.json').write_text(json.dumps(lock, indent=2), encoding='utf-8')
    pending = folder / 'pending.json'
    pending.write_text(json.dumps(merged, indent=2), encoding='utf-8')
    if standalone:
        shortcuts(pending, root / 'Launch')
    # The launcher sees either the previous complete map or the new complete map.
    pending.replace(mapping)
    if not (root / 'toolkit.ps1').exists():
        launch = folder / 'start.pending'
        shutil.copyfile(start, launch)
        launch.replace(root / 'Start Here.html')
    print(f'Active tools: {mapping}')


def install_tripo(folder, paths, cache, offline):
    """Optional npm tool. Use the pinned private Node and disable lifecycle scripts."""
    node = Path(paths['node'])
    npm = node.parent / 'node_modules/npm/bin/npm-cli.js'
    base = folder / 'tripo'
    base.mkdir()
    for name in ('package.json', 'package-lock.json'):
        shutil.copyfile(REPO / 'optional/tripo' / name, base / name)
    args = [node, npm, 'ci', '--ignore-scripts', '--no-fund', '--no-audit',
            '--no-update-notifier', '--cache', cache / 'npm']
    if offline:
        args.append('--offline')
    subprocess.run(args, cwd=base, check=True, timeout=180)
    cli = base / 'node_modules/tripo-cli/dist/cli.js'
    expected = json.loads((base / 'package.json').read_text())['dependencies']['tripo-cli']
    version = subprocess.check_output([node, cli, '--version'], text=True, timeout=30).strip()
    if version != expected:
        raise ValueError('Unexpected Tripo CLI build')
    paths['tripo'] = str(cli)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--root', type=Path, default=REPO / 'apps')
    p.add_argument('--cache', type=Path, help='Directory of verified or downloadable archives')
    p.add_argument('--stage', action='store_true', help=argparse.SUPPRESS)
    p.add_argument('--offline', action='store_true', help='Use only cached downloads')
    p.add_argument('--models', action='store_true', help='Include the optional Real-ESRGAN files')
    p.add_argument('--tripo', action='store_true', help='Install the optional Tripo CLI from its npm lock')
    a = p.parse_args()
    if os.name != 'nt':
        p.error('These binaries require 64-bit Windows')
    lock = json.loads(LOCK.read_text(encoding='utf-8'))
    root = a.root.resolve()
    cache = a.cache.resolve() if a.cache else root / 'downloads' / lock['recorded_on']
    cache.mkdir(parents=True, exist_ok=True)
    packages = lock['packages']
    sources, weights = {}, {}
    for row in packages:
        print('Checking', row['filename'], flush=True)
        sources[row['slug']] = acquire(row, cache, a.offline)
        if 'model_bundle' in row:
            weights[row['slug']] = vulkan_files(row['model_bundle'], cache, a.offline)
    models = []
    if a.models:
        for entry in json.loads((REPO / 'catalog/restoration-downloads.json').read_text()):
            models.append(acquire(dict(filename=entry['Name'], size_bytes=entry['Bytes'],
                                       sha256=entry['SHA256'], url=entry['Source']), cache, a.offline))
    releases = root / 'releases'
    releases.mkdir(parents=True, exist_ok=True)
    folder = Path(tempfile.mkdtemp(prefix=lock['recorded_on'] + '-', dir=releases))
    paths = {}
    versions = {r['slug']: r['version'] for r in packages}
    print(f'Installing to {folder}', flush=True)
    for row in packages:
        k = row['slug']
        print('Extracting', k, flush=True)
        unpack(row, sources[k], folder / k, paths)
        if k in weights:
            directory = Path(paths[next(iter(row['commands']))]).parent / 'models'
            directory.mkdir(exist_ok=True)
            for src in weights[k]:
                shutil.copyfile(src, directory / src.name)
    desktop = Path('shared/Microsoft.WindowsDesktop.App')
    shutil.copytree(folder / 'dotnet-desktop' / desktop, folder / 'dotnet-core' / desktop)
    if models:
        (folder / 'models').mkdir()
        for src in models:
            shutil.copyfile(src, folder / 'models' / src.name)
    smoke_test(paths, versions, folder)
    if a.tripo:
        install_tripo(folder, paths, cache, a.offline)
    publish(root, folder, paths, lock, not a.stage)


if __name__ == '__main__':
    main()
