@echo off
setlocal
cd /d "%~dp0"
title WMK AI Software Factory - Teste local
call AMBIENTE-WMK.bat || goto erro
echo [1/4] Preparando Node.js e pnpm...
call PREPARAR-WMK.bat || goto erro
echo [2/4] Instalando ou sincronizando dependencias...
call pnpm install --frozen-lockfile || goto erro
echo [3/4] Validando catalogo WMK...
node wmk\validar.mjs || goto erro
echo [4/4] Iniciando servidor Vite e aplicativo Electron...
call pnpm dev
if errorlevel 1 goto erro
exit /b 0
:erro
echo Falha no teste. Confira a mensagem original acima.
powershell.exe -NoProfile -File "%~dp0wmk\discos.ps1"
pause
exit /b 1
