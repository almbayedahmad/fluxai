$ErrorActionPreference="Stop"
$Root = Split-Path $PSScriptRoot -Parent
$InputDir = Join-Path $Root "arichtektur"
$render = Join-Path $PSScriptRoot "render_diagrams.ps1"

# بناء أولي
& $render -InputDir $InputDir -OutFormat both

# مراقبة التغييرات
$fsw = New-Object IO.FileSystemWatcher $InputDir, "*.mmd"; $fsw.IncludeSubdirectories=$true; $fsw.EnableRaisingEvents=$true
$action = {
  Start-Sleep -Milliseconds 300
  & $using:render -InputDir $using:InputDir -OutFormat both
}
Register-ObjectEvent $fsw Changed -Action $action | Out-Null
Register-ObjectEvent $fsw Created -Action $action | Out-Null
Register-ObjectEvent $fsw Renamed -Action $action | Out-Null

Write-Host "👀 Watching $InputDir — اضغط Ctrl+C للإيقاف"
while ($true) { Start-Sleep 1 }
