# candlestick Creator Toolkit

[Browse the list](https://yandleyick.com/creator-toolkit/) · [Windows setup](docs/SETUP.md) · [Release notes](docs/RELEASE.md) · [Download the installer ZIP](https://github.com/yandleyick/candlestick-creator-toolkit/archive/refs/heads/main.zip)

I’m [Julian McLendon (candlestick)](https://yandleyick.com/portfolio/). These are the tools and references I use for montages, audio, restoration and software projects, along with new finds from [FMHY](https://fmhy.net/). I wrote the installer and the workflows at [^jUjU software](https://github.com/yandleyick/jUjU-software). Each third-party tool belongs to its authors.

**December 27, 2026 release** · [120 third-party tools and resources](catalog/tools.json) · [40 portable Windows x64 packages](catalog/fmhy-package-lock.json) · [7 original workflows](#made-by-candlestick-yandleyick)

## Start with one clip

For compressed gameplay, [compare FPSSynthNetv5 with the original footage](https://yandleyick.com/FPSSynthNetv5#three-games). To try it on your own recording, [trim a short shot](https://yandleyick.com/creator-toolkit/#trim), then follow the [V5 setup guide](https://github.com/yandleyick/jUjU-software/tree/main/projects/fpssynthnet). Check the crosshair and kill feed before rendering a whole montage.

For a quick review, [make a contact sheet](https://yandleyick.com/creator-toolkit/#sheet) to find the moment you want, [save a frame](https://yandleyick.com/creator-toolkit/#frame) or [extract the audio](https://yandleyick.com/creator-toolkit/#audio). Set your filenames in the guide and run the resulting command locally.

## Install on Windows

The ZIP includes the [installer](scripts/install_windows.py), scripts and guides. Extract it to a short path on 64-bit Windows. Open PowerShell there with Python 3.12 installed. Setup downloads **2.13 GB** for the 40 packages marked **Windows** and checks each file against its recorded size and SHA-256. Websites, Python packages and separate apps have their own labels.

```powershell
python scripts/install_windows.py
python scripts/toolkit_runtime.py list
python scripts/toolkit_runtime.py ffmpeg -version
```

Open `apps\Start Here.html` to search the installed list. Expand a version to see its path and command. The [setup guide](docs/SETUP.md) covers offline installs, optional restoration models and updating an existing FMHY launcher. [Package and launcher tests](tests/test_toolkit.py)

## Video

| Tool | What I use it for | Access |
| --- | --- | --- |
| [Adobe After Effects](https://www.adobe.com/products/aftereffects.html) | Composite footage, animate titles and build motion graphics. | Separate |
| [Adobe Premiere Pro](https://www.adobe.com/products/premiere.html) | Edit and finish video timelines. | Separate |
| [DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve) | Timeline editing and finishing. | Separate |
| [FFmpeg documentation](https://ffmpeg.org/documentation.html) | Look up filters, codecs and command options. | Web |
| [FFmpeg for Windows](https://www.gyan.dev/ffmpeg/builds/) | Convert media, cut clips, mix tracks and encode final exports. | Windows · 9.1 |
| [ffplay](https://ffmpeg.org/ffplay.html) | Preview a local file or check a filter before encoding. | With FFmpeg |
| [HandBrake CLI](https://handbrake.fr/) | Encode review copies with a named preset or a target quality. | Windows · 1.12.0 |
| [LosslessCut](https://github.com/mifi/lossless-cut) | Fast trimming and remuxing without re-encoding. | Windows · 3.70.2 |
| [MediaInfo CLI](https://mediaarea.net/en/MediaInfo) | Detailed media metadata and technical inspection. | Windows · 26.12 |
| [MKVToolNix](https://mkvtoolnix.download/) | Add, extract or replace audio, subtitles and chapters without re-encoding the video. | Windows · 104.0 |
| [Mosh-Pro](https://moshpro.app/) | Glitch and datamosh effects. | Separate |
| [mpv](https://mpv.io/) | Review local video and embed playback through libmpv. | Separate |
| [OBS Studio](https://obsproject.com/) | Capture gameplay, record the desktop and stream live. | Separate |
| [PyAV](https://pyav.org/) | Decode media from Python for timed transcription and frame analysis. | Python · 18.1.1 |
| [RIFE ncnn Vulkan](https://github.com/nihui/rife-ncnn-vulkan) | Interpolate video frames with the Vulkan implementation of RIFE. | Separate · 20221029 |
| [Shutter Encoder](https://www.shutterencoder.com/) | Prepare proxies and transcode footage for an editing timeline. | Separate |
| [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit) | Create, align and repair subtitles. | Windows · 5.5.0 |
| [Video Compare](https://github.com/pixop/video-compare) | Wipe between a source and a render. Step through both one frame at a time. | Windows · 20261224 |
| [VLC](https://www.videolan.org/vlc/) | Play local video and check alternate audio and subtitle tracks. | Windows · 3.0.24 |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Download video and audio. | Windows · 2026.12.12 |

## Images

| Tool | What I use it for | Access |
| --- | --- | --- |
| [Coolors](https://coolors.co/) | Palette exploration. | Web |
| [Excalidraw](https://excalidraw.com/) | Sketch diagrams and plans. | Web |
| [ExifTool](https://exiftool.org/) | Read and edit file metadata. | Windows · 13.71 |
| [Gifski](https://gif.ski/) | Encode a sequence of PNG frames as an animated GIF. | Windows · 1.34.0 |
| [ImageGlass](https://imageglass.org/) | Flip through stills, frame exports and contact sheets. | Windows · 10.1.0.1221 |
| [ImageMagick](https://github.com/ImageMagick/ImageMagick) | Batch image conversion, resizing and contact sheets. | Windows · 7.1.2-39 |
| [Inkscape](https://inkscape.org/) | Vector graphics, SVG artwork, titles and logos. | Windows · 1.4.4 |
| [Krita](https://krita.org/en/download/) | Layered image editing, painting, masks and animation. | Windows · 5.3.5 |
| [Oxipng](https://github.com/oxipng/oxipng) | Reduce PNG file size without changing the pixels. | Windows · 10.2.1 |
| [Photopea](https://www.photopea.com/) | Browser image editor for layered files and quick edits. | Web |
| [rembg](https://github.com/danielgatis/rembg) | Remove a background locally and save the subject with transparency. | Separate |
| [ScreenToGif](https://www.screentogif.com/) | Capture a screen region and trim individual frames before export. | Windows · 2.43.2 |
| [Squoosh](https://squoosh.app/) | Interactive image compression and format comparison. | Web |

## Audio

| Tool | What I use it for | Access |
| --- | --- | --- |
| [Ableton Live](https://www.ableton.com/live/) | Record, arrange, and mix music. | Separate |
| [Audacity](https://github.com/audacity/audacity) | Waveform editing, recording and audio cleanup. | Windows · Audacity-4.0.2 |
| [AudioSep](https://github.com/Audio-AGI/AudioSep) | Separate sounds from a recording using text descriptions. | Separate |
| [BandLab](https://www.bandlab.com/) | Record vocal takes and compare mixes in a browser. | Web |
| [Equalizer APO](https://sourceforge.net/projects/equalizerapo/) | Apply system-wide audio equalization on Windows. | Separate |
| [fre:ac](https://github.com/enzo1982/freac) | Batch audio conversion and tagging. | Windows · 1.1.7 |
| [Hydrogenaudio Knowledgebase](https://wiki.hydrogenaudio.org/) | Audio format and encoding reference. | Web |
| [librosa](https://librosa.org/) | Measure onsets, tempo and spectral features in recordings. | Separate |
| [MusicKit](https://musickit.jull.dev/) | Browser metronome and musician utilities. | Web |
| [RNNoise](https://github.com/xiph/rnnoise) | Suppress background noise in live speech. | Separate |
| [Shure MOTIV Mix](https://www.shure.com/en-US/products/software/motiv-mix) | Microphone recording and input setup. | Separate |
| [SoundFile](https://python-soundfile.readthedocs.io/) | Read and write WAV and FLAC samples from Python. | Separate |
| [Tone Generator](https://www.szynalski.com/tone-generator/) | Browser test tone generator. | Web |
| [Tunebat](https://tunebat.com/) | Look up song tempo and key. | Web |

## Restoration

| Tool | What I use it for | Access |
| --- | --- | --- |
| [NAFNet](https://github.com/megvii-research/NAFNet) | Remove image blur and noise. | Separate |
| [NVIDIA TensorRT](https://developer.nvidia.com/tensorrt) | Optimize inference on NVIDIA GPUs. | Separate |
| [ONNX Runtime](https://onnxruntime.ai/) | Run exported models and compare inference results. | Separate |
| [OpenModelDB](https://openmodeldb.info/) | Find upscaling models by subject, scale and architecture. | Web |
| [PyTorch](https://pytorch.org/) | Train restoration models and run them on frames. | Separate |
| [Real-ESRGAN](https://github.com/xinntao/Real-ESRGAN) | Upscale and restore images. | Separate · 0.3.0 |
| [Restormer](https://github.com/swz30/Restormer) | Restore images affected by blur, rain, or noise. | Separate |
| [RIFE PyTorch](https://github.com/hzwer/Practical-RIFE) | Interpolate video frames with the PyTorch implementation of RIFE. | Separate · 4.26 |
| [Upscayl](https://upscayl.org/) | Test an upscaling model on a still or a folder of images. | Separate |

## Transcription

| Tool | What I use it for | Access |
| --- | --- | --- |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Transcribe speech with word timestamps. | Python · 1.2.1 |

## Analysis

| Tool | What I use it for | Access |
| --- | --- | --- |
| [ffprobe](https://ffmpeg.org/ffprobe.html) | Check resolution, codecs, frame rate, duration and color metadata. | With FFmpeg |
| [NumPy](https://numpy.org/) | Work with audio samples and arrays of image pixels. | Python · 2.5.5 |
| [NVIDIA ICAT](https://www.nvidia.com/en-us/geforce/technologies/icat/) | Align images or videos and compare the same detail at high magnification. | Separate |
| [OpenCV](https://opencv.org/) | Process images and video with computer vision. | Python · 5.1.0.95 |
| [Pillow](https://python-pillow.github.io/) | Poster images and contact sheets. | Python · 13.0.0 |
| [SciPy](https://scipy.org/) | Filter audio, resample signals and compare measurements. | Separate |
| [Windows OCR](https://learn.microsoft.com/en-us/uwp/api/windows.media.ocr.ocrengine) | Recognize text in images with the Windows OCR API. | Separate |

## 3D

| Tool | What I use it for | Access |
| --- | --- | --- |
| [Blender](https://www.blender.org/) | Model, light and render scenes and preview 3D assets. | Separate |
| [Tripo CLI](https://studio.tripo3d.ai/cli) | Generate 3D assets from a prompt or image with a Tripo account. | [Optional](optional/tripo/README.md) · 0.11.6 |
| [Unreal Engine](https://www.unrealengine.com/) | Build gameplay, stage practice duels and capture in-engine footage. | Separate |

## Gaming

| Tool | What I use it for | Access |
| --- | --- | --- |
| [Backloggd](https://www.backloggd.com/) | Game backlog and personal tracking. | Web |
| [CapFrameX](https://www.capframex.com/download) | Capture and analyze game performance. | Windows · 1.9.3 |
| [DoesItPlay?](https://www.doesitplay.org/) | Offline play and preservation compatibility lookup. | Web |
| [HWMonitor](https://www.cpuid.com/softwares/hwmonitor.html) | Read hardware temperatures, voltages, and fan speeds. | Separate |
| [IGDB](https://www.igdb.com/) | Game metadata lookup. | Web |
| [MSI Afterburner](https://www.msi.com/Landing/afterburner/graphics-cards) | Monitor and tune graphics cards. | Separate |
| [OpenCritic](https://opencritic.com/) | Game review aggregation. | Web |
| [PresentMon](https://github.com/GameTechDev/PresentMon) | Measure game frame times. | Windows · 2.6.1 |
| [SteamDB Ratings](https://steamdb.info/stats/gameratings/) | Steam rating and game lookup. | Web |

## Files

| Tool | What I use it for | Access |
| --- | --- | --- |
| [Czkawka CLI](https://github.com/qarmin/czkawka) | Find duplicate files. | Windows · 12.0.2 |
| [Everything](https://www.voidtools.com/downloads/) | Search Windows files and folders by name. | Windows · 1.4.1.1032 |
| [LocalSend](https://github.com/localsend/localsend) | Transfer files between devices on a local network. | Windows · 1.19.1 |
| [PeaZip](https://github.com/peazip/PeaZip) | Archive manager with bundled 7-Zip command line tools. | Windows · 11.5.0 |
| [qpdf](https://github.com/qpdf/qpdf) | Inspect, merge, split, and repair PDFs. | Windows · 12.4.4 |
| [rclone](https://github.com/rclone/rclone) | Copy, sync, and verify files across cloud storage providers. | Windows · 1.76.1 |

## Developer

| Tool | What I use it for | Access |
| --- | --- | --- |
| [Can I Use?](https://caniuse.com/) | Browser feature compatibility. | Web |
| [Claude](https://claude.ai/) | Review project material and iterate on code. | Web |
| [CodePen](https://codepen.io/) | Browser code experiments. | Web |
| [Codex](https://openai.com/codex/) | Edit project files, run builds and test changes. | Separate |
| [CyberChef](https://gchq.github.io/CyberChef/) | Data encoding and transformation workbench. | Web |
| [Deno](https://github.com/denoland/deno) | JavaScript runtime used by yt-dlp and standalone tools. | Windows · 2.9.10 |
| [DevDocs](https://devdocs.io/) | Searchable programming documentation. | Web |
| [fd](https://github.com/sharkdp/fd) | Fast file discovery. | Windows · 10.5.2 |
| [Git for Windows (MinGit)](https://git-scm.com/) | Track revisions and work with remote repositories from the command line. | Windows · 2.56.1.windows.2 |
| [GitHub](https://github.com/) | Publish source, track revisions and share releases. | Web |
| [Google Antigravity](https://antigravity.google/) | Develop and test local projects with coding agents. | Separate |
| [Google Colab](https://colab.research.google.com/) | Run training notebooks on hosted GPUs. | Web |
| [Google Colab CLI](https://github.com/googlecolab/google-colab-cli) | Manage remote notebook sessions from the command line. | Separate · 0.8.1 |
| [jq](https://github.com/jqlang/jq) | Read, filter and transform JSON. | Windows · jq-1.8.2 |
| [Node.js LTS](https://nodejs.org/) | Run JavaScript tools and build websites. | Windows · 26.15.1 |
| [Python](https://www.python.org/) | Run Python programs. | Separate |
| [regex101](https://regex101.com/) | Regular expression testing. | Web |
| [ripgrep](https://github.com/BurntSushi/ripgrep) | Search text across files. | Windows · 16.0.0 |
| [uv](https://github.com/astral-sh/uv) | Manage isolated Python project environments. | Windows · 0.14.0 |
| [Visual Studio Code](https://code.visualstudio.com/) | Portable code editor with isolated settings and extensions. | Windows · 1.151.1 |

## Windows

| Tool | What I use it for | Access |
| --- | --- | --- |
| [WinUtil](https://github.com/ChrisTitusTech/winutil) | Review and apply Windows settings with Chris Titus Tech’s utility. [Guide](https://winutil.christitus.com/) | Separate |

## Internet

| Tool | What I use it for | Access |
| --- | --- | --- |
| [aria2](https://github.com/aria2/aria2) | Resumable command line downloads. | Windows · release-1.37.0 |
| [Cloudflare Speed Test](https://speed.cloudflare.com/) | Interactive connection measurements. | Web |
| [croc](https://github.com/schollz/croc) | Transfer files using a short code. | Windows · 11.7.5 |
| [curl](https://curl.se/) | Transfer data from the command line. | Separate |
| [FAST.com](https://fast.com/) | Quick connection speed check. | Web |
| [GlobalPing](https://globalping.io/) | Network reachability checks. | Web |
| [MxToolbox](https://mxtoolbox.com/) | DNS and mail diagnostics. | Web |
| [OpenSSH](https://github.com/PowerShell/Win32-OpenSSH) | Connect to remote machines over SSH. | Separate |

## Education

| Tool | What I use it for | Access |
| --- | --- | --- |
| [Desmos](https://www.desmos.com/) | Interactive graphing. | Web |
| [GeoGebra](https://www.geogebra.org/) | Geometry and math visualization. | Web |
| [Qalculate](https://github.com/Qalculate/qalculate-gtk) | Local calculator, unit conversion and equations. | Windows · 5.13.2 |
| [ResearchRabbit](https://www.researchrabbit.ai/) | Explore related research papers. | Web |
| [Wiktionary](https://www.wiktionary.org/) | Dictionary and language reference. | Web |
| [Wolfram Alpha](https://www.wolframalpha.com/) | Computational reference. | Web |
| [ZoteroBib](https://zbib.org/) | Generate bibliographies from source details. | Web |

## Runtimes

| Tool | What I use it for | Access |
| --- | --- | --- |
| [.NET Desktop Runtime](https://dotnet.microsoft.com/en-us/download/dotnet/11.0) | Supply the Windows desktop libraries used by CapFrameX. | Windows · 11.0.1 |
| [.NET Runtime](https://dotnet.microsoft.com/en-us/download/dotnet/11.0) | Run the copy of .NET used by CapFrameX. | Windows · 11.0.1 |

## Made by candlestick (yandleyick)

I made these tools and workflows. [Windows setup](docs/SETUP.md)

- **[Konr Wings](tools/konr-wings)** — **KONR Wings Overlay** I use these wings to aim in Overwatch. They stay centered when I move the game to another monitor. Press **Ctrl + Alt + W** to switch between Rainbow and Deep Black. [Download for Windows](https://raw.githubusercontent.com/yandleyick/candlestick-creator-toolkit/main/downloads/konr-wings.zip)
- **[ILYFFMPEG](https://ilyffmpeg.yandleyick.com/)** — **YT2MP3/MP4** I paste a YouTube link to get a video I can cut. If it’s a song uploaded with a still image, I save just the audio for my timeline.
- **[ILYMFFMPEG](https://ilymffmpeg.yandleyick.com/)** — **SOURCE VIDEO GRABBER** When the clip I want is embedded in a webpage, I paste the page link here. It finds the main video player and saves the source file so I can edit it.
- **[Freestyle editor](docs/FREESTYLE.md)** — **AI AGENT FOR FREESTYLE VISUALS** I use the transcript to pick a passage from a freestyle, cut it from the setup through the payoff, and export the video clip with editable captions. [Source](scripts/media.py)
- **[Rate Freestyle](docs/RATE-FREESTYLE.md)** — **AI FREESTYLE GRADER** I use this on transcripts of long practice VODs. Each pick gives me start and end times and shows how the rhymes and ideas build from bar to bar, so I know what to listen back to. [Download plugin](https://raw.githubusercontent.com/yandleyick/candlestick-creator-toolkit/main/downloads/rate-freestyle-plugin.zip)
- **[Overwatch scanner](docs/OVERWATCH.md)** — **KILLFEED SCANNER FOR OW VODS** I scan a VOD’s kill feed for possible final blows from the same life. I jump to those timestamps, watch the fight, and decide which plays make the cut. [Source](scripts/overwatch)
- **[Restoration workflow](docs/RESTORATION.md)** — The [frame recovery script](scripts/restore_frames.py) applies a brightness adjustment from Natural v3 to PNGs at their original size. For 2× gameplay restoration using five consecutive frames, try [FPSSynthNetv5](https://yandleyick.com/FPSSynthNetv5) separately.

## Related projects

- [FPSSynthNetv5](https://yandleyick.com/FPSSynthNetv5) — Compare compressed gameplay with its 4K60 restoration in Valorant, Overwatch and Team Fortress 2.
- [FRAME & movie night](https://yandleyick.com/movie-night/) — Review a local video or watch in sync with someone else.
- [Harmony](https://yandleyick.com/harmony/) — Share a screen and talk through a cut.
- [AIM GOD](https://yandleyick.com/aimgod/) — Practice aim and record first-person gameplay.
