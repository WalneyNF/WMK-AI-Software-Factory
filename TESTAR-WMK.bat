@echo off
setlocal
cd /d "%~dp0"
call PREPARAR-WMK.bat || exit /b 1
node wmk\validar.mjs
exit /b %errorlevel%
