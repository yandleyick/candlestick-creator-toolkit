# Sources and credits

The [directory](../catalog/tools.json) links to original projects. The [FMHY image](https://fmhy.net/image-tools) and [video](https://fmhy.net/video-tools) pages helped identify new tools. Chris Titus Tech maintains [WinUtil](https://github.com/ChrisTitusTech/winutil).

The [January 1, 2027 package records](../catalog/fmhy-package-lock.json) identify all 150 downloads. 113 matched publisher checksums, including SHA-256 release digests on GitHub and Microsoft’s SHA-512 runtime digests. 36 matched checksums in pinned [Scoop Main](https://github.com/ScoopInstaller/Main/tree/74bceea0872556c2cd5bd2d95ed906ef82d227a2) or [Scoop Extras](https://github.com/ScoopInstaller/Extras/tree/3b276d463af1788fd2cfa325b3b26d33ce89362a) records. MediaInfo CLI matched the [Chocolatey checksum](https://community.chocolatey.org/packages/mediainfo-cli). The installer uses the recorded download URLs and verifies the bytes itself.

The [offline build](SETUP.md#build-an-offline-zip) uses [Astral’s standalone Python](https://github.com/astral-sh/python-build-standalone/releases/tag/20261215), 26 wheels from PyPI and [Systran’s faster-whisper Small model](https://huggingface.co/Systran/faster-whisper-small/tree/536b0662742c02347bc0e980a01041f333bce120). [Pinned files and hashes](../catalog/offline-runtime.json)

The Vulkan version of Real-ESRGAN uses the [Windows executable](https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan/releases/tag/v0.2.0) with ten model files from the [upstream 20220424 distribution](https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0). The executable matched in both packages. The toolkit records SHA-256 values measured on the upstream distribution and its individual model files. All projects retain their own licenses and credits.

The optional [Tripo CLI](../optional/tripo/README.md) has a separate npm lockfile with package integrity values. It is outside the 150 Windows packages.

The [restoration download records](../catalog/restoration-downloads.json) identify three Real-ESRGAN model files and the exact upstream commit for the compact architecture. The SHA-256 values were computed from the downloaded files. Each file matched the corresponding local copy.

## Original workflows by candlestick (yandleyick)

- The [freestyle editor](FREESTYLE.md) grew out of candlestick’s freestyle editing projects. It combines timed phrase selection, a local clip reviewer, captions, and export of approved cuts.
- [Rate Freestyle](RATE-FREESTYLE.md) is candlestick’s plugin for comparing timed excerpts. This toolkit edition uses the scoring instructions and rubric from version 1.0.1.
- The [Overwatch scanner](OVERWATCH.md) grew out of candlestick’s Tracer VOD hunt. Its scripts and calibration images are documented in the [scanner source records](../catalog/script-origins.json).
- The [restoration workflow](RESTORATION.md) grew out of candlestick’s Natural v3 process. candlestick wrote the frame recovery workflow. The guide credits the upstream restoration models separately.
