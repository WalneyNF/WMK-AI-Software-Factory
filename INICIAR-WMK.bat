@echo off
setlocal
cd /d "%~dp0"
call AMBIENTE-WMK.bat || exit /b 1
call PREPARAR-WMK.bat || exit /b 1
if not exist "node_modules\.pnpm" (
  call pnpm install --frozen-lockfile || exit /b 1
)
call pnpm dev
exit /b %errorlevel%
