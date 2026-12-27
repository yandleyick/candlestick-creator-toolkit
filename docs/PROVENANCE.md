# Sources and credits

The [directory](../catalog/tools.json) links to original projects. The [FMHY image](https://fmhy.net/image-tools) and [video](https://fmhy.net/video-tools) pages helped identify new tools. Chris Titus Tech maintains [WinUtil](https://github.com/ChrisTitusTech/winutil).

The [December 27, 2026 package records](../catalog/fmhy-package-lock.json) cover 40 Windows x64 downloads. Of these, 37 matched publisher checksums, including Microsoft’s SHA-512 values for the private runtimes. The MediaInfo CLI archive matched the [Chocolatey package checksum](https://community.chocolatey.org/packages/mediainfo-cli). The aria2 and fre:ac hashes establish repeatability against earlier local downloads only. The Qalculate archive is 5.13.2 under the v5.13.0 release tag. Its bundled qalc still reports 5.13.0.

The optional [Tripo CLI](../optional/tripo/README.md) has a separate npm lockfile with package integrity values. It is outside the 40 portable downloads.

The [restoration download records](../catalog/restoration-downloads.json) identify three Real-ESRGAN model files and the exact upstream commit for the compact architecture. The SHA-256 values were computed from the downloaded files. Each file matched the corresponding local copy.

## Original workflows by Candlestick (yandleyick)

- The [freestyle editor](FREESTYLE.md) grew out of Candlestick’s freestyle editing projects. It combines timed phrase selection, a local clip reviewer, captions, and export of approved cuts.
- [Rate Freestyle](RATE-FREESTYLE.md) is Candlestick’s plugin for comparing timed excerpts. This toolkit edition uses the scoring instructions and rubric from version 1.0.1.
- The [Overwatch scanner](OVERWATCH.md) grew out of Candlestick’s Tracer VOD hunt. Its scripts and calibration images are documented in the [scanner source records](../catalog/script-origins.json).
- The [restoration workflow](RESTORATION.md) grew out of Candlestick’s Natural v3 process. Candlestick wrote the frame recovery workflow. The guide credits the upstream restoration models separately.
