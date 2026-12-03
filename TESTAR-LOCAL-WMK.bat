@echo off
setlocal
cd /d "%~dp0"
title WMK AI Software Factory - Teste local
call DIAGNOSTICO-WMK.bat
if errorlevel 1 goto erro
echo [1/3] Verificando e sincronizando dependencias...
call pnpm install --frozen-lockfile
if errorlevel 1 goto erro
echo [2/3] Validando catalogo WMK...
call TESTAR-WMK.bat
if errorlevel 1 goto erro
echo [3/3] Iniciando servidor de desenvolvimento e Electron...
call INICIAR-WMK.bat
if errorlevel 1 goto erro
exit /b 0
:erro
echo Falha no teste. Confira a mensagem acima.
pause
exit /b 1
