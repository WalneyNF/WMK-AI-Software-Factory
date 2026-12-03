$ErrorActionPreference = 'Continue'
Write-Host ""
Write-Host "=== UNIDADES DE ARMAZENAMENTO (GiB) ===" -ForegroundColor Cyan
Get-PSDrive -PSProvider FileSystem | Where-Object { $null -ne $_.Free -and $null -ne $_.Used } | Select-Object Name,Root,@{n='Total';e={[math]::Round(($_.Used+$_.Free)/1GB,2)}},@{n='Usado';e={[math]::Round($_.Used/1GB,2)}},@{n='Livre';e={[math]::Round($_.Free/1GB,2)}} | Format-Table -AutoSize
Write-Host "Projeto: $env:WMK_PROJECT"
Write-Host "Temporarios: $env:TEMP"
Write-Host "Cache npm: $env:npm_config_cache"
Write-Host "Cache Electron: $env:ELECTRON_CACHE"
Write-Host "Cache builder: $env:ELECTRON_BUILDER_CACHE"
Write-Host "Dados WMK: $env:PIBOT_DATA_DIR"
Write-Host "Store pnpm: .pnpm-store (na pasta do projeto)"
Write-Host "Nenhum limite minimo artificial de espaco e aplicado por este BAT."
