$ErrorActionPreference='Stop'
$root=Split-Path -Parent $PSScriptRoot
$dest=Join-Path $root '.wmk-tools\pnpm-bin'
$arch=if($env:PROCESSOR_ARCHITECTURE -eq 'ARM64' -or $env:PROCESSOR_ARCHITEW6432 -eq 'ARM64'){'arm64'}else{'x64'}
$hashes=@{x64='6f0f38e917c8ce76ef31db528c357e2bfa354a1bcb16464e3cdec39e6530d784';arm64='97f707ce677b7591bad9d95c1f74635b5b2b9468da92ef94d426db4453524357'}
$exe=Join-Path $dest 'pnpm.exe'
if(Test-Path $exe){try{if((& $exe --version) -eq '12.14.0'){exit 0}}catch{}}
New-Item -ItemType Directory -Force $dest | Out-Null
$tmp=Join-Path $dest ('download-'+[guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory $tmp | Out-Null
try{
 [Net.ServicePointManager]::SecurityProtocol=[Net.SecurityProtocolType]::Tls12
 $zip=Join-Path $tmp 'pnpm.zip'
 $url="https://github.com/pnpm/pnpm/releases/download/v12.14.0/pnpm-win32-$arch.zip"
 Write-Host "Baixando pnpm portatil oficial 12.14.0 ($arch)..."
 Invoke-WebRequest -UseBasicParsing -Uri $url -OutFile $zip
 if((Get-FileHash $zip -Algorithm SHA256).Hash -ne $hashes[$arch]){throw 'SHA256 do pacote pnpm nao confere.'}
 Expand-Archive -LiteralPath $zip -DestinationPath $tmp
 $binary=Get-ChildItem -LiteralPath $tmp -Recurse -File -Filter pnpm.exe | Select-Object -First 1
 if(-not $binary){throw 'pnpm.exe ausente no pacote oficial.'}
 Copy-Item -LiteralPath $binary.FullName -Destination $exe -Force
 if((& $exe --version) -ne '12.14.0'){throw 'Falha ao executar pnpm portatil.'}
}finally{Remove-Item -LiteralPath $tmp -Recurse -Force -ErrorAction SilentlyContinue}
