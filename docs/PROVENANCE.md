# Sources and credits

The directory in [catalog/tools.json](../catalog/tools.json) links to third-party publishers and projects. Entries discovered through [FMHY](https://fmhy.net/) include the source section. Chris Titus Tech maintains [WinUtil](https://github.com/ChrisTitusTech/winutil).

The [December 12, 2026 package records](../catalog/fmhy-package-lock.json) cover 29 Windows x64 archives and executables. Of these, 27 matched publisher checksums, including Microsoft's SHA-512 hashes for the private .NET runtimes. The hashes for aria2 and fre:ac come from the earlier local downloads and verify repeatability only. The Qalculate Windows archive is 5.13.2 under the v5.13.0 release tag. Its bundled qalc still prints 5.13.0.

The [restoration download records](../catalog/restoration-downloads.json) identify three Real-ESRGAN model files and the exact upstream commit for the compact architecture. The SHA-256 values were computed from the downloaded files. Each file matched the corresponding local copy.

## Original workflows by Candlestick (yandleyick)

- The [freestyle editor](FREESTYLE.md) grew out of Candlestick’s freestyle editing projects. It combines timed phrase selection, a local clip reviewer, captions, and export of approved cuts.
- [Rate Freestyle](RATE-FREESTYLE.md) is Candlestick’s plugin for comparing timed excerpts. This toolkit edition uses the scoring instructions and rubric from version 1.0.1.
- The [Overwatch scanner](OVERWATCH.md) grew out of Candlestick’s Tracer VOD hunt. Its scripts and calibration images are documented in the [scanner source records](../catalog/script-origins.json).
- The [restoration workflow](RESTORATION.md) grew out of Candlestick’s Natural v3 process. Candlestick wrote the frame recovery workflow. The guide credits the upstream restoration models separately.
