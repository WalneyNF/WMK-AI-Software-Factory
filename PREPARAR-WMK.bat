@echo off
rem Sem SETLOCAL: o PATH precisa ser herdado pelo BAT chamador.
cd /d "%~dp0"
if not defined WMK_PROJECT call AMBIENTE-WMK.bat
if errorlevel 1 exit /b 1
set "WMK_TOOLS=%~dp0.wmk-tools"
if exist "%WMK_TOOLS%\node\node.exe" set "PATH=%WMK_TOOLS%\node;%PATH%"
where node >nul 2>&1
if errorlevel 1 goto instalar_node
node -e "const [a,b]=process.versions.node.split('.').map(Number);if(!((a===22&&b>=12)||a===24||a>=26))process.exit(1)"
if errorlevel 1 goto instalar_node
where npm.cmd >nul 2>&1
if errorlevel 1 goto instalar_node
goto node_ok
:instalar_node
echo [WMK] Instalando Node.js portatil...
powershell.exe -NoProfile -ExecutionPolicy RemoteSigned -File "%~dp0wmk\preparar-node.ps1"
if errorlevel 1 goto erro
set "PATH=%WMK_TOOLS%\node;%PATH%"
:node_ok
node --version || goto erro
call npm.cmd --version || goto erro
set "PATH=%WMK_TOOLS%\pnpm\node_modules\.bin;%PATH%"
set "WMK_PNPM_VERSION="
for /f "delims=" %%V in ('pnpm --version 2^>nul') do set "WMK_PNPM_VERSION=%%V"
if "%WMK_PNPM_VERSION%"=="12.14.0" goto pronto
echo [WMK] Instalando pnpm 12.14.0 localmente...
if not exist "%WMK_TOOLS%\pnpm" mkdir "%WMK_TOOLS%\pnpm"
call npm.cmd install --prefix "%WMK_TOOLS%\pnpm" --no-audit --no-fund --registry=https://registry.npmjs.org pnpm@12.14.0
if errorlevel 1 goto erro
set "PATH=%WMK_TOOLS%\pnpm\node_modules\.bin;%PATH%"
set "WMK_PNPM_VERSION="
for /f "delims=" %%V in ('pnpm --version 2^>nul') do set "WMK_PNPM_VERSION=%%V"
if not "%WMK_PNPM_VERSION%"=="12.14.0" goto erro
:pronto
echo [WMK] pnpm %WMK_PNPM_VERSION% pronto.
exit /b 0
:erro
echo [WMK] Falha ao preparar Node ou pnpm. Confira a mensagem anterior, internet e espaco em disco.
exit /b 1
