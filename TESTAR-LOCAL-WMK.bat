@echo off
setlocal
cd /d "%~dp0"
title WMK AI Software Factory - Teste local
echo [1/4] Preparando Node.js e pnpm...
call PREPARAR-WMK.bat || goto erro
echo [2/4] Instalando ou sincronizando dependencias...
call pnpm install --frozen-lockfile || goto erro
echo [3/4] Validando catalogo WMK...
node wmk\validar.mjs || goto erro
echo [4/4] Iniciando servidor Vite e aplicativo Electron...
set "PIBOT_DATA_DIR=%LOCALAPPDATA%\WMK-AI-Software-Factory\data"
call pnpm dev
if errorlevel 1 goto erro
exit /b 0
:erro
echo Falha no teste. Confira a mensagem acima.
pause
exit /b 1
