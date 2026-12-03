@echo off
setlocal
cd /d "%~dp0"
call PREPARAR-WMK.bat || exit /b 1
if not exist "node_modules\.pnpm" (
  call pnpm install --frozen-lockfile || exit /b 1
)
set "PIBOT_DATA_DIR=%LOCALAPPDATA%\WMK-AI-Software-Factory\data"
call pnpm dev
exit /b %errorlevel%
