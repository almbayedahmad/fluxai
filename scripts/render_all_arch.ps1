param([string[]]$Dirs = @(".\Architecture",".\arichtektur"))
$ErrorActionPreference="Stop"
$render = Join-Path $PSScriptRoot "render_diagrams.ps1"
foreach($d in $Dirs){ if(Test-Path $d){ powershell -ExecutionPolicy Bypass -File $render -InputDir $d -OutFormat svg } }
$opened = $false
foreach($d in $Dirs){
  if(Test-Path $d){
    Get-ChildItem $d -Filter *.svg -File | Where-Object { $_.Name -notmatch '\.raw\.svg$' } |
      ForEach-Object { Start-Process $_.FullName; $opened=$true }
  }
}
if(-not $opened){ Write-Host "No diagrams found." -ForegroundColor Yellow }
