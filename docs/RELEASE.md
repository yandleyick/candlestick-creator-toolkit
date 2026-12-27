# December 27, 2026

[Windows setup](SETUP.md) · [Release files and hashes](../catalog/fmhy-package-lock.json) · [Sources](PROVENANCE.md)

The directory grew from 88 to 120 third-party tools and references. The Windows installation grew from 29 to 40 downloads (2,129,196,662 bytes). The site and the local `Start Here.html` use the same [directory](../catalog/tools.json).

## New Windows packages

[FMHY’s image](https://fmhy.net/image-tools) and [video](https://fmhy.net/video-tools) lists led to seven additions. Video Compare shows an encode beside its source. HandBrake transcodes video and MKVToolNix remuxes streams. Oxipng compresses PNGs losslessly. Gifski and ScreenToGif make short demos, and ImageGlass previews the results. The toolkit now also carries VLC, MinGit, Node.js LTS and ripgrep.

| Package | Version |
| --- | --- |
| [Video Compare](https://github.com/pixop/video-compare/releases/tag/20261224) | 20261224 |
| [Oxipng](https://github.com/oxipng/oxipng/releases/tag/v10.2.1) | v10.2.1 |
| [Gifski](https://github.com/ImageOptim/gifski/releases/tag/1.34.0) | 1.34.0 |
| [ScreenToGif](https://github.com/NickeManarin/ScreenToGif/releases/tag/2.43.2) | 2.43.2 |
| [HandBrake CLI](https://github.com/HandBrake/HandBrake/releases/tag/1.12.0) | 1.12.0 |
| [ImageGlass](https://github.com/d2phap/ImageGlass/releases/tag/10.1.0.1221) | 10.1.0.1221 |
| [MKVToolNix](https://mkvtoolnix.download/windows/releases/104.0/) | 104.0 |
| [VLC](https://www.videolan.org/vlc/download-windows.html) | 3.0.24 |
| [MinGit for Windows](https://github.com/git-for-windows/git/releases/tag/v2.56.1.windows.2) | v2.56.1.windows.2 |
| [Node.js LTS](https://nodejs.org/dist/v26.15.1/) | v26.15.1 |
| [ripgrep](https://github.com/BurntSushi/ripgrep/releases/tag/16.0.0) | 16.0.0 |

## Updated Windows packages

| Package | Previous | Current |
| --- | --- | --- |
| [ImageMagick](https://github.com/ImageMagick/ImageMagick/releases/tag/7.1.2-39) | 7.1.2-37 | 7.1.2-39 |
| [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit/releases/tag/v5.5.0) | v5.4.0 | v5.5.0 |
| [uv](https://github.com/astral-sh/uv/releases/tag/0.14.0) | 0.13.15 | 0.14.0 |
| [croc](https://github.com/schollz/croc/releases/tag/v11.7.5) | v11.7.2 | v11.7.5 |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp/releases/tag/2026.12.12) | 2026.12.06 | 2026.12.12 |
| [Deno](https://github.com/denoland/deno/releases/tag/v2.9.10) | v2.9.9 | v2.9.10 |
| [MediaInfo CLI](https://mediaarea.net/en/MediaInfo/Download/Windows) | 26.10 | 26.12 |
| [ExifTool](https://exiftool.org/) | 13.68 | 13.71 |
| [CapFrameX](https://github.com/CXWorld/CapFrameX/releases/tag/v1.9.3) | v1.9.2 | v1.9.3 |
| [.NET Desktop Runtime](https://dotnet.microsoft.com/en-us/download/dotnet/11.0) | 10.0.16 | 11.0.1 |
| [Visual Studio Code](https://code.visualstudio.com/) | 1.150.0 | 1.151.1 |
| [qpdf](https://github.com/qpdf/qpdf/releases/tag/v12.4.4) | v12.4.3 | v12.4.4 |
| [.NET Runtime](https://dotnet.microsoft.com/en-us/download/dotnet/11.0) | 10.0.16 | 11.0.1 |

[CapFrameX 1.9.3](https://github.com/CXWorld/CapFrameX/releases/tag/v1.9.3) uses the bundled .NET 11 runtimes. Its shortcut now passes the application DLL from the CapFrameX folder to the local runtime. FFmpeg, ffprobe and ffplay remain at 9.1. The optional [Tripo CLI](../optional/tripo/README.md) is pinned separately at 0.11.6.

## Verification

The Windows checks include a 60-frame HandBrake transcode and MKVToolNix remux, a 12-frame GIF and a pixel comparison before and after PNG compression. Run the [repository tests](SETUP.md#media-workflows) for installation, command routing and editing workflow checks.
