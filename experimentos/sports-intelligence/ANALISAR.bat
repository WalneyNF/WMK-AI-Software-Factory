@echo off
setlocal
cd /d "%~dp0"
if "%~1"=="" goto escolher
set "ARQUIVO=%~1"
goto executar
:escolher
set /p "ARQUIVO=Informe o caminho do CSV (sem aspas): "
:executar
if not exist "%ARQUIVO%" (echo CSV nao encontrado. & pause & exit /b 1)
py -3 analise.py "%ARQUIVO%"
pause
