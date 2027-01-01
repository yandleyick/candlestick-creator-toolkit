"""Write Shell links with the Windows API and the Python standard library."""
import ctypes as ct
import json
from pathlib import Path
from uuid import UUID

# IShellLinkW and IPersistFile, as declared by the Windows SDK.
# https://learn.microsoft.com/windows/win32/shell/links
SHELL_LINK = '00021401-0000-0000-c000-000000000046'
ISHELL_LINK_W = '000214f9-0000-0000-c000-000000000046'
IPERSIST_FILE = '0000010b-0000-0000-c000-000000000046'


def guid(value):
    return (ct.c_ubyte * 16).from_buffer_copy(UUID(value).bytes_le)


def call(obj, slot, types=(), args=()):
    table = ct.cast(obj, ct.POINTER(ct.POINTER(ct.c_void_p))).contents
    method = ct.WINFUNCTYPE(ct.c_long, ct.c_void_p, *types)(table[slot])
    result = method(obj, *args)
    if result < 0:
        raise OSError(f'Windows Shell method {slot} returned 0x{result & 0xffffffff:08X}')


def write_link(ole, out, label, app, target, arguments):
    shell, persist = ct.c_void_p(), ct.c_void_p()
    ole.CoCreateInstance(guid(SHELL_LINK), None, 1, guid(ISHELL_LINK_W), ct.byref(shell))
    try:
        string = (ct.c_wchar_p,)
        call(shell, 20, string, (str(target),))  # SetPath
        call(shell, 9, string, (str(app.parent),))  # SetWorkingDirectory
        call(shell, 7, string, (label + ' - candlestick Creator Toolkit',))  # SetDescription
        call(shell, 17, (ct.c_wchar_p, ct.c_int), (str(app), 0))  # SetIconLocation
        if arguments:
            call(shell, 11, string, (arguments,))  # SetArguments
        call(shell, 0, (ct.c_void_p, ct.c_void_p), (guid(IPERSIST_FILE), ct.byref(persist)))
        call(persist, 6, (ct.c_wchar_p, ct.c_int), (str(out), 1))  # Save
    finally:
        if persist:
            call(persist, 2)  # Release
        call(shell, 2)
    if not out.is_file() or out.stat().st_size == 0:
        raise OSError(f'Could not create {out}')


def shortcuts(mapping, destination):
    paths = json.loads(mapping.read_text(encoding='utf-8-sig'))
    lock = Path(__file__).resolve().parents[1] / 'catalog/fmhy-package-lock.json'
    links = {
        'Krita': 'krita', 'Inkscape': 'inkscape', 'Audacity': 'audacity',
        'LosslessCut': 'losslesscut', 'Subtitle Edit': 'subtitleedit', 'PeaZip': 'peazip',
        'LocalSend': 'localsend', 'Qalculate': 'qalculate', 'fre-ac': 'freac',
        'Everything': 'everything', 'Visual Studio Code': 'vscode', 'CapFrameX': 'capframex',
        'ScreenToGif': 'screentogif', 'ImageGlass': 'imageglass', 'MKVToolNix': 'mkvtoolnix', 'VLC': 'vlc',
    }
    for item in json.loads(lock.read_text(encoding='utf-8'))['packages']:
        if 'shortcut' in item:
            label, key = item['shortcut']['name'], item['shortcut']['command']
            if Path(label).name != label or key not in item['commands'] or label in links:
                raise ValueError(f'Invalid shortcut for {key}')
            links[label] = key
    external = {
        'Blender (system)': 'blender-system', 'OBS Studio (system)': 'obs-system',
        'DaVinci Resolve': 'resolve', 'Unreal Editor': 'ue', 'Ableton Live': 'ableton',
        'Adobe Premiere Pro': 'premiere', 'Adobe After Effects': 'ae', 'Shure MOTIV Mix': 'motiv-mix',
        'Mosh-Pro': 'mosh-pro', 'Antigravity': 'antigravity',
    }
    links.update((label, key) for label, key in external.items() if Path(paths.get(key, '')).is_file())
    destination.mkdir(exist_ok=True)
    ole = ct.OleDLL('ole32')
    ole.CoInitializeEx(None, 2)  # COINIT_APARTMENTTHREADED
    try:
        for name, key in links.items():
            app = target = Path(paths[key])
            arguments = ''
            if key == 'capframex':
                target = Path(paths['dotnet'])
                dll = app.with_suffix('.dll')
                if not dll.is_file():
                    raise FileNotFoundError(dll)
                arguments = f'"{dll}"'
            if not app.is_file() or not target.is_file():
                raise FileNotFoundError(app)
            write_link(ole, destination / (name + '.lnk'), name, app, target, arguments)
    finally:
        ole.CoUninitialize.restype = None
        ole.CoUninitialize()
