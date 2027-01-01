# Konr Wings

[Download Konr Wings for Windows x64](https://raw.githubusercontent.com/yandleyick/candlestick-creator-toolkit/main/downloads/konr-wings.zip)

Extract the ZIP and double-click `Konr Wings.exe`. The wings appear at the center of the Overwatch window while it has focus. Move the game to another monitor and the overlay follows automatically. If the window spans two screens, its center determines which display supplies the scale and HDR settings. Switching away from the game hides the wings.

If you are upgrading from an earlier build, choose **Exit** from its system tray menu before opening the new EXE. The download also includes the Rainbow and Deep Black transparent PNGs.

| Control | Action |
| --- | --- |
| Ctrl + Alt + W | Switch between Rainbow and Deep Black. |
| Ctrl + Alt + H | Hide or show the wings. |
| Konr Wings system tray icon | Choose **Deep Black** or **Rainbow** directly, or exit the overlay. |

Konr Wings remembers the last color you selected.

## If the wings are missing

Hover over the tray icon to check the [overlay status](overlay.cpp).

| Tray message | What to check |
| --- | --- |
| **Hidden** | Choose **Show wings** in the tray menu or press **Ctrl + Alt + H**. |
| **Waiting for Overwatch** | Return to the game. The overlay follows the foreground window for `Overwatch.exe`. |
| **Rainbow**, **HDR Rainbow** or **Deep Black** | The overlay has found the game. Try the other color against a light or dark background. |

If a shortcut is unavailable, use the same action in the tray menu. To check monitor switching, move the game to the other screen and give it focus again.

## Build from source

Run these commands in PowerShell from this directory with Zig 0.14.1 on your PATH and the .NET Framework C# compiler installed. The first two commands build and run the [reticle generator](MakeReticles.cs) to produce the texture and both PNGs. The last two compile the [Windows resources](overlay.rc) and build the Windows x64 executable.

```powershell
& "$env:WINDIR\Microsoft.NET\Framework64\v4.0.30319\csc.exe" /nologo /r:System.Drawing.dll MakeReticles.cs
.\MakeReticles.exe wings.rgba .
zig rc /fo overlay.res overlay.rc
zig c++ overlay.cpp overlay.res -target x86_64-windows-gnu -std=c++17 -O2 -s '-Wl,--subsystem,windows' -municode -ld3d11 -ldxgi -ldcomp -luuid -lole32 -lshell32 -ladvapi32 -luser32 -o 'Konr Wings.exe'
```
