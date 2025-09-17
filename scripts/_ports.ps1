# scripts\_ports.ps1
$Global:API_HOST = "127.0.0.1"
$Global:API_PORT = 8020
$Global:UI_PORT  = 8502
$Global:PROJECT  = (Resolve-Path "$PSScriptRoot\..").Path
$Global:PY       = Join-Path $env:VENV_FLUX "Scripts\python.exe"
$env:PYTHONPATH  = $Global:PROJECT
if (-not (Test-Path $Global:PY)) { throw "python.exe not found in VENV_FLUX: $env:VENV_FLUX" }
