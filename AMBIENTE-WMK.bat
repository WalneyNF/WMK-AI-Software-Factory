@echo off
rem Chamador usa SETLOCAL; variaveis somente nesta sessao.
cd /d "%~dp0"
set "WMK_PROJECT=%~dp0"
if exist "%~dp0WMK-LOCAL.bat" call "%~dp0WMK-LOCAL.bat"
if not defined WMK_CACHE_ROOT set "WMK_CACHE_ROOT=%~dp0.wmk-cache"
if not defined PIBOT_DATA_DIR set "PIBOT_DATA_DIR=%LOCALAPPDATA%\WMK-AI-Software-Factory\data"
if not exist "%WMK_CACHE_ROOT%\temp" mkdir "%WMK_CACHE_ROOT%\temp"
if not exist "%WMK_CACHE_ROOT%\temp" exit /b 1
set "TEMP=%WMK_CACHE_ROOT%\temp"
set "TMP=%TEMP%"
set "npm_config_cache=%WMK_CACHE_ROOT%\npm"
set "ELECTRON_CACHE=%WMK_CACHE_ROOT%\electron"
set "ELECTRON_BUILDER_CACHE=%WMK_CACHE_ROOT%\electron-builder"
set "PIP_CACHE_DIR=%WMK_CACHE_ROOT%\pip"
powershell.exe -NoProfile -File "%~dp0wmk\discos.ps1"
exit /b 0
