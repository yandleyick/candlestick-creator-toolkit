# candlestick Creator Toolkit

**[Search the index](https://yandleyick.com/creator-toolkit/#search)** · [Windows setup](docs/SETUP.md) · [Release notes](docs/RELEASE.md) · [Download the installer ZIP](https://github.com/yandleyick/candlestick-creator-toolkit/archive/refs/heads/main.zip)

I’m [Julian McLendon (candlestick)](https://yandleyick.com/portfolio/). These are the tools and references I use for montages, audio, restoration and software projects, along with new finds from [FMHY](https://fmhy.net/). I wrote the installer and the workflows at [^jUjU software](https://github.com/yandleyick/jUjU-software). Each third-party tool belongs to its authors.

**January 1, 2027** · [150 Windows tools](#windows-tools) · [74 other resources](#other-resources) · [7 original workflows](#made-by-candlestick-yandleyick)

[Build an offline ZIP](docs/SETUP.md#build-an-offline-zip) · [Browse versions and checksums](catalog/fmhy-package-lock.json)

## Find a tool

Search by name, task, version or command. Try [screen recording](https://yandleyick.com/creator-toolkit/#search?q=screen+recorder), [slow motion](https://yandleyick.com/creator-toolkit/#search?q=slow+motion) or [background removal](https://yandleyick.com/creator-toolkit/#search?q=remove+background). Choose **Windows tools** to see only the 150 included programs. **Copy search link** shares the text and both filters.

For offline search, extract either ZIP and open `index.html` in a browser. Press `/` or `Ctrl+K` to focus search and `Esc` to reset. After setup, `apps\Start Here.html` also shows local paths. You can search from PowerShell before installing the tools.

```powershell
python scripts/tool_list.py --windows "screen recorder"
```

## Start with one clip

For compressed gameplay, [compare FPSSynthNetv5 with the original footage](https://yandleyick.com/FPSSynthNetv5#three-games). To try it on your own recording, [trim a short shot](https://yandleyick.com/creator-toolkit/#trim), then follow the [V5 setup guide](https://github.com/yandleyick/jUjU-software/tree/main/projects/fpssynthnet). Check the crosshair and kill feed before rendering a whole montage.

For a quick review, [make a contact sheet](https://yandleyick.com/creator-toolkit/#sheet) to find the moment you want, [save a frame](https://yandleyick.com/creator-toolkit/#frame) or [extract the audio](https://yandleyick.com/creator-toolkit/#audio). Set your filenames in the guide and run the resulting command locally.

## Install on Windows

Extract the installer ZIP to a short path. With 64-bit Windows and Python 3.12, open PowerShell in that folder. Setup downloads 6.51 GB including the Vulkan weights. It checks the files before switching to the new release.

```powershell
python scripts/install_windows.py
python scripts/toolkit_runtime.py list
python scripts/toolkit_runtime.py ffmpeg -version
```

Open `apps\Start Here.html` to search the installed list. Expand a version to see its path and command. The [setup guide](docs/SETUP.md) covers offline installs, optional restoration models and updating an existing FMHY launcher. [Package and launcher tests](tests/test_toolkit.py)

To make a self-contained ZIP for another PC, run `python scripts/build_offline.py`. On the destination PC, extract it and open `Install Offline.cmd`. The full ZIP includes Python, the speech model and the package files. [Offline instructions](docs/SETUP.md#build-an-offline-zip)

## Windows tools

Each entry has its own executable. FFmpeg ships ffplay and ffprobe, which have their own rows. Two .NET runtime downloads support CapFrameX. The runtimes are outside this count. Some tools need a GPU, connected device or network for their intended task.

### Video

| Tool | What it does | Version or access |
| --- | --- | --- |
| [ab-av1](https://github.com/alexheretic/ab-av1) | Search for an encode quality setting that meets a target VMAF score. | [0.12.0](https://github.com/alexheretic/ab-av1/releases/tag/v0.12.0) |
| [Aegisub](https://github.com/TypesettingTools/Aegisub) | Time dialogue against a waveform and style ASS subtitles. | [3.5.1](https://github.com/TypesettingTools/Aegisub/releases/tag/v3.5.1) |
| [ALASS](https://github.com/kaegi/alass) | Realign a subtitle track with the audio or another subtitle file. | [2.0.0](https://github.com/kaegi/alass/releases/tag/v2.0.0) |
| [CCExtractor](https://github.com/CCExtractor/ccextractor) | Recover closed captions embedded in a video stream. | [0.96.6](https://github.com/CCExtractor/ccextractor/releases/tag/v0.96.6) |
| [FFmpeg for Windows](https://www.gyan.dev/ffmpeg/builds/) | Convert media, cut clips, mix tracks and encode final exports. | [9.1](https://www.gyan.dev/ffmpeg/builds/) |
| [FFmpegthumbnailer](https://github.com/dirkvdb/ffmpegthumbnailer) | Create a preview still at a chosen point in a video. | [2.4.3](https://github.com/dirkvdb/ffmpegthumbnailer/releases/tag/v2.4.3) |
| [ffplay](https://ffmpeg.org/ffplay.html) | Preview a local file or check a filter before encoding. | With FFmpeg |
| [GridPlayer](https://github.com/vzhd1701/gridplayer) | Loop several camera angles in a synchronized grid. | [0.7.0](https://github.com/vzhd1701/gridplayer/releases/tag/v0.7.0) |
| [Gyroflow](https://gyroflow.xyz/) | Stabilize action footage with motion data from the camera. | [1.7.1](https://github.com/gyroflow/gyroflow/releases/tag/v1.7.1) |
| [HandBrake CLI](https://handbrake.fr/) | Encode review copies with a named preset or a target quality. | [1.12.0](https://github.com/HandBrake/HandBrake/releases/tag/1.12.0) |
| [LosslessCut](https://github.com/mifi/lossless-cut) | Fast trimming and remuxing without re-encoding. | [3.70.2](https://github.com/mifi/lossless-cut/releases/tag/v3.70.2) |
| [MediaInfo CLI](https://mediaarea.net/en/MediaInfo) | Detailed media metadata and technical inspection. | [26.12](https://mediaarea.net/en/MediaInfo/Download/Windows) |
| [MKVToolNix](https://mkvtoolnix.download/) | Add, extract or replace audio, subtitles and chapters without re-encoding the video. | [104.0](https://mkvtoolnix.download/windows/releases/104.0/) |
| [Movie Thumbnailer](https://gitlab.com/movie_thumbnailer/mtn/-/wikis/home) | Build a grid of timestamped frames for a folder of clips. | [3.5.0-1](https://gitlab.com/movie_thumbnailer/mtn/-/wikis/home) |
| [MPC-HC](https://github.com/clsid2/mpc-hc) | Check subtitles, audio tracks and playback on a lightweight Windows player. | [2.8.7](https://github.com/clsid2/mpc-hc/releases/tag/2.8.7) |
| [mpv](https://mpv.io/) | Review a cut frame by frame and test playback shaders. | [0.42.0](https://github.com/mpv-player/mpv/releases/tag/v0.42.0) |
| [ntsc-rs](https://github.com/valadaptive/ntsc-rs) | Simulate analog tape noise, color bleed and scan lines. | [0.9.7](https://github.com/valadaptive/ntsc-rs/releases/tag/v0.9.7) |
| [OBS Studio](https://obsproject.com/) | Record gameplay, separate microphone tracks and arrange scenes. | [33.1.0](https://github.com/obsproject/obs-studio/releases/tag/33.1.0) |
| [Shotcut](https://shotcut.org/) | Edit a multitrack timeline and animate filters with keyframes. | [26.11.15](https://github.com/mltframework/shotcut/releases/tag/v26.11.15) |
| [Subtitle Edit](https://github.com/SubtitleEdit/subtitleedit) | Create, align and repair subtitles. | [5.5.0](https://github.com/SubtitleEdit/subtitleedit/releases/tag/v5.5.0) |
| [Video Compare](https://github.com/pixop/video-compare) | Wipe between a source and a render. Step through both one frame at a time. | [20261224](https://github.com/pixop/video-compare/releases/tag/20261224) |
| [VLC](https://www.videolan.org/vlc/) | Play local video and check alternate audio and subtitle tracks. | [3.0.24](https://www.videolan.org/vlc/download-windows.html) |
| [VMAF](https://github.com/Netflix/vmaf) | Compare a decoded encode with its reference frames. | [3.2.1](https://github.com/Netflix/vmaf/releases/tag/v3.2.1) |
| [x264](https://www.videolan.org/developers/x264.html) | Encode raw or Y4M footage with detailed H.264 rate controls. | [3222](https://www.videolan.org/developers/x264.html) |
| [yt-dlp](https://github.com/yt-dlp/yt-dlp) | Download video and audio. | [2026.12.12](https://github.com/yt-dlp/yt-dlp/releases/tag/2026.12.12) |

### Capture

| Tool | What it does | Version or access |
| --- | --- | --- |
| [agg](https://docs.asciinema.org/manual/agg/) | Turn an asciinema terminal recording into a GIF for a guide. | [1.9.0](https://github.com/asciinema/agg/releases/tag/v1.9.0) |
| [DrawPen](https://github.com/DmytroVasin/DrawPen) | Draw over a live desktop during a tutorial or review. | [0.0.65](https://github.com/DmytroVasin/DrawPen/releases/tag/v0.0.65) |
| [Ksnip](https://github.com/ksnip/ksnip) | Mark up screenshots with arrows, numbered steps and redactions. | [1.10.1](https://github.com/ksnip/ksnip/releases/tag/v1.10.1) |
| [scrcpy](https://github.com/Genymobile/scrcpy) | Mirror and record the screen of a connected Android device. | [5.2](https://github.com/Genymobile/scrcpy/releases/tag/v5.2) |
| [ShareX](https://getsharex.com/) | Capture a region, annotate it and save a local copy. | [22.5.0](https://github.com/ShareX/ShareX/releases/tag/v22.5.0) |

### Animation

| Tool | What it does | Version or access |
| --- | --- | --- |
| [LibreSprite](https://github.com/LibreSprite/LibreSprite) | Edit indexed-color sprites, tiles and animated loops. | [1.3](https://github.com/LibreSprite/LibreSprite/releases/tag/v1.3) |
| [Pencil2D](https://www.pencil2d.org) | Draw animation frames and check timing with onion skinning. | [0.7.2](https://github.com/pencil2d/pencil/releases/tag/v0.7.2) |
| [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) | Animate pixel art and export sprite sheets. | [1.2.5](https://github.com/Orama-Interactive/Pixelorama/releases/tag/v1.2.5) |
| [Synfig Studio](https://www.synfig.org) | Animate layered vector artwork with keyframes and bones. | [1.5.5](https://github.com/synfig/synfig/releases/tag/v1.5.5) |

### Images

| Tool | What it does | Version or access |
| --- | --- | --- |
| [BeeRef](https://beeref.org) | Arrange reference images on a floating board beside an editor. | [0.3.3](https://github.com/rbreu/beeref/releases/tag/v0.3.3) |
| [Caesium](https://saerasoft.com/caesium) | Preview size savings and batch-compress photos. | [2.8.5](https://github.com/Lymphatus/caesium-image-compressor/releases/tag/v2.8.5) |
| [Chafa](https://hpjansson.org/chafa/) | Preview artwork in a terminal as colored symbols. | [1.18.3](https://hpjansson.org/chafa/) |
| [didder](https://github.com/makew0rld/didder) | Dither a still to a limited palette for a retro look. | [1.3.0](https://github.com/makew0rld/didder/releases/tag/v1.3.0) |
| [Drawpile](https://drawpile.net/) | Sketch on a layered canvas alone or in a shared session. | [2.3.1](https://github.com/drawpile/Drawpile/releases/tag/2.3.1) |
| [ExifTool](https://exiftool.org/) | Read and edit file metadata. | [13.72](https://exiftool.org/) |
| [Gifsicle](https://www.lcdf.org/gifsicle/) | Trim, optimize and compare animated GIFs. | [1.97](https://www.lcdf.org/gifsicle/) |
| [Gifski](https://gif.ski/) | Encode a sequence of PNG frames as an animated GIF. | [1.34.0](https://github.com/ImageOptim/gifski/releases/tag/1.34.0) |
| [G’MIC CLI](https://gmic.eu) | Apply a chain of image filters to a folder of frames. | [4.1.1](https://gmic.eu) |
| [ImageGlass](https://imageglass.org/) | Flip through stills, frame exports and contact sheets. | [10.1.0.1221](https://github.com/d2phap/ImageGlass/releases/tag/10.1.0.1221) |
| [ImageMagick](https://github.com/ImageMagick/ImageMagick) | Batch image conversion, resizing and contact sheets. | [7.1.2-39](https://github.com/ImageMagick/ImageMagick/releases/tag/7.1.2-39) |
| [Inkscape](https://inkscape.org/) | Vector graphics, SVG artwork, titles and logos. | [1.4.4](https://inkscape.org/release/inkscape-1.4.4/windows/64-bit/compressed-7z/dl/) |
| [JPEG XL tools](https://github.com/libjxl/libjxl) | Convert stills to JPEG XL and inspect their color information. | [0.13.0](https://github.com/libjxl/libjxl/releases/tag/v0.13.0) |
| [jpegoptim](https://github.com/tjko/jpegoptim) | Reduce JPEG sizes while controlling quality and metadata. | [1.5.7](https://github.com/tjko/jpegoptim/releases/tag/v1.5.7) |
| [kmeans-colors](https://github.com/okaneco/kmeans-colors) | Extract dominant colors from a still for a matching title palette. | [0.7.1](https://github.com/okaneco/kmeans-colors/releases/tag/0.7.1) |
| [Krita](https://krita.org/en/download/) | Layered image editing, painting, masks and animation. | [5.3.5](https://krita.org/en/download/) |
| [LazPaint](https://lazpaint.github.io/) | Paint masks and combine raster and vector layers. | [7.4](https://github.com/bgrabitmap/lazpaint/releases/tag/v7.4) |
| [libavif](https://github.com/AOMediaCodec/libavif) | Encode AVIF thumbnails and decode them for inspection. | [1.4.2](https://github.com/AOMediaCodec/libavif/releases/tag/v1.4.2) |
| [libvips](https://www.libvips.org/) | Resize very large images with low memory use. | [8.19.0](https://github.com/libvips/build-win64-mxe/releases/tag/v8.19.0) |
| [lutgen](https://github.com/ozwaldorf/lutgen-rs) | Create a color lookup table and apply a palette to stills. | [1.1.1](https://github.com/ozwaldorf/lutgen-rs/releases/tag/lutgen-v1.1.1) |
| [MozJPEG](https://github.com/garyzyg/mozjpeg-windows) | Make compact JPEG previews and rotate them losslessly. | [4.1.5](https://github.com/garyzyg/mozjpeg-windows/releases/tag/4.1.5) |
| [nomacs](https://nomacs.org) | Synchronize zoom and pan across image comparisons. | [3.22.6](https://github.com/nomacs/nomacs/releases/tag/3.22.6) |
| [Oxipng](https://github.com/oxipng/oxipng) | Reduce PNG file size without changing the pixels. | [10.2.1](https://github.com/oxipng/oxipng/releases/tag/v10.2.1) |
| [PhotoDemon](https://photodemon.org) | Retouch photos and record a sequence of edits for batch use. | [2025.12](https://github.com/tannerhelland/PhotoDemon/releases/tag/v2025.12) |
| [pngquant](https://pngquant.org/) | Quantize PNGs to a small palette while preserving transparency. | [2.17.0](https://pngquant.org/) |
| [Potrace](https://potrace.sourceforge.net/) | Trace a high-contrast bitmap into scalable vector outlines. | [1.16](https://potrace.sourceforge.net/) |
| [resvg](https://github.com/linebender/resvg) | Render SVG titles and icons to PNG at a fixed size. | [0.51.0](https://github.com/linebender/resvg/releases/tag/v0.51.0) |
| [ScreenToGif](https://www.screentogif.com/) | Capture a screen region and trim individual frames before export. | [2.43.4](https://github.com/NickeManarin/ScreenToGif/releases/tag/2.43.4) |
| [tev](https://github.com/Tom94/tev) | Inspect HDR and EXR channels and compare render differences. | [2.14.0](https://github.com/Tom94/tev/releases/tag/v2.14.0) |
| [WebP tools](https://developers.google.com/speed/webp) | Encode transparent images and assemble animated WebP files. | [1.6.0](https://developers.google.com/speed/webp) |

### Audio

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Audacity](https://github.com/audacity/audacity) | Waveform editing, recording and audio cleanup. | [Audacity-4.0.2](https://github.com/audacity/audacity/releases/tag/Audacity-4.0.2) |
| [audiowaveform](https://codeberg.org/chrisn/audiowaveform) | Export waveform images and peak data for a clip reviewer. | [1.11.0](https://codeberg.org/chrisn/audiowaveform) |
| [Chromaprint](https://acoustid.org/chromaprint) | Generate audio fingerprints to compare files in a library. | [1.6.2](https://github.com/acoustid/chromaprint/releases/tag/v1.6.2) |
| [FamiStudio](https://github.com/BleuBleu/FamiStudio) | Arrange original chiptune parts with NES-style instruments. | [4.5.5](https://github.com/BleuBleu/FamiStudio/releases/tag/4.5.5) |
| [Fasttracker II clone](https://16-bits.org/ft2.php) | Edit samples and sequence XM modules in a classic tracker. | [2.33](https://16-bits.org/ft2.php) |
| [FluidSynth](https://www.fluidsynth.org) | Render MIDI with a SoundFont you supply. | [2.6.4](https://github.com/FluidSynth/fluidsynth/releases/tag/v2.6.4) |
| [fooyin](https://fooyin.org/) | Organize local audio and audition alternate mixes in playlists. | [0.16.2](https://github.com/fooyin/fooyin/releases/tag/v0.16.2) |
| [fre:ac](https://github.com/enzo1982/freac) | Batch audio conversion and tagging. | [1.1.7](https://github.com/enzo1982/freac/releases/tag/v1.1.7) |
| [LAME](https://lame.sourceforge.io/) | Encode a WAV as a small MP3 review copy. | [4.1](https://lame.sourceforge.io/) |
| [MIDI CSV](https://www.fourmilab.ch/webtools/midicsv) | Inspect timed MIDI events in CSV and convert edits back to MIDI. | [1.1](https://www.fourmilab.ch/webtools/midicsv) |
| [MilkyTracker](https://github.com/milkytracker/MilkyTracker) | Build instrument envelopes and edit MOD and XM patterns. | [1.05.01](https://github.com/milkytracker/MilkyTracker/releases/tag/v1.05.01) |
| [mpg123](https://www.mpg123.org) | Play or decode MPEG audio from the command line. | [1.33.7](https://www.mpg123.org) |
| [OpenMPT](https://openmpt.org) | Arrange samples and plug-ins on a tracker grid and render stems. | [1.32.13.00](https://openmpt.org) |
| [Opus tools](https://www.opus-codec.org/) | Encode speech as Opus and inspect the resulting stream. | [0.2-opus-1.3](https://www.opus-codec.org/) |
| [r128gain](https://github.com/desbma/r128gain) | Measure playback loudness and write ReplayGain tags. | [1.0.7](https://github.com/desbma/r128gain/releases/tag/1.0.7) |
| [Rubber Band](https://breakfastquay.com/rubberband/) | Change tempo and pitch independently on a local audio file. | [4.0.0](https://breakfastquay.com/rubberband/) |
| [SoX NG](https://codeberg.org/sox_ng/sox_ng) | Trim, fade, resample and inspect audio from a script. | [14.9.0.2](https://codeberg.org/sox_ng/sox_ng) |
| [WavPack](https://www.wavpack.com) | Archive PCM audio losslessly and restore the original samples. | [5.9.0](https://github.com/dbry/WavPack/releases/tag/5.9.0) |

### Restoration

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Open Image Denoise](https://www.openimagedenoise.org/) | Remove sampling noise from ray-traced frames. | [2.5.1](https://github.com/RenderKit/oidn/releases/tag/v2.5.1) |
| [Real-CUGAN Vulkan](https://github.com/nihui/realcugan-ncnn-vulkan) | Upscale illustrated frames and reduce compression noise on a Vulkan GPU. | [20220728](https://github.com/nihui/realcugan-ncnn-vulkan/releases/tag/20220728) |
| [Real-ESRGAN Vulkan](https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan) | Upscale stills with bundled models on a Vulkan GPU. | [0.2.0](https://github.com/xinntao/Real-ESRGAN-ncnn-vulkan/releases/tag/v0.2.0) |
| [RIFE ncnn Vulkan](https://github.com/nihui/rife-ncnn-vulkan) | Interpolate intermediate frames between two images on a Vulkan GPU. | [20221029](https://github.com/nihui/rife-ncnn-vulkan/releases/tag/20221029) |
| [waifu2x Vulkan](https://github.com/nihui/waifu2x-ncnn-vulkan) | Denoise and enlarge line art, illustrations and photos. | [20250915](https://github.com/nihui/waifu2x-ncnn-vulkan/releases/tag/20250915) |

### 3D

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Blender](https://www.blender.org/) | Model, light, animate and render scenes or inspect a 3D asset. | [5.3.1](https://www.blender.org) |
| [F3D](https://f3d.app) | Preview mesh files and render turntable reference views. | [4.0.1](https://github.com/f3d-app/f3d/releases/tag/v4.0.1) |
| [fSpy](https://github.com/stuffmatic/fSpy) | Match a 3D camera to the perspective in a photograph. | [1.0.3](https://github.com/stuffmatic/fSpy/releases/tag/v1.0.3) |
| [Laigter](https://github.com/azagaya/laigter) | Build normal and lighting maps from flat sprite art. | [1.14.0](https://github.com/azagaya/laigter/releases/tag/1.14.0) |
| [Material Maker](https://github.com/RodZill4/godot-procedural-textures) | Build tileable surface materials with a node graph. | [1.8](https://github.com/RodZill4/godot-procedural-textures/releases/tag/1.8) |
| [MeshLab](https://www.meshlab.net) | Clean scans, simplify dense meshes and check geometry. | [2025.07](https://github.com/cnr-isti-vclab/meshlab/releases/tag/MeshLab-2025.07) |
| [OpenSCAD](https://www.openscad.org/) | Describe precise 3D parts in a script and export a mesh. | [2021.01](https://www.openscad.org/) |
| [SolveSpace](https://github.com/solvespace/solvespace) | Constrain a sketch and extrude it into a model. | [3.3](https://github.com/solvespace/solvespace/releases/tag/v3.3) |

### Gaming

| Tool | What it does | Version or access |
| --- | --- | --- |
| [CapFrameX](https://www.capframex.com/download) | Capture and analyze game performance. | [1.9.3](https://github.com/CXWorld/CapFrameX/releases/tag/v1.9.3) |
| [Godot Engine](https://godotengine.org/) | Prototype interactive scenes and test 2D or 3D game assets. | [4.8](https://github.com/godotengine/godot/releases/tag/4.8-stable) |
| [Ludusavi](https://github.com/mtkennerly/ludusavi) | Back up game saves before testing a new build. | [0.32.2](https://github.com/mtkennerly/ludusavi/releases/tag/v0.32.2) |
| [PresentMon](https://github.com/GameTechDev/PresentMon) | Measure game frame times. | [2.6.1](https://github.com/GameTechDev/PresentMon/releases/tag/v2.6.1) |

### Analysis

| Tool | What it does | Version or access |
| --- | --- | --- |
| [DuckDB](https://duckdb.org) | Query large CSV and Parquet files directly with SQL. | [2.0.1](https://github.com/duckdb/duckdb/releases/tag/v2.0.1) |
| [ffprobe](https://ffmpeg.org/ffprobe.html) | Check resolution, codecs, frame rate, duration and color metadata. | With FFmpeg |
| [Gource](https://gource.io/) | Visualize how files in a Git project changed over time. | [0.53](https://github.com/acaudwell/Gource/releases/tag/gource-0.53) |
| [Miller](https://miller.readthedocs.io) | Filter and group CSV or JSON records in a pipeline. | [6.25.0](https://github.com/johnkerl/miller/releases/tag/v6.25.0) |
| [SQLite](https://www.sqlite.org/) | Build a portable clip database and compare versions of it. | [3.55.0](https://www.sqlite.org/) |
| [xan](https://github.com/medialab/xan) | Explore a CSV of clip times and chart distributions in the terminal. | [0.61.0](https://github.com/medialab/xan/releases/tag/0.61.0) |

### Publishing

| Tool | What it does | Version or access |
| --- | --- | --- |
| [D2](https://d2lang.com) | Turn a text outline into an editable architecture diagram. | [0.12.2](https://github.com/d2lang/d2/releases/tag/v0.12.2) |
| [Hugo](https://gohugo.io) | Preview and build a static portfolio or project site. | [0.174.0](https://github.com/gohugoio/hugo/releases/tag/v0.174.0) |
| [mdBook](https://rust-lang.github.io/mdBook/) | Publish a searchable local handbook from Markdown chapters. | [0.5.4](https://github.com/rust-lang/mdBook/releases/tag/v0.5.4) |
| [MuPDF](https://mupdf.com) | Render PDF pages to images and extract embedded artwork. | [1.28.5](https://github.com/ArtifexSoftware/mupdf-downloads/releases/tag/1.28.5) |
| [Notepad++](https://notepad-plus-plus.org) | Edit subtitles and scripts across tabs with regular expressions. | [8.9.9.1](https://github.com/notepad-plus-plus/notepad-plus-plus/releases/tag/v8.9.9.1) |
| [Pandoc](https://pandoc.org) | Convert Markdown notes into documents, HTML or ebooks. | [3.15](https://github.com/jgm/pandoc/releases/tag/3.15) |
| [pdfcpu](https://pdfcpu.io) | Validate, rearrange, watermark and merge PDF pages. | [0.16.4](https://github.com/pdfcpu/pdfcpu/releases/tag/v0.16.4) |
| [Poppler](https://github.com/oschwartz10612/poppler-windows) | Inspect fonts, extract text and split a PDF into page images. | [26.09.0-0](https://github.com/oschwartz10612/poppler-windows/releases/tag/v26.09.0-0) |
| [SumatraPDF](https://www.sumatrapdfreader.org/free-pdf-reader) | Read PDF shot lists, ebooks and storyboard documents. | [3.6.1](https://www.sumatrapdfreader.org/free-pdf-reader) |
| [Typst](https://typst.app) | Typeset production notes and export a print-ready PDF. | [0.15.1](https://github.com/typst/typst/releases/tag/v0.15.1) |

### Files

| Tool | What it does | Version or access |
| --- | --- | --- |
| [bat](https://github.com/sharkdp/bat) | Preview scripts and configuration files with syntax highlighting. | [0.27.0](https://github.com/sharkdp/bat/releases/tag/v0.27.0) |
| [Brotli](https://brotli.org/) | Precompress text and static site assets for web delivery. | [1.2.1](https://github.com/google/brotli/releases/tag/v1.2.1) |
| [Czkawka CLI](https://github.com/qarmin/czkawka) | Find duplicate files. | [12.0.2](https://github.com/qarmin/czkawka/releases/tag/12.0.2) |
| [duf](https://github.com/muesli/duf) | Check free space on each volume before a large export. | [0.9.1](https://github.com/muesli/duf/releases/tag/v0.9.1) |
| [dust](https://github.com/bootandy/dust) | See which folders account for the most space in a project. | [1.2.8](https://github.com/bootandy/dust/releases/tag/v1.2.8) |
| [Everything](https://www.voidtools.com/downloads/) | Search Windows files and folders by name. | [1.4.1.1032](https://www.voidtools.com/downloads/) |
| [fzf](https://junegunn.github.io/fzf/) | Find a filename or clip title by typing a few characters. | [0.77.0](https://github.com/junegunn/fzf/releases/tag/v0.77.0) |
| [LocalSend](https://github.com/localsend/localsend) | Transfer files between devices on a local network. | [1.19.1](https://github.com/localsend/localsend/releases/tag/v1.19.1) |
| [PeaZip](https://github.com/peazip/PeaZip) | Archive manager with bundled 7-Zip command line tools. | [11.5.0](https://github.com/peazip/PeaZip/releases/tag/11.5.0) |
| [qpdf](https://github.com/qpdf/qpdf) | Inspect, merge, split, and repair PDFs. | [12.4.4](https://github.com/qpdf/qpdf/releases/tag/v12.4.4) |
| [rclone](https://github.com/rclone/rclone) | Copy, sync, and verify files across cloud storage providers. | [1.76.1](https://github.com/rclone/rclone/releases/tag/v1.76.1) |
| [restic](https://restic.net/) | Back up project snapshots to a local drive and restore individual files. | [0.20.0](https://github.com/restic/restic/releases/tag/v0.20.0) |
| [Syncthing](https://syncthing.net/) | Keep selected project folders synchronized across paired devices. | [2.2.0](https://github.com/syncthing/syncthing/releases/tag/v2.2.0) |
| [WinMerge](https://winmerge.org) | Compare project folders and merge changes between text files. | [2.16.60.2](https://github.com/WinMerge/winmerge/releases/tag/v2.16.60.2) |
| [Zstandard](https://facebook.github.io/zstd/) | Compress large project data files into Zstandard archives. | [1.6.0](https://github.com/meta/zstd/releases/tag/v1.6.0) |

### Developer

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Biome](https://biomejs.dev/) | Format and check JavaScript and TypeScript for a web project. | [2.6.12](https://github.com/biomejs/biome/releases/tag/%40biomejs%2Fbiome%402.6.12) |
| [delta](https://dandavison.github.io/delta/) | Review highlighted line changes in a Git diff. | [0.26.3](https://github.com/dandavison/delta/releases/tag/0.26.3) |
| [Deno](https://github.com/denoland/deno) | JavaScript runtime used by yt-dlp and standalone tools. | [2.9.10](https://github.com/denoland/deno/releases/tag/v2.9.10) |
| [fd](https://github.com/sharkdp/fd) | Fast file discovery. | [10.5.2](https://github.com/sharkdp/fd/releases/tag/v10.5.2) |
| [Git for Windows (MinGit)](https://git-scm.com/) | Track revisions and work with remote repositories from the command line. | [2.56.1.windows.2](https://github.com/git-for-windows/git/releases/tag/v2.56.1.windows.2) |
| [hyperfine](https://github.com/sharkdp/hyperfine) | Benchmark repeated commands to compare export settings. | [2.0.0](https://github.com/sharkdp/hyperfine/releases/tag/v2.0.0) |
| [jq](https://github.com/jqlang/jq) | Read, filter and transform JSON. | [jq-1.8.2](https://github.com/jqlang/jq/releases/tag/jq-1.8.2) |
| [just](https://just.systems) | Save recurring render and build steps as named recipes. | [1.60.0](https://github.com/casey/just/releases/tag/1.60.0) |
| [Neovim](https://neovim.io/) | Edit code and plain text in a keyboard-driven terminal editor. | [0.13.0](https://github.com/neovim/neovim/releases/tag/v0.13.0) |
| [Node.js LTS](https://nodejs.org/) | Run JavaScript tools and build websites. | [26.15.1](https://nodejs.org/dist/v26.15.1/) |
| [ripgrep](https://github.com/BurntSushi/ripgrep) | Search text across files. | [16.0.0](https://github.com/BurntSushi/ripgrep/releases/tag/16.0.0) |
| [Ruff](https://docs.astral.sh/ruff) | Check and format Python workflow scripts. | [0.17.8](https://github.com/astral-sh/ruff/releases/tag/0.17.8) |
| [sd](https://github.com/chmln/sd) | Replace patterns in text files from a script. | [1.1.0](https://github.com/chmln/sd/releases/tag/v1.1.0) |
| [uv](https://github.com/astral-sh/uv) | Manage isolated Python project environments. | [0.14.0](https://github.com/astral-sh/uv/releases/tag/0.14.0) |
| [Visual Studio Code](https://code.visualstudio.com/) | Portable code editor with isolated settings and extensions. | [1.151.1](https://code.visualstudio.com/) |
| [watchexec](https://watchexec.github.io) | Rerun a build when source files change. | [2.10.0](https://github.com/watchexec/watchexec/releases/tag/v2.10.0) |
| [yq](https://mikefarah.gitbook.io/yq/) | Read and edit YAML settings and structured manifests. | [4.55.1](https://github.com/mikefarah/yq/releases/tag/v4.55.1) |

### Internet

| Tool | What it does | Version or access |
| --- | --- | --- |
| [aria2](https://github.com/aria2/aria2) | Resumable command line downloads. | [release-1.37.0](https://github.com/aria2/aria2/releases/tag/release-1.37.0) |
| [croc](https://github.com/schollz/croc) | Transfer files using a short code. | [11.7.5](https://github.com/schollz/croc/releases/tag/v11.7.5) |

### Education

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Qalculate](https://github.com/Qalculate/qalculate-gtk) | Local calculator, unit conversion and equations. | [5.13.2](https://github.com/Qalculate/qalculate-gtk/releases/tag/v5.13.0) |

## Other resources

The following websites, Python libraries and separate applications are outside the 150. The offline ZIP also includes the five Python libraries and the optional Tripo CLI. Generating assets through Tripo requires an account and may use credits.

### Video

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Adobe After Effects](https://www.adobe.com/products/aftereffects.html) | Composite footage, animate titles and build motion graphics. | Separate |
| [Adobe Premiere Pro](https://www.adobe.com/products/premiere.html) | Edit and finish video timelines. | Separate |
| [DaVinci Resolve](https://www.blackmagicdesign.com/products/davinciresolve) | Timeline editing and finishing. | Separate |
| [FFmpeg documentation](https://ffmpeg.org/documentation.html) | Look up filters, codecs and command options. | Web |
| [Mosh-Pro](https://moshpro.app/) | Glitch and datamosh effects. | Separate |
| [PyAV](https://pyav.org/) | Decode media from Python for timed transcription and frame analysis. | Python · 18.1.1 |
| [Shutter Encoder](https://www.shutterencoder.com/) | Prepare proxies and transcode footage for an editing timeline. | Separate |

### Images

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Coolors](https://coolors.co/) | Palette exploration. | Web |
| [Excalidraw](https://excalidraw.com/) | Sketch diagrams and plans. | Web |
| [Photopea](https://www.photopea.com/) | Browser image editor for layered files and quick edits. | Web |
| [rembg](https://github.com/danielgatis/rembg) | Remove a background locally and save the subject with transparency. | Separate |
| [Squoosh](https://squoosh.app/) | Interactive image compression and format comparison. | Web |

### Audio

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Ableton Live](https://www.ableton.com/live/) | Record, arrange, and mix music. | Separate |
| [AudioSep](https://github.com/Audio-AGI/AudioSep) | Separate sounds from a recording using text descriptions. | Separate |
| [BandLab](https://www.bandlab.com/) | Record vocal takes and compare mixes in a browser. | Web |
| [Equalizer APO](https://sourceforge.net/projects/equalizerapo/) | Apply system-wide audio equalization on Windows. | Separate |
| [Hydrogenaudio Knowledgebase](https://wiki.hydrogenaudio.org/) | Audio format and encoding reference. | Web |
| [librosa](https://librosa.org/) | Measure onsets, tempo and spectral features in recordings. | Separate |
| [MusicKit](https://musickit.jull.dev/) | Browser metronome and musician utilities. | Web |
| [RNNoise](https://github.com/xiph/rnnoise) | Suppress background noise in live speech. | Separate |
| [Shure MOTIV Mix](https://www.shure.com/en-US/products/software/motiv-mix) | Microphone recording and input setup. | Separate |
| [SoundFile](https://python-soundfile.readthedocs.io/) | Read and write WAV and FLAC samples from Python. | Separate |
| [Tone Generator](https://www.szynalski.com/tone-generator/) | Browser test tone generator. | Web |
| [Tunebat](https://tunebat.com/) | Look up song tempo and key. | Web |

### Restoration

| Tool | What it does | Version or access |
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

### 3D

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Tripo CLI](https://studio.tripo3d.ai/cli) | Generate 3D assets from a prompt or image with a Tripo account. | Separate · 0.11.6 |
| [Unreal Engine](https://www.unrealengine.com/) | Build gameplay, stage practice duels and capture in-engine footage. | Separate |

### Gaming

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Backloggd](https://www.backloggd.com/) | Game backlog and personal tracking. | Web |
| [DoesItPlay?](https://www.doesitplay.org/) | Offline play and preservation compatibility lookup. | Web |
| [HWMonitor](https://www.cpuid.com/softwares/hwmonitor.html) | Read hardware temperatures, voltages, and fan speeds. | Separate |
| [IGDB](https://www.igdb.com/) | Game metadata lookup. | Web |
| [MSI Afterburner](https://www.msi.com/Landing/afterburner/graphics-cards) | Monitor and tune graphics cards. | Separate |
| [OpenCritic](https://opencritic.com/) | Game review aggregation. | Web |
| [SteamDB Ratings](https://steamdb.info/stats/gameratings/) | Steam rating and game lookup. | Web |

### Analysis

| Tool | What it does | Version or access |
| --- | --- | --- |
| [NumPy](https://numpy.org/) | Work with audio samples and arrays of image pixels. | Python · 2.6.0 |
| [NVIDIA ICAT](https://www.nvidia.com/en-us/geforce/technologies/icat/) | Align images or videos and compare the same detail at high magnification. | Separate |
| [OpenCV](https://opencv.org/) | Process images and video with computer vision. | Python · 5.1.0.95 |
| [Pillow](https://python-pillow.github.io/) | Poster images and contact sheets. | Python · 13.0.0 |
| [SciPy](https://scipy.org/) | Filter audio, resample signals and compare measurements. | Separate |
| [Windows OCR](https://learn.microsoft.com/en-us/uwp/api/windows.media.ocr.ocrengine) | Recognize text in images with the Windows OCR API. | Separate |

### Developer

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Can I Use?](https://caniuse.com/) | Browser feature compatibility. | Web |
| [Claude](https://claude.ai/) | Review project material and iterate on code. | Web |
| [CodePen](https://codepen.io/) | Browser code experiments. | Web |
| [Codex](https://openai.com/codex/) | Edit project files, run builds and test changes. | Separate |
| [CyberChef](https://gchq.github.io/CyberChef/) | Data encoding and transformation workbench. | Web |
| [DevDocs](https://devdocs.io/) | Searchable programming documentation. | Web |
| [GitHub](https://github.com/) | Publish source, track revisions and share releases. | Web |
| [Google Antigravity](https://antigravity.google/) | Develop and test local projects with coding agents. | Separate |
| [Google Colab](https://colab.research.google.com/) | Run training notebooks on hosted GPUs. | Web |
| [Google Colab CLI](https://github.com/googlecolab/google-colab-cli) | Manage remote notebook sessions from the command line. | Separate · 0.8.1 |
| [Python](https://www.python.org/) | Run Python programs. | Separate |
| [regex101](https://regex101.com/) | Regular expression testing. | Web |

### Internet

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Cloudflare Speed Test](https://speed.cloudflare.com/) | Interactive connection measurements. | Web |
| [curl](https://curl.se/) | Transfer data from the command line. | Separate |
| [FAST.com](https://fast.com/) | Quick connection speed check. | Web |
| [GlobalPing](https://globalping.io/) | Network reachability checks. | Web |
| [MxToolbox](https://mxtoolbox.com/) | DNS and mail diagnostics. | Web |
| [OpenSSH](https://github.com/PowerShell/Win32-OpenSSH) | Connect to remote machines over SSH. | Separate |

### Education

| Tool | What it does | Version or access |
| --- | --- | --- |
| [Desmos](https://www.desmos.com/) | Interactive graphing. | Web |
| [GeoGebra](https://www.geogebra.org/) | Geometry and math visualization. | Web |
| [ResearchRabbit](https://www.researchrabbit.ai/) | Explore related research papers. | Web |
| [Wiktionary](https://www.wiktionary.org/) | Dictionary and language reference. | Web |
| [Wolfram Alpha](https://www.wolframalpha.com/) | Computational reference. | Web |
| [ZoteroBib](https://zbib.org/) | Generate bibliographies from source details. | Web |

### Windows

| Tool | What it does | Version or access |
| --- | --- | --- |
| [WinUtil](https://github.com/ChrisTitusTech/winutil) | Review and apply Windows settings with Chris Titus Tech’s utility. | Separate |

### Transcription

| Tool | What it does | Version or access |
| --- | --- | --- |
| [faster-whisper](https://github.com/SYSTRAN/faster-whisper) | Transcribe speech with word timestamps. | Python · 1.2.1 |

## Runtimes

| Tool | What it does | Version or access |
| --- | --- | --- |
| [.NET Desktop Runtime](https://dotnet.microsoft.com/en-us/download/dotnet/11.0) | Supply the Windows desktop libraries used by CapFrameX. | [11.0.1](https://dotnet.microsoft.com/en-us/download/dotnet/11.0) |
| [.NET Runtime](https://dotnet.microsoft.com/en-us/download/dotnet/11.0) | Run the copy of .NET used by CapFrameX. | [11.0.1](https://dotnet.microsoft.com/en-us/download/dotnet/11.0) |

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
