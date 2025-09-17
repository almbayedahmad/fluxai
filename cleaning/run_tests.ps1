param()
$ErrorActionPreference="Stop"
$Venv = if ($env:VENV_FLUX) { $env:VENV_FLUX } else { "C:\venvs\flux" }
$Py   = Join-Path $Venv "Scripts\python.exe"
if (-not (Test-Path "tests")) { Write-Host "No tests folder."; exit 0 }
& $Py -m pytest -q
exit $LASTEXITCODE
