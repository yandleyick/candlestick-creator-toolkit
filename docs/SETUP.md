# Creator Toolkit for Windows

[Download the ZIP](https://github.com/yandleyick/candlestick-creator-toolkit/archive/refs/heads/main.zip) and extract it to a short path on 64-bit Windows. Open PowerShell in the extracted folder. Use Python 3.12 for the full set of workflows. Python 3.11 also works with the installer.

## First installation

```powershell
python scripts/install_windows.py
python scripts/toolkit_runtime.py list
python scripts/toolkit_runtime.py ffmpeg -version
```

Open `apps\Start Here.html` for the searchable list. Expand a version number to see the local command and path. Keep the folder in place because the launcher uses absolute paths.

The [40 portable packages](../catalog/fmhy-package-lock.json) total 2.13 GB before extraction. Allow room for both the downloads and the installed programs. Each file is checked against its recorded size and hash. Setup checks the two private .NET runtimes, runs a 30-frame FFmpeg test and checks the new command-line tools before changing the active map in `apps\evidence\tool-paths.json`.

Add `--models` for the optional [Real-ESRGAN files](RESTORATION.md) (77 MB). Add `--tripo` for the [optional Tripo CLI](../optional/tripo/README.md). To reuse an offline cache, include `--cache "C:\path\to\archives" --offline`. It must contain the 40 base files, the four restoration downloads if selected and the npm cache if using Tripo.

## Update an existing FMHY launcher

For an existing folder with `toolkit.ps1`, `catalog.json` and `evidence\tool-paths.json`, run [Update-Toolkit.cmd](../Update-Toolkit.cmd). Its default location is `D:\Tools\FMHy_Toolkit`. This shortcut includes the restoration files. Use PowerShell 7 for the shortcut refresh. For a different folder or to request Tripo explicitly, use the updater directly.

```powershell
python scripts/update_fmhy.py --root "D:\Tools\FMHy_Toolkit" --models --tripo
$env:CREATOR_TOOLKIT_ROOT = "D:\Tools\FMHy_Toolkit"
python scripts/toolkit_runtime.py ffmpeg -version
```

The CMD normally uses the scripts beside it. A detached CMD can locate an exact copy at `D:\CODEX\YYYY-MM-DD\<project>\TOOLKIT`. It checks ten installer files against a release digest and uses the archives in `downloads\windows`. If no verified local copy exists, extract the full ZIP and use the enclosed CMD. Diagnostics go to `%TEMP%\Candlestick-Toolkit-Update.log`.

The Windows updater refreshes the list, launcher, catalog and shortcuts. It keeps previous application folders and writes a backup under the new release’s `previous` folder. Restart any open apps to use the new versions. To roll back, restore the contents of `previous` over the toolkit root with the same relative paths. Review `files-added.json` for newly added shortcuts.

## Python workflows

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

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
