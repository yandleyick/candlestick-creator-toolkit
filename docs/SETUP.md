# Creator Toolkit for Windows

[Download the ZIP](https://github.com/yandleyick/candlestick-creator-toolkit/archive/refs/heads/main.zip) and extract it to a short path on 64-bit Windows. Open PowerShell in the extracted folder. Use Python 3.12 for the full set of workflows. Python 3.11 also works with the installer.

## Search the directory

Open `index.html` directly from the extracted folder. No server or installation is required. Search by task, program, command or version. Press `/` or `Ctrl+K` to start a search. Select a category and **Windows tools** to narrow it to programs in the ZIP. Press `Esc` while searching to reset. The [online index](https://yandleyick.com/creator-toolkit/#search) also has a **Copy search link** button.

To search from PowerShell in the extracted source folder, use `python scripts/tool_list.py --windows "screen recorder"`. In the full offline folder, use `.\python\python.exe scripts\tool_list.py "slow motion"`. Omit `--windows` to include other resources. The installed directory adds local paths when you expand a version.

## First installation

```powershell
python scripts/install_windows.py
python scripts/toolkit_runtime.py list
python scripts/toolkit_runtime.py ffmpeg -version
```

Open `apps\Start Here.html` for the searchable list. Expand a version number to see the local command and path. Keep the folder in place because the launcher uses absolute paths.

The [150 package files](../catalog/fmhy-package-lock.json) total 6.46 GB. Setup also fetches a 45 MB Real-ESRGAN distribution and keeps the ten required Vulkan model files. Allow 25 GB for the downloads and a fresh installation. The 150 Windows tools include ffplay and ffprobe from the FFmpeg archive. The two .NET runtime packages support CapFrameX and are excluded from the tool count. Open `apps\Launch` for desktop shortcuts. Each file is checked against its recorded size and hash. Setup checks the two private .NET runtimes, runs a 30-frame FFmpeg test and checks the new command-line tools before changing the active map in `apps\evidence\tool-paths.json`.

Add `--models` for the optional [Real-ESRGAN files](RESTORATION.md) (77 MB). Add `--tripo` for the [optional Tripo CLI](../optional/tripo/README.md). To reuse an offline cache, include `--cache "C:\path\to\archives" --offline`. It must contain the 150 base files, the `ncnn` folder, the four restoration downloads if selected and the npm cache if using Tripo.

## Build an offline ZIP

On a connected Windows x64 PC, extract a clean installer ZIP to a short path. Use Python 3.12 and run this from the extracted folder.

```powershell
python scripts/build_offline.py
```

The builder verifies the [source files](../catalog/offline-source.json), packages, [Python runtime, wheels and speech model](../catalog/offline-runtime.json). It prepares a fresh Tripo CLI cache with install scripts disabled. The ZIP and matching SHA-256 file appear next to the installer. Allow at least 18 GB to build the ZIP. To reuse a standard installation cache, append `--cache apps\downloads\2027-01-01`. Use `--out` to choose a new ZIP filename.

On the destination PC, keep about 35 GB free for the ZIP, extracted files and installed apps. Extract to a short path such as `D:\TOOLKIT` and double-click `Install Offline.cmd`. No system Python is needed. For local commands use the bundled interpreter.

```powershell
.\python\python.exe scripts/toolkit_runtime.py list
.\python\python.exe scripts/toolkit_runtime.py blender --version
.\python\python.exe scripts/media.py transcribe clip.mp4 --out words.json
```

Supply your own clip for transcription. The default Small model is local in the full ZIP. Web services, downloads, streaming and cloud generation still need a connection. Keep current GPU drivers for Vulkan and install any required [Visual C++ runtimes](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist) before taking a fresh PC offline.

## Update an existing FMHY launcher

For an existing folder with `toolkit.ps1`, `catalog.json` and `evidence\tool-paths.json`, run [Update-Toolkit.cmd](../Update-Toolkit.cmd). Its default location is `D:\Tools\FMHy_Toolkit`. This shortcut includes the restoration files. The installer uses Windows Shell links directly, so shortcut creation works without PowerShell 7. For a different folder or to request Tripo explicitly, use the updater directly.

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

For automatic transcription in the freestyle editor, run `python -m pip install -r requirements-transcription.txt` in the activated environment. The full offline ZIP includes Small. With the source ZIP, the first transcription downloads the chosen speech model unless you supply a local model directory. You can also start with a clip manifest and go straight to review and export.

The Overwatch scanner additionally needs Windows PowerShell 5.1 and the Windows English OCR language component. The [restoration workflow](RESTORATION.md) reads folders of PNG frames.

To check the setup on synthetic footage and images, run the following from the repository root.

```powershell
$env:TEST_WINDOWS_OCR = '1'
python -m unittest discover -s tests -v
```
