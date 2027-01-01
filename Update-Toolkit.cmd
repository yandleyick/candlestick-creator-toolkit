@echo off
setlocal EnableExtensions DisableDelayedExpansion
set "KIT=%~dp0"
set "TARGET=D:\Tools\FMHy_Toolkit"
if not "%~1"=="" set "TARGET=%~f1"
set "LOG=%TEMP%\Candlestick-Toolkit-Update.log"
set "OFFLINE="
echo Candlestick Creator Toolkit - update
echo Target: "%TARGET%"
> "%LOG%" echo Toolkit update started %DATE% %TIME%
if not exist "%TARGET%\evidence\tool-paths.json" (
    echo No existing toolkit at "%TARGET%".
    echo Use scripts\install_windows.py for a new installation.
    goto failed
)
pushd "%SystemRoot%\System32" || goto failed
set "RUNTIME=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies"
if exist "%RUNTIME%\native\powershell\pwsh.exe" set "PATH=%RUNTIME%\native\powershell;%PATH%"
set "PYTHON=python.exe"
if exist "%RUNTIME%\python\python.exe" set "PYTHON=%RUNTIME%\python\python.exe"
if exist "%KIT%scripts\update_fmhy.py" if exist "%KIT%.venv\Scripts\python.exe" set "PYTHON=%KIT%.venv\Scripts\python.exe"
if exist "%KIT%scripts\update_fmhy.py" if exist "%KIT%python\python.exe" (
    set "PYTHON=%KIT%python\python.exe"
    set "OFFLINE=--offline"
)
"%PYTHON%" -I -c "import sys; sys.exit(sys.version_info < (3,11))" 2>> "%LOG%"
if errorlevel 1 (
    echo Python 3.11 or newer is required. See docs\SETUP.md.
    goto stopped
)
if exist "%KIT%scripts\update_fmhy.py" if exist "%KIT%catalog\fmhy-package-lock.json" goto ready

rem A browser can save the CMD alone. Only accept the exact verified release
rem helpers and manifests when discovering a local copy outside this folder.
echo Locating the verified offline installer on D: ...
set "KIT="
set "FILES=scripts/update_fmhy.py scripts/install_windows.py scripts/toolkit_runtime.py scripts/windows_shortcuts.py catalog/fmhy-package-lock.json catalog/restoration-downloads.json scripts/tool_list.py catalog/tools.json optional/tripo/package.json optional/tripo/package-lock.json"
set "DIGEST=c11e81f8e1f719f51aef8c067d2640cc96e5dac1360254b07b2292c90b767ec1"
for /d %%D in ("D:\CODEX\????-??-??") do (
    for /d %%W in ("%%~fD\*") do (
        if not defined KIT if exist "%%~fW\TOOLKIT\downloads\windows\ffmpeg-9.1-full_build.7z" (
            "%PYTHON%" -I -c "import hashlib, pathlib, sys; root=pathlib.Path(sys.argv[1]); sha=hashlib.sha256; hashes=[sha((root/p).read_bytes()).digest() for p in sys.argv[2].split()]; sys.exit(sha(b''.join(hashes)).hexdigest()!=sys.argv[3])" "%%~fW\TOOLKIT" "%FILES%" "%DIGEST%" 2>> "%LOG%"
            if not errorlevel 1 set "KIT=%%~fW\TOOLKIT\"
        )
    )
)
if not defined KIT (
    echo Could not find a matching offline copy. Extract the full toolkit and run its launcher.
    echo https://github.com/yandleyick/candlestick-creator-toolkit/archive/refs/heads/main.zip
    goto stopped
)
set "OFFLINE=--offline"

:ready
set "CACHE=%KIT%downloads\windows"
echo Source: "%KIT%"
echo Checking the packages, installing them and testing FFmpeg. This may take a few minutes.
echo Existing builds will remain available.
"%PYTHON%" -E -s -B -u "%KIT%scripts\update_fmhy.py" --root "%TARGET%" --cache "%CACHE%" --models %OFFLINE% 2>> "%LOG%"
if errorlevel 1 goto stopped
set "CREATOR_TOOLKIT_ROOT=%TARGET%"
"%PYTHON%" -E -s -B "%KIT%scripts\toolkit_runtime.py" ffmpeg -version >> "%LOG%" 2>&1
if errorlevel 1 goto stopped
findstr /B /C:"ffmpeg version 9.1-" "%LOG%"
if errorlevel 1 goto stopped
popd
echo Update complete. FFmpeg 9.1 is active. Restart open toolkit apps to use the new versions.
if "%~1"=="" pause
exit /b 0
:stopped
popd
:failed
echo Update did not complete. Details are in "%LOG%".
if exist "%LOG%" type "%LOG%"
if "%~1"=="" pause
exit /b 1
