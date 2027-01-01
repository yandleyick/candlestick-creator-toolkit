"""Build a personal Windows x64 offline ZIP from the pinned release files."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import tarfile
import tempfile
import zipfile

from install_windows import REPO, LOCK, acquire, install_tripo, unpack, vulkan_files


def read(file):
    return json.loads(file.read_text(encoding='utf-8'))


def sha256(file):
    with file.open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()


def release_files():
    manifest = REPO / 'catalog/offline-source.json'
    yield manifest
    for name, expected in read(manifest).items():
        path = REPO / name
        if not path.resolve().is_relative_to(REPO) or path.is_symlink() or sha256(path) != expected:
            raise ValueError(f'Use a clean release ZIP. Source mismatch in {name}.')
        yield path


def prepare_runtime(tmp, cache, spec):
    archive = acquire(spec['python'], cache, False)
    # Use the publisher's Python build, never a copy of the host's interpreter.
    with tarfile.open(archive) as tar:
        for entry in tar:
            target = (tmp / entry.name).resolve()
            if not target.is_relative_to(tmp / 'python') or ':' in entry.name:
                raise ValueError('Unexpected runtime archive path')
            if entry.isdir():
                target.mkdir(parents=True, exist_ok=True)
            elif entry.isfile():
                target.parent.mkdir(parents=True, exist_ok=True)
                with tar.extractfile(entry) as src, target.open('xb') as out:
                    shutil.copyfileobj(src, out)
            else:
                raise ValueError('Unexpected link in runtime archive')
    runtime = tmp / 'python'
    wheels = tmp / 'wheels'
    wheels.mkdir()
    (cache / 'wheels').mkdir(exist_ok=True)
    pins = []
    for item in spec['wheels']:
        source = acquire(item, cache / 'wheels', False)
        shutil.copyfile(source, wheels / source.name)
        pins.append(f"{item['name']}=={item['version']}")
    python = runtime / 'python.exe'
    subprocess.run([python, '-I', '-B', '-m', 'pip', '--isolated', 'install', '--disable-pip-version-check',
                    '--no-index', '--no-deps', '--no-cache-dir', '--no-compile', '--only-binary=:all:',
                    '--find-links', wheels, '--target', runtime / 'Lib/site-packages', *pins],
                   cwd=tmp, check=True)
    subprocess.run([python, '-I', '-B', '-c', 'import av, cv2, faster_whisper, numpy, PIL'],
                   cwd=tmp, check=True)
    return runtime


def build(cache, archive):
    if archive.exists() or archive.with_suffix('.sha256').exists():
        raise FileExistsError('Select a new ZIP filename.')
    cache.mkdir(parents=True, exist_ok=True)
    archive.parent.mkdir(parents=True, exist_ok=True)
    source = list(release_files())
    spec = read(REPO / 'catalog/offline-runtime.json')
    records = read(LOCK)['packages']
    files = {}
    for item in records:
        print('Verifying', item['name'], flush=True)
        files[item['filename']] = acquire(item, cache, False)
        if 'model_bundle' in item:
            for path in vulkan_files(item['model_bundle'], cache, False):
                files['ncnn/' + path.name] = path
    for entry in read(REPO / 'catalog/restoration-downloads.json'):
        item = dict(filename=entry['Name'], size_bytes=entry['Bytes'],
                    sha256=entry['SHA256'], url=entry['Source'])
        files[item['filename']] = acquire(item, cache, False)
    (cache / 'speech').mkdir(exist_ok=True)
    speech = [acquire(r, cache / 'speech', False) for r in spec['speech']]
    with tempfile.TemporaryDirectory(dir=archive.parent) as sub:
        tmp = Path(sub).resolve()
        runtime = prepare_runtime(tmp, cache, spec)
        # Create an isolated npm cache. Never include the user's npm cache or configuration.
        node = next(r for r in records if r['slug'] == 'node')
        paths = {}
        unpack(node, files[node['filename']], tmp / 'node', paths)
        install_tripo(tmp, paths, tmp, False)
        npm = tmp / 'npm/_cacache'
        partial = tmp / 'release.zip'
        with zipfile.ZipFile(partial, 'x', allowZip64=True) as out:
            for path in source:
                out.write(path, 'TOOLKIT/' + path.relative_to(REPO).as_posix())
            for name, path in files.items():
                out.write(path, 'TOOLKIT/downloads/windows/' + name)
            for path in speech:
                out.write(path, 'TOOLKIT/models/faster-whisper-small/' + path.name)
            for path in npm.rglob('*'):
                if path.is_file() and path.relative_to(npm).parts[0] in ('content-v2', 'index-v5'):
                    out.write(path, 'TOOLKIT/downloads/windows/npm/_cacache/' + path.relative_to(npm).as_posix())
            for path in runtime.rglob('*'):
                rel = path.relative_to(runtime)
                if (path.is_file() and 'Scripts' not in rel.parts and '__pycache__' not in rel.parts
                        and path.suffix.lower() != '.pyc'):
                    out.write(path, 'TOOLKIT/python/' + rel.as_posix(), compress_type=zipfile.ZIP_DEFLATED,
                              compresslevel=3)
        with zipfile.ZipFile(partial) as z:
            bad = z.testzip()
            if bad:
                raise ValueError('Archive validation failed for ' + bad)
        digest = sha256(partial)
        partial.rename(archive)
        archive.with_suffix('.sha256').write_text(digest + '  ' + archive.name + '\n', encoding='utf-8')
        print(archive, archive.stat().st_size, digest)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--cache', type=Path, default=REPO / 'downloads/windows')
    p.add_argument('--out', type=Path, default=REPO / ('Creator Toolkit - Offline Windows ' +
                                                      read(LOCK)['recorded_on'] + '.zip'))
    args = p.parse_args()
    if os.name != 'nt' or args.out.suffix.lower() != '.zip':
        p.error('Use Windows x64 and a .zip output path.')
    build(args.cache.resolve(), args.out.resolve())


if __name__ == '__main__':
    main()
