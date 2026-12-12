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
import toolkit_runtime as runtime


class ToolkitTests(unittest.TestCase):
    def test_detached_launcher_matches_release(self):
        launcher = (ROOT / 'Update-Toolkit.cmd').read_text(encoding='utf-8')
        files = re.search(r'set "FILES=([^"]+)"', launcher)[1].split()
        self.assertEqual(set(files), {
            'scripts/update_fmhy.py', 'scripts/install_windows.py',
            'scripts/toolkit_runtime.py', 'scripts/windows_shortcuts.ps1',
            'catalog/fmhy-package-lock.json', 'catalog/restoration-downloads.json',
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
        self.assertEqual(len(lock['packages']), 29)
        self.assertEqual(len({r['slug'] for r in lock['packages']}), 29)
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
