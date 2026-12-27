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
            'scripts/toolkit_runtime.py', 'scripts/windows_shortcuts.ps1',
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
        tools = json.loads((ROOT / 'catalog/tools.json').read_text(encoding='utf-8'))['tools']
        versions = {t['id']: t.get('version') for t in tools}
        self.assertEqual(len(lock['packages']), 40)
        self.assertEqual(len({r['slug'] for r in lock['packages']}), 40)
        self.assertEqual(len(versions), len(tools))
        self.assertEqual(len({r['filename'] for r in lock['packages']}), 40)
        self.assertEqual(versions['dotnet-core'], versions['dotnet-desktop'])
        commands = set()
        for item in lock['packages']:
            self.assertEqual(versions[item['slug']], item['version'])
            self.assertTrue(item['url'].startswith('https://'))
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
        self.assertEqual(len(names), 120)
        self.assertEqual({t['id'] for t in data['tools'] if t['access'] == 'package'},
                         {p['slug'] for p in lock['packages']})
        html = tool_list.page(lock, {'ffmpeg': r'C:\one&two\<unsafe>.exe'})
        self.assertIn('one&amp;two', html)
        self.assertNotIn('<unsafe>', html)
        self.assertNotIn('<img', html)
        self.assertEqual(html.count('<li>'), len(names) + len(data['original_workflows']) +
                         len(data['related_projects']))
        dep = update_fmhy.read(ROOT / 'optional/tripo/package-lock.json')['packages']
        version = next(t['version'] for t in data['tools'] if t['id'] == 'tripo')
        self.assertEqual(version, dep['node_modules/tripo-cli']['version'])
        for k, entry in dep.items():
            if k:
                self.assertTrue(entry['resolved'].startswith('https://registry.npmjs.org/'))
                self.assertTrue(entry['integrity'].startswith('sha512-'))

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
            self.assertEqual(result['stats']['download_packages'], 40)
            self.assertEqual(len(result['selected']), 40)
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
