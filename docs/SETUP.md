# Set up the creator workflows on Windows

Use Python 3.11 or 3.12. From the repository root on Windows, create an environment and install the dependencies.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Portable tools

To install the 29 [pinned Windows x64 packages](../catalog/fmhy-package-lock.json), run the following from the repository root. The download is about 1.6 GB. Use a short local folder path with room for the extracted applications.

```powershell
python scripts/install_windows.py --models
python scripts/toolkit_runtime.py list
python scripts/toolkit_runtime.py ffmpeg -version
python scripts/toolkit_runtime.py ytdlp --version
```

Omit `--models` to skip the optional Real-ESRGAN files. The installer verifies the downloads before extraction, tests both private .NET runtimes and checks a 30-frame FFmpeg round trip. It writes a new versioned directory under `apps/releases` and switches `apps/evidence/tool-paths.json` last. The old applications stay in place. To reuse cached downloads, add `--cache C:\path\to\archives --offline`. Keep the folder in place after installation because the map uses absolute paths.

### Updating an existing FMHY launcher

For a previous installation with `toolkit.ps1`, `catalog.json` and `evidence/tool-paths.json`, run [Update-Toolkit.cmd](../Update-Toolkit.cmd). It defaults to `D:\Tools\FMHy_Toolkit` and includes the optional models. PowerShell 7 is recommended for the launcher and shortcut updates.

The launcher normally uses the scripts beside it. If you saved just the CMD to Downloads, it can also find an offline installation under `D:\CODEX\YYYY-MM-DD\<project>\TOOLKIT`. It checks the four installer scripts and two manifests against this release before using that copy. The offline path needs all 33 cached files. Keep the window open until it reports that FFmpeg 9.1 is active. For diagnostics, see `%TEMP%\Candlestick-Toolkit-Update.log`.

Without a matching local copy, [download the full repository](https://github.com/yandleyick/candlestick-creator-toolkit/archive/refs/heads/main.zip), extract it, and run the enclosed CMD. You can also run the command below with your own installation path.

```powershell
python scripts/update_fmhy.py --root "D:\Tools\FMHy_Toolkit" --models
$env:CREATOR_TOOLKIT_ROOT = "D:\Tools\FMHy_Toolkit"
```

The updater refreshes the tool map, catalog, PowerShell launcher and 12 application shortcuts. It retains the original application folders and backs up the changed files under the new release's `previous` folder. To roll back, copy the contents of that folder over the toolkit root, preserving subdirectories. Programs already open keep using their current version until restarted. Scripts with hardcoded paths to old versions must use the launcher or change their paths.

## Media workflows

The [freestyle editor](FREESTYLE.md) and [Overwatch scanner](OVERWATCH.md) use FFmpeg and ffprobe. Explicit command options and the `FFMPEG` and `FFPROBE` environment variables take priority over the local tool map. Without a map the scripts look on PATH. [Standalone FFmpeg downloads](https://ffmpeg.org/download.html)

If Windows reports a memory access violation (0xC0000005), the media commands retry a probe, full decode, contact-sheet frame or clip encode once with a single thread. The encoder uses a fresh partial file and verifies the result before publishing it. Streaming scans record a failure and stop so they cannot silently duplicate frames. Keep the decode log and the failing input when reporting an error.

For automatic transcription in the freestyle editor, run `python -m pip install -r requirements-transcription.txt` in the activated environment. The first transcription downloads the selected speech model unless you supply a local model directory. You can also start with a clip manifest and go straight to review and export.

The Overwatch scanner additionally needs Windows PowerShell 5.1 and the Windows English OCR language component. The [restoration workflow](RESTORATION.md) reads folders of PNG frames.

To check the setup on synthetic footage and images, run the following from the repository root.

```powershell
$env:TEST_WINDOWS_OCR = '1'
python -m unittest discover -s tests -v
```
