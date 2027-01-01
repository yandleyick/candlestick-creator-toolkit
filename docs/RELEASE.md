# January 1, 2027

[Windows setup](SETUP.md) · [Make an offline ZIP](SETUP.md#build-an-offline-zip) · [Package records](../catalog/fmhy-package-lock.json) · [Sources](PROVENANCE.md)

The Creator Toolkit now installs **150 Windows tools**. The previous release had 40 package downloads and counted web links and separate applications in its headline total. This release adds 110 downloads and puts the other 74 resources in a separate list. Each of the 150 tools has a distinct executable. The count includes ffplay and ffprobe from the FFmpeg archive and excludes the two .NET runtime downloads.

## Search

Use [the online index](https://yandleyick.com/creator-toolkit/#search) or open `index.html` from either extracted ZIP. Both versions search names, tasks, versions and executable names. The Windows tools filter excludes references and runtimes. Shared search links keep the search text and filters in the URL fragment. On a PC with the tools installed, expand a version in `apps\Start Here.html` for the file path.

## What changed

| Component | Previous | January release |
| --- | --- | --- |
| [ScreenToGif](https://github.com/NickeManarin/ScreenToGif/releases/tag/2.43.4) | 2.43.2 | 2.43.4 |
| [ExifTool](https://exiftool.org/) | 13.71 | 13.72 |
| [NumPy](https://pypi.org/project/numpy/2.6.0/) on Python 3.12 | 2.5.5 | 2.6.0 |
| [OBS Studio](https://github.com/obsproject/obs-studio/releases/tag/33.1.0) | Separate install | Portable 33.1.0 |
| [Blender](https://www.blender.org/) | Separate install | Portable 5.3.1 |
| [mpv](https://mpv.io/) | Separate install | Portable 0.42.0 |
| [RIFE Vulkan](https://github.com/nihui/rife-ncnn-vulkan) | Separate install | Portable 20221029 |

FFmpeg stays on 9.1 and Tripo CLI on 0.11.6. PyAV 18.1.1 remains the transcription version. In a decode test with faster-whisper 1.2.1, PyAV 19.2.0 rejected the `metadata_errors` argument.

## Try these together

- **Gameplay review** — Record with OBS Studio, compare camera angles in GridPlayer, cut in Shotcut and time subtitles in Aegisub.
- **Restoration** — Run Real-ESRGAN Vulkan on a test frame. Use Video Compare to inspect the result alongside the original. For animation, test Real-CUGAN or waifu2x on the same frame.
- **Voice and audio** — Inspect loudness with r128gain, draw a waveform with audiowaveform and encode a review copy with Opus tools.
- **3D and animation** — Match perspective with fSpy, build a scene in Blender, preview a mesh in F3D and test it in Godot.
- **Publishing** — Prepare a guide with Pandoc or Typst and check its fonts with Poppler.

## Offline use

The [builder](../scripts/build_offline.py) prepares a personal ZIP with the package cache, standalone Python 3.12.16, 26 Python packages, the Small speech model, ten Vulkan files, four additional Real-ESRGAN files and a clean Tripo cache. Run `Install Offline.cmd` from the extracted folder. Web services, streaming and online transfers still require a network. Tripo generation requires an account and can use credits.

## Version details

The list uses Windows release versions. The CCExtractor 0.96.6 download reports 0.96.5 in its help text. The `sd` 1.1.0 release binary reports 1.0.0. Qalculate 5.13.2 ships `qalc` 5.13.0. The Windows build of pngquant identifies itself as 2.17.0, which is the version shown here.

The [repository tests](SETUP.md#media-workflows) exercise package integrity, tool paths, subtitle timing, rendering, Windows OCR and image restoration. The installer checks the pinned downloads, confirms Windows executables and runs a short encode and remux before activation.
