@echo off
setlocal
cd /d "%~dp0"
node wmk\validar.mjs
exit /b %errorlevel%
