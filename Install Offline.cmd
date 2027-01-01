@echo off
setlocal EnableExtensions DisableDelayedExpansion
pushd "%~dp0" || exit /b 1
if not exist "python\python.exe" (
    echo This is the source folder. To prepare the full offline ZIP, run python scripts\build_offline.py on a connected Windows PC.
    goto failed
)
echo Installing 150 tools to the apps folder. Please leave this window open.
set "HF_HUB_OFFLINE=1"
set "PIP_NO_INDEX=1"
"python\python.exe" -E -s -B -u "scripts\install_windows.py" --offline --cache "downloads\windows" --models --tripo
if errorlevel 1 goto failed
echo Installation complete. Open apps\Start Here.html or apps\Launch.
popd
if /I not "%~1"=="--quiet" pause
exit /b 0
:failed
echo Setup could not finish. See the message above.
popd
if /I not "%~1"=="--quiet" pause
exit /b 1
