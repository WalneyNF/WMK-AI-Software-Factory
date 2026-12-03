@echo off
setlocal
cd /d "%~dp0"
where node >nul 2>&1 || (echo Node ausente & exit /b 1)
node -e "const [a,b]=process.versions.node.split('.').map(Number);if(!((a===22&&b>=12)||a===24||a>=26))process.exit(1)" || (echo Node incompativel & exit /b 1)
where pnpm >nul 2>&1 || (echo pnpm ausente & exit /b 1)
call pnpm --version || exit /b 1
node --version
echo Verifique pnpm 12.14.0 e espaco livre antes de instalar.
exit /b 0
