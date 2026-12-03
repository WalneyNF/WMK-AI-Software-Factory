@echo off
setlocal
cd /d "%~dp0"
call AMBIENTE-WMK.bat || exit /b 1
call PREPARAR-WMK.bat || exit /b 1
call pnpm install --frozen-lockfile || exit /b 1
call pnpm build
exit /b %errorlevel%
