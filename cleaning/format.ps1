param()
$ErrorActionPreference="Stop"
$Venv = if ($env:VENV_FLUX) { $env:VENV_FLUX } else { "C:\venvs\flux" }
$Py   = Join-Path $Venv "Scripts\python.exe"
$targets = @("backend","frontend") | Where-Object { Test-Path $_ }
if ($targets.Count -eq 0) { Write-Host "No code folders found."; exit 0 }
& $Py -m isort --profile black --line-length 100 -q @targets
if ($LASTEXITCODE -ne 0) { throw "isort failed" }
& $Py -m black -q @targets
if ($LASTEXITCODE -ne 0) { throw "black failed" }
Write-Host "✓ format done"
