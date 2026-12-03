@echo off
setlocal
cd /d "%~dp0"
call DIAGNOSTICO-WMK.bat || exit /b 1
set "PIBOT_DATA_DIR=%LOCALAPPDATA%\WMK-AI-Software-Factory\data"
call pnpm dev
exit /b %errorlevel%
