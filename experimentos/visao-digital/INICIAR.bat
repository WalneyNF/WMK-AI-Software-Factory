@echo off
setlocal
cd /d "%~dp0"
where py >nul 2>&1 || (echo Instale Python 3.11 ou 3.12 com o launcher py. & pause & exit /b 1)
if not exist .venv\Scripts\python.exe (
  py -3.12 -m venv .venv || py -3.11 -m venv .venv || goto erro
)
.venv\Scripts\python.exe -m pip install -r requirements.txt || goto erro
start "" "http://127.0.0.1:8765"
.venv\Scripts\python.exe server.py
if errorlevel 1 goto erro
exit /b 0
:erro
echo Falha na inicializacao. Confira a mensagem acima.
pause
exit /b 1
