@echo off
setlocal
cd /d "%~dp0"
title WMK Applied Intelligence
where py >nul 2>&1
if not errorlevel 1 (
 py -3 -c "import sys;sys.exit(sys.version_info < (3,11))" >nul 2>&1
 if not errorlevel 1 goto launcher
)
where python >nul 2>&1
if not errorlevel 1 (
 python -c "import sys;sys.exit(sys.version_info < (3,11))" >nul 2>&1
 if not errorlevel 1 goto python
)
where winget >nul 2>&1
if errorlevel 1 goto missing
echo Instalando Python 3.12...
winget install --id Python.Python.3.12 --exact --scope user --accept-package-agreements --accept-source-agreements
if exist "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" (
 "%LOCALAPPDATA%\Programs\Python\Python312\python.exe" server.py
 goto done
)
:missing
echo Python 3.11+ nao encontrado. Se acabou de instalar, abra este BAT novamente.
pause
exit /b 1
:launcher
py -3 server.py
goto done
:python
python server.py
:done
set "RC=%ERRORLEVEL%"
pause
exit /b %RC%
