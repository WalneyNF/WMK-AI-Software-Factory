$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
function Find-Python {
    foreach ($name in @('py.exe','python.exe')) {
        $cmd = Get-Command $name -ErrorAction SilentlyContinue
        if (-not $cmd) { continue }
        if ($cmd.Source -like '*\Microsoft\WindowsApps\*') { continue }
        $prefix = if ($name -eq 'py.exe') { @('-3') } else { @() }
        & $cmd.Source @prefix -c "import sys; sys.exit(0 if sys.version_info >= (3,11) else 1)" 2>$null
        if ($LASTEXITCODE -eq 0) { return @{exe=$cmd.Source; prefix=$prefix} }
    }
}
try {
    $python = Find-Python
    if (-not $python) {
        $winget = Get-Command winget.exe -ErrorAction SilentlyContinue
        if (-not $winget) { throw 'Python 3.11+ ausente e winget indisponivel. Instale Python pelo site python.org e execute novamente.' }
        Write-Host 'Instalando Python 3.12 pelo Windows Package Manager...'
        & $winget.Source install --id Python.Python.3.12 --exact --scope user --accept-package-agreements --accept-source-agreements
        $env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User') + ';' + $env:Path
        $python = Find-Python
        if (-not $python) {
            $local = Join-Path $env:LOCALAPPDATA 'Programs\Python\Python312\python.exe'
            if (Test-Path -LiteralPath $local) { $python = @{exe=$local;prefix=@()} }
        }
        if (-not $python) { throw 'Python nao localizado apos instalacao. Feche e abra o BAT novamente.' }
    }
    Add-Type -AssemblyName System.Windows.Forms
    $dialog = New-Object System.Windows.Forms.OpenFileDialog
    $dialog.Title = 'WMK - Selecione o CSV de futebol'
    $dialog.Filter = 'Arquivos CSV (*.csv)|*.csv'
    $dialog.InitialDirectory = $PSScriptRoot
    if ($dialog.ShowDialog() -ne [System.Windows.Forms.DialogResult]::OK) { exit 0 }
    $prefix = $python.prefix
    $exe = $python.exe
    Write-Host 'Analisando CSV...'
    & $exe @prefix (Join-Path $PSScriptRoot 'analise.py') $dialog.FileName --saida (Join-Path $PSScriptRoot 'relatorio.json')
    if ($LASTEXITCODE -ne 0) { throw "Analise retornou codigo $LASTEXITCODE." }
    Start-Process notepad.exe -ArgumentList ('"' + (Join-Path $PSScriptRoot 'relatorio.json') + '"')
    Write-Host 'Relatorio aberto. Pressione Enter para fechar.'
    Read-Host | Out-Null
} catch {
    Write-Host $_.Exception.Message -ForegroundColor Red
    exit 1
}
