$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$tools = Join-Path $root '.wmk-tools'
$target = Join-Path $tools 'node'
$version = (Get-Content -LiteralPath (Join-Path $root '.nvmrc') -Raw).Trim()
if ($version -notmatch '^\d+\.\d+\.\d+$') { throw 'Versao Node invalida em .nvmrc' }
if (-not [Environment]::Is64BitOperatingSystem) { throw 'Windows 64 bits necessario.' }
$arch = if ($env:PROCESSOR_ARCHITECTURE -eq 'ARM64' -or $env:PROCESSOR_ARCHITEW6432 -eq 'ARM64') { 'arm64' } else { 'x64' }
$exe = Join-Path $target 'node.exe'
if ((Test-Path -LiteralPath $exe) -and (Test-Path -LiteralPath (Join-Path $target 'npm.cmd'))) {
    $actual = & $exe --version
    if ($LASTEXITCODE -eq 0 -and $actual -eq "v$version") { exit 0 }
}
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
New-Item -ItemType Directory -Force -Path $tools | Out-Null
$name = "node-v$version-win-$arch"
$base = "https://nodejs.org/dist/v$version"
$temp = Join-Path $tools ("download-" + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $temp | Out-Null
try {
    Write-Host "Baixando Node.js $version ($arch) do site oficial..."
    $zip = Join-Path $temp "$name.zip"
    $checks = Join-Path $temp 'SHASUMS256.txt'
    Invoke-WebRequest -UseBasicParsing -Uri "$base/$name.zip" -OutFile $zip
    Invoke-WebRequest -UseBasicParsing -Uri "$base/SHASUMS256.txt" -OutFile $checks
    $line = Get-Content -LiteralPath $checks | Where-Object { $_ -match ("^[a-fA-F0-9]{64}\s+\*?" + [regex]::Escape("$name.zip") + "$") } | Select-Object -First 1
    if (-not $line) { throw 'Checksum oficial nao encontrado.' }
    $expected = ($line -split '\s+')[0]
    if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne $expected) { throw 'SHA-256 do Node nao confere.' }
    Expand-Archive -LiteralPath $zip -DestinationPath $temp
    $source = Join-Path $temp $name
    if (-not (Test-Path -LiteralPath (Join-Path $source 'node.exe'))) { throw 'Pacote Node incompleto.' }
    if (Test-Path -LiteralPath $target) { Remove-Item -LiteralPath $target -Recurse -Force }
    Move-Item -LiteralPath $source -Destination $target
    Write-Host 'Node portatil instalado.'
} finally {
    Remove-Item -LiteralPath $temp -Recurse -Force -ErrorAction SilentlyContinue
}
