param()
$Project = Split-Path $MyInvocation.MyCommand.Path -Parent
$Venv    = if ($env:VENV_FLUX) { $env:VENV_FLUX } else { "C:\venvs\flux" }
$py      = Join-Path $Venv "Scripts\python.exe"
$ports   = Get-Content (Join-Path $Project ".runtime_ports.json") -Raw | ConvertFrom-Json
$apiPort = [int]$ports.api
$env:PYTHONPATH = $Project

# kill port
Get-NetTCPConnection -LocalPort $apiPort -ErrorAction SilentlyContinue |
  Select-Object -ExpandProperty OwningProcess -Unique |
  ForEach-Object { try { Stop-Process -Id $_ -Force -ErrorAction SilentlyContinue } catch {} }

# run uvicorn using fully qualified module
& $py -m uvicorn backend.app.main:app --host 127.0.0.1 --port $apiPort --app-dir $Project
