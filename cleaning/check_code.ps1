param()
$ErrorActionPreference="Stop"
$Venv = if ($env:VENV_FLUX) { $env:VENV_FLUX } else { "C:\venvs\flux" }
$Py   = Join-Path $Venv "Scripts\python.exe"
$targets = @("backend","frontend") | Where-Object { Test-Path $_ }
if ($targets.Count -gt 0) { & $Py -m ruff check @targets }
if (Test-Path "backend")   { & $Py -m mypy backend }
Write-Host "✓ check done"
