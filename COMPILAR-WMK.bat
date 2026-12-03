@echo off
setlocal
cd /d "%~dp0"
call DIAGNOSTICO-WMK.bat || exit /b 1
call pnpm build
exit /b %errorlevel%
