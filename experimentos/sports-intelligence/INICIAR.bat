@echo off
setlocal
cd /d "%~dp0"
title WMK Sports Intelligence
powershell.exe -NoProfile -STA -File "%~dp0iniciar.ps1"
if errorlevel 1 (
 echo Falha. Consulte a mensagem acima.
 pause
 exit /b 1
)
exit /b 0
