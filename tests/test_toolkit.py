"""Offline checks for package integrity, runtime selection and crash handling."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
import install_windows
import tool_list
import update_fmhy
import toolkit_runtime as runtime


class ToolkitTests(unittest.TestCase):
    def test_detached_launcher_matches_release(self):
        launcher = (ROOT / 'Update-Toolkit.cmd').read_text(encoding='utf-8')
        files = re.search(r'set "FILES=([^"]+)"', launcher)[1].split()
        self.assertEqual(set(files), {
            'scripts/update_fmhy.py', 'scripts/install_windows.py',
            'scripts/toolkit_runtime.py', 'scripts/windows_shortcuts.py',
            'catalog/fmhy-package-lock.json', 'catalog/restoration-downloads.json',
            'scripts/tool_list.py', 'catalog/tools.json',
            'optional/tripo/package.json', 'optional/tripo/package-lock.json',
        })
        hashes = [hashlib.sha256((ROOT / f).read_bytes()).digest() for f in files]
        digest = hashlib.sha256(b''.join(hashes)).hexdigest()
        self.assertIn(f'set "DIGEST={digest}"', launcher)
        packages = json.loads(install_windows.LOCK.read_text())['packages']
        ffmpeg = next(r for r in packages if r['slug'] == 'ffmpeg')
        self.assertIn(ffmpeg['filename'], launcher)
        self.assertIn("ffmpeg version " + ffmpeg['version'] + "-", launcher)

    def test_package_records(self):
        lock = json.loads(install_windows.LOCK.read_text())
        tools = tool_list.all_entries(tool_list.directory())
        versions = {t['id']: t.get('version') for t in tools}
        self.assertEqual(len(lock['packages']), 150)
        self.assertEqual(len({r['slug'] for r in lock['packages']}), 150)
        self.assertEqual(len(versions), len(tools))
        self.assertEqual(len({r['filename'] for r in lock['packages']}), 150)
        self.assertEqual(versions['dotnet-core'], versions['dotnet-desktop'])
        commands = set()
        for item in lock['packages']:
            self.assertEqual(versions[item['slug']], item['version'])
            self.assertTrue(item['url'].startswith('https://'))
            if item['slug'] == 'gmic-cli':
                self.assertEqual(item['url'], 'https://gmic.eu/get_file.php?file=windows/' + item['filename'])
            else:
                self.assertNotIn('?', item['url'])
            self.assertEqual(Path(item['filename']).name, item['filename'])
            self.assertRegex(item['sha256'], r'^[a-f0-9]{64}$')
            if item.get('expected_sha256'):
                self.assertEqual(item['expected_sha256'], item['sha256'])
            for key, target in item['commands'].items():
                self.assertNotIn(key, commands)
                self.assertFalse(Path(target).is_absolute())
                self.assertNotIn('..', Path(target).parts)
                commands.add(key)
        self.assertTrue({'7z', 'ffmpeg', 'ffplay', 'ffprobe', 'dotnet'} <= commands)
        self.assertEqual(versions['ffmpeg'], versions['ffprobe'])
        self.assertEqual(versions['ffmpeg'], versions['ffplay'])
        self.assertTrue({'mkvmerge', 'mkvextract', 'imageglass', 'screentogif',
                         'oxipng', 'node', 'rg', 'git', 'handbrake', 'video-compare',
                         'vlc', 'gifski'} <= commands)

    def test_directory_and_optional_cli(self):
        data = tool_list.directory()
        lock = update_fmhy.read(install_windows.LOCK)
        names = {t['name'] for t in data['tools']}
        self.assertEqual(len(names), 150)
        self.assertEqual({t['id'] for t in tool_list.all_entries(data) if t['access'] == 'package'},
                         {p['slug'] for p in lock['packages']})
        html = tool_list.page(lock, {'ffmpeg': r'C:\one&two\<unsafe>.exe'})
        self.assertIn('one&amp;two', html)
        self.assertNotIn('<unsafe>', html)
        self.assertNotIn('<img', html)
        self.assertEqual(html.count('<li>'), len(tool_list.all_entries(data)) + len(data['original_workflows']) +
                         len(data['related_projects']))
        dep = update_fmhy.read(ROOT / 'optional/tripo/package-lock.json')['packages']
        version = next(t['version'] for t in data['resources'] if t['id'] == 'tripo')
        self.assertEqual(version, dep['node_modules/tripo-cli']['version'])
        for k, entry in dep.items():
            if k:
                self.assertTrue(entry['resolved'].startswith('https://registry.npmjs.org/'))
                self.assertTrue(entry['integrity'].startswith('sha512-'))

    def test_150_distinct_windows_programs(self):
        data = tool_list.directory()
        packages = {r['slug']: r for r in update_fmhy.read(install_windows.LOCK)['packages']}
        self.assertEqual(len(data['dependencies']), 2)
        self.assertEqual(len(data['resources']), 74)
        self.assertEqual(len(data['tools']), 150)
        self.assertEqual({t['id'] for t in data['tools'] if t['access'] == 'included'}, {'ffprobe', 'ffplay'})
        commands = set()
        shortcuts = set()
        for t in data['tools']:
            self.assertIn(t['access'], ('package', 'included'))
            if t['access'] == 'included':
                key = t['id']
                self.assertIn(key, packages['ffmpeg']['commands'])
            else:
                record = packages[t['id']]
                key = next(iter(record['commands']))
                self.assertTrue(record['commands'][key].endswith('.exe'))
                if 'shortcut' in record:
                    label = record['shortcut']['name'].casefold()
                    self.assertNotIn(label, shortcuts)
                    shortcuts.add(label)
                    self.assertIn(record['shortcut']['command'], record['commands'])
            self.assertNotIn(key, commands)
            commands.add(key)
        self.assertEqual(len(commands), 150)

    def test_standalone_index(self):
        page = tool_list.page(update_fmhy.read(install_windows.LOCK), {})
        self.assertEqual((ROOT / 'index.html').read_text(encoding='utf-8'), page)
        self.assertNotIn('fetch(', page)
        self.assertNotIn('innerHTML', page)
        self.assertNotIn('<script src=', page)
        self.assertIn('aria-controls="results"', page)
        self.assertIn('data-terms="obs ', page)
        self.assertTrue(all(t.get('keywords') for t in tool_list.directory()['tools']))

    def test_search(self):
        examples = {
            'screen recorder': 'obs', 'ObS64.EXE': 'obs', 'slow motion': 'rife',
            'real esrgan': 'realesrgan-ncnn-vulkan', 'webpmux': 'libwebp',
            'speech to text': 'faster-whisper', 'noise reduction': 'audacity',
            'remove background': 'rembg', '2.43.4': 'screentogif', 'G.MIC': 'gmic-cli',
        }
        for phrase, expected in examples.items():
            with self.subTest(phrase=phrase):
                self.assertIn(expected, {x.get('id') for x in tool_list.search(phrase)})
        self.assertEqual(len(list(tool_list.search('', windows=True))), 150)
        self.assertFalse(list(tool_list.search('noSuchToolAbc99')))
        self.assertFalse(any(t.get('id') == 'rembg' for t in tool_list.search('remove background', windows=True)))

    def test_vulkan_weights_cache(self):
        with tempfile.TemporaryDirectory() as d:
            cache = Path(d)
            model = cache / 'ncnn' / 'model.bin'
            item = dict(filename=model.name, size_bytes=3, sha256=hashlib.sha256(b'abc').hexdigest())
            with self.assertRaises(FileNotFoundError):
                install_windows.vulkan_files({'files': [item]}, cache, True)
            model.write_bytes(b'abc')
            self.assertEqual(install_windows.vulkan_files({'files': [item]}, cache, True), [model])
            model.write_bytes(b'bad')
            with self.assertRaisesRegex(ValueError, 'sha256 mismatch'):
                install_windows.vulkan_files({'files': [item]}, cache, True)

    def test_offline_runtime(self):
        lock = update_fmhy.read(ROOT / 'catalog/offline-runtime.json')
        pins = {row['name'].lower(): row['version'] for row in lock['wheels']}
        self.assertEqual(len(pins), 26)
        self.assertEqual(pins['av'], '18.1.1')
        self.assertIn('numpy==' + pins['numpy'], (ROOT / 'requirements.txt').read_text())
        self.assertEqual({m['filename'] for m in lock['speech']},
                         {'model.bin','config.json','vocabulary.txt','tokenizer.json','README.md'})
        for item in [lock['python'], *lock['wheels'], *lock['speech']]:
            self.assertTrue(item['url'].startswith('https://'))
            self.assertEqual(Path(item['filename']).name, item['filename'])
            self.assertRegex(item['sha256'], r'^[a-f0-9]{64}$')

    def test_tar_paths_cannot_escape(self):
        import tarfile
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            path = root / 'example.tar.gz'
            with tarfile.open(path, 'w:gz') as tar:
                tar.addfile(tarfile.TarInfo('../outside'))
            with self.assertRaisesRegex(ValueError, 'Invalid archive path'):
                install_windows.unpack({'slug': 'example'}, path, root / 'files', {})
            self.assertFalse((root / 'outside').exists())

    def test_catalog_migrates_and_keeps_custom_data(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            pending = root / 'pending'
            pending.mkdir()
            old = {'selected': [{'slug': 'ffmpeg'}],
                   'existing': [{'slug': 'previous-tool', 'name': 'My own tool'}],
                   'named_skips': [{'name': 'HandBrake'}, {'name': 'VLC'}],
                   'bookmarks': [{'name': 'Custom link', 'url': 'https://example.org/'}],
                   'stats': {}, 'source_catalog': []}
            update_fmhy.write(root / 'catalog.json', old)
            lock = update_fmhy.read(install_windows.LOCK)
            paths = {k: str(root / v) for p in lock['packages'] for k,v in p['commands'].items()}
            update_fmhy.catalog_files(root, pending, root, lock, paths)
            result = update_fmhy.read(pending / 'catalog.json')
            self.assertEqual(result['stats']['download_packages'], 150)
            self.assertEqual(len(result['selected']), 150)
            self.assertIn('previous-tool', {t['slug'] for t in result['existing']})
            self.assertIn('Custom link', {t['name'] for t in result['bookmarks']})
            self.assertEqual(result['named_skips'], [])
            self.assertEqual(update_fmhy.read(root / 'catalog.json'), old)
            with self.assertRaises(ValueError):
                update_fmhy.merge_links({}, {'ffmpeg': {'path': sys.executable}}, lock)

    def test_optional_application_uses_installed_node(self):
        paths = dict(node='pinned-node.exe', tripo='cli.js')
        with patch.object(runtime, 'mapping', return_value=paths), \
             patch.object(sys, 'argv', ['toolkit_runtime.py','tripo','--version']), \
             patch.object(subprocess,'call',return_value=0) as invoked:
            runtime.main()
        self.assertEqual(invoked.call_args.args[0], ['pinned-node.exe','cli.js','--version'])

    def test_bad_cache_rejected_before_extraction(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / 'fixture.zip'
            path.write_bytes(b'bad')
            record = dict(url='https://example.org/fixture.zip', filename=path.name,
                          size_bytes=3, sha256=hashlib.sha256(b'abc').hexdigest())
            with self.assertRaisesRegex(ValueError, 'sha256 mismatch'):
                install_windows.acquire(record, Path(d), True)
            self.assertEqual(path.read_bytes(), b'bad')

    def test_installed_mapping_and_override(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / 'evidence').mkdir()
            (root / 'evidence/tool-paths.json').write_text('{"ffmpeg":"local.exe"}')
            with patch.dict('os.environ', {'CREATOR_TOOLKIT_ROOT': d}, clear=True):
                self.assertEqual(runtime.executable('ffmpeg'), 'local.exe')
                with patch.dict('os.environ', {'FFMPEG': 'custom.exe'}):
                    self.assertEqual(runtime.executable('ffmpeg'), 'custom.exe')

    def test_access_violation_retries_only_once(self):
        fail = subprocess.CompletedProcess([], -1073741819, b'partial', b'crashed')
        ok = subprocess.CompletedProcess(['ffmpeg', 'safe'], 0, b'complete', b'')
        with patch.object(subprocess, 'run', side_effect=[fail, ok]) as child, contextlib.redirect_stderr(io.StringIO()):
            self.assertIs(runtime.run(['ffmpeg'], fallback=ok.args), ok)
            self.assertEqual(child.call_count, 2)
            self.assertEqual(child.call_args.args[0], ok.args)
        with patch.object(subprocess, 'run', return_value=fail) as child, contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaisesRegex(RuntimeError, '0xC0000005'):
                runtime.run(['ffmpeg'], fallback=ok.args)
            self.assertEqual(child.call_count, 2)

    def test_normal_failure_does_not_retry(self):
        result = subprocess.CompletedProcess([], 1, b'', b'invalid input')
        with patch.object(subprocess, 'run', return_value=result) as child:
            with self.assertRaisesRegex(RuntimeError, 'invalid input'):
                runtime.run(['ffmpeg'], fallback=['ffmpeg', 'safe'])
            child.assert_called_once()
