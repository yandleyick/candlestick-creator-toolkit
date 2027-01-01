"""Resolve installed tools and handle native failures in the media CLIs."""
import json
import os
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1] / 'apps'
ACCESS_VIOLATION = 0xC0000005


def mapping(root=None):
    folder = Path(root or os.environ.get('CREATOR_TOOLKIT_ROOT') or ROOT)
    path = folder / 'evidence' / 'tool-paths.json'
    if not path.exists():
        return {}
    return json.loads(path.read_text(encoding='utf-8-sig'))


def executable(name):
    override = os.environ.get(name.upper())
    if override:
        return override
    if name == 'ffprobe' and os.environ.get('FFMPEG'):
        sibling = Path(os.environ['FFMPEG']).with_name('ffprobe.exe' if os.name == 'nt' else 'ffprobe')
        if sibling.is_absolute() and sibling.is_file():
            return str(sibling)
    return mapping().get(name, name)


def batch_mode():
    """Keep a native child crash from waiting for a dialog in an unattended CLI."""
    if os.name == 'nt':
        import ctypes
        kernel = ctypes.WinDLL('kernel32')
        # Process-local, inherited by children. Call once before starting worker threads.
        kernel.SetErrorMode(kernel.GetErrorMode() | 0x0002)


def failure(tool, code):
    status = code & 0xffffffff
    detail = ' (memory access violation)' if status == ACCESS_VIOLATION else ''
    return f'{Path(tool).name} exited with {code} [0x{status:08X}]{detail}'


def run(args, *, fallback=None, timeout=None):
    """Retry only explicitly replayable jobs, once, on a Windows access violation."""
    cmd = list(map(str, args))
    result = subprocess.run(cmd, capture_output=True, stdin=subprocess.DEVNULL, timeout=timeout)
    if not result.returncode:
        return result
    reason = failure(cmd[0], result.returncode)
    if result.returncode & 0xffffffff == ACCESS_VIOLATION and fallback is not None:
        print(f'{reason}. Retrying once with one thread.', file=sys.stderr, flush=True)
        return run(fallback, timeout=timeout)
    tail = result.stderr[-3000:].decode(errors='replace').strip()
    raise RuntimeError(f'{reason}\n{tail}'.rstrip())


def main():
    paths = mapping()
    if not paths:
        raise SystemExit('Run python scripts/install_windows.py first.')
    if len(sys.argv) == 1 or sys.argv[1] == 'list':
        for key in sorted(paths):
            print(f'{key:16} {paths[key]}')
        return
    name, *args = sys.argv[1:]
    if name not in paths:
        raise SystemExit(f'Unknown tool {name}. Run with list to see available tools.')
    cmd = [paths[name]]
    env = os.environ.copy()
    if name == 'tripo' and Path(paths[name]).suffix == '.js':
        cmd = [paths['node'], paths[name]]
    if name == 'capframex':
        cmd = [paths['dotnet'], Path(paths[name]).with_suffix('.dll')]
        env['DOTNET_ROOT'] = env['DOTNET_ROOT_X64'] = str(Path(paths['dotnet']).parent)
    if name in ('ab-av1', 'alass', 'r128gain'):
        env['PATH'] = str(Path(paths['ffmpeg']).parent) + os.pathsep + env.get('PATH', '')
    if name == 'alass':
        env.update(ALASS_FFMPEG_PATH=paths['ffmpeg'], ALASS_FFPROBE_PATH=paths['ffprobe'])
    if name == 'ytdlp':
        cmd += ['--ffmpeg-location', str(Path(paths['ffmpeg']).parent), '--js-runtimes', 'deno:' + paths['deno']]
    if name in ('ffmpeg', 'ffprobe', 'ytdlp'):
        batch_mode()
    status = subprocess.call(cmd + args, env=env)
    if status:
        print(failure(cmd[0], status), file=sys.stderr)
        raise SystemExit(status)


if __name__ == '__main__':
    main()
