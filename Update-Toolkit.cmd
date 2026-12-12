@echo off
setlocal
set "KIT=%~dp0"
set "TARGET=D:\Tools\FMHy_Toolkit"
if not "%~1"=="" set "TARGET=%~f1"
if not exist "%KIT%scripts\update_fmhy.py" (
    echo Keep this launcher with the full creator toolkit repository.
    goto failed
)
if not exist "%TARGET%\evidence\tool-paths.json" (
    echo No existing toolkit at "%TARGET%".
    echo Use scripts\install_windows.py for a new installation.
    goto failed
)
set "RUNTIME=%USERPROFILE%\.cache\codex-runtimes\codex-primary-runtime\dependencies"
if exist "%RUNTIME%\native\powershell\pwsh.exe" set "PATH=%RUNTIME%\native\powershell;%PATH%"
if exist "%RUNTIME%\python\python.exe" set "PATH=%RUNTIME%\python;%PATH%"
if exist "%KIT%.venv\Scripts\python.exe" set "PATH=%KIT%.venv\Scripts;%PATH%"
set "CACHE=%KIT%downloads\windows"
if exist "%KIT%..\downloads\ffmpeg-9.1-full_build.7z" set "CACHE=%KIT%..\downloads"
echo Installing the verified portable release to "%TARGET%".
echo Existing builds will remain available.
python -I -c "import sys; sys.exit(sys.version_info < (3,11))"
if errorlevel 1 (
    echo Python 3.11 or newer is required. See docs\SETUP.md.
    goto failed
)
python -B "%KIT%scripts\update_fmhy.py" --root "%TARGET%" --cache "%CACHE%" --models
if errorlevel 1 goto failed
set "CREATOR_TOOLKIT_ROOT=%TARGET%"
python -B "%KIT%scripts\toolkit_runtime.py" ffmpeg -version
if errorlevel 1 goto failed
echo Update complete. Restart open toolkit apps to load the new versions.
if "%~1"=="" pause
exit /b 0
:failed
echo Update did not complete. Review the message above.
if "%~1"=="" pause
exit /b 1
