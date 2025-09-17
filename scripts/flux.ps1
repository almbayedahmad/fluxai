param(
  [ValidateSet("all","api","ui","test","clean","fmt","check","help")] $cmd = "help",
  [int]$apiPort = 8020,
  [int]$uiPort  = 8502
)
$ErrorActionPreference = "Stop"

# --- config & paths ---
$ScriptDir = Split-Path $MyInvocation.MyCommand.Path -Parent
$Root      = Split-Path $ScriptDir -Parent
$CfgPath   = Join-Path $Root "Chatgpt.orders"
if (Test-Path $CfgPath) { try { $Cfg = Get-Content $CfgPath -Raw | ConvertFrom-Json } catch { $Cfg=$null } }

$Venv      = if ($env:VENV_FLUX) { $env:VENV_FLUX } elseif ($Cfg) { $Cfg.env.venv_path } else { "C:\venvs\flux" }
$Py        = Join-Path $Venv "Scripts\python.exe"
$ApiModule = if ($Cfg) { $Cfg.api.module } else { "app.main:app" }
$AppDir    = if ($Cfg) { Join-Path $Root $Cfg.api.app_dir } else { Join-Path $Root "backend" }
$env:EXTRACT_API_URL = "http://127.0.0.1:$apiPort"

$Cleaning  = Join-Path $Root "cleaning"

switch ($cmd) {
  "api" {
    Start-Process powershell -WorkingDirectory $Root -ArgumentList "`"$Py`" -m uvicorn $ApiModule --host 127.0.0.1 --port $apiPort --app-dir `"$AppDir`""
    Write-Host "API → http://127.0.0.1:$apiPort/healthz" -ForegroundColor Green
  }
  "ui"  {
    Start-Process powershell -WorkingDirectory $Root -ArgumentList "`"$Py`" -m streamlit run `"$Root\frontend\app.py`" --server.port $uiPort"
    Write-Host "UI  → http://127.0.0.1:$uiPort" -ForegroundColor Cyan
  }
  "all" {
    Start-Process powershell -WorkingDirectory $Root -ArgumentList "`"$Py`" -m uvicorn $ApiModule --host 127.0.0.1 --port $apiPort --app-dir `"$AppDir`"" -WindowStyle Minimized
    Start-Sleep -Seconds 1
    Start-Process powershell -WorkingDirectory $Root -ArgumentList "`"$Py`" -m streamlit run `"$Root\frontend\app.py`" --server.port $uiPort" -WindowStyle Minimized
    Start-Process ("http://127.0.0.1:{0}" -f $uiPort)
    Start-Process ("http://127.0.0.1:{0}/docs" -f $apiPort)
    Write-Host "API: http://127.0.0.1:$apiPort   UI: http://127.0.0.1:$uiPort" -ForegroundColor Green
  }
  "test"  { powershell -NoProfile -ExecutionPolicy Bypass -File "$Root\cleaning\run_tests.ps1" }
  "clean" { powershell -NoProfile -ExecutionPolicy Bypass -File "$Root\cleaning\clean.ps1" }
  "fmt"   { powershell -NoProfile -ExecutionPolicy Bypass -File "$Root\cleaning\format.ps1" }
  "check" { powershell -NoProfile -ExecutionPolicy Bypass -File "$Root\cleaning\check_code.ps1" }
  default {
    Write-Host "Usage: .\scripts\flux.ps1 [all|api|ui|test|clean|fmt|check|help]"
    Write-Host "  api/ui/all  → run services"
    Write-Host "  clean       → workspace clean"
    Write-Host "  fmt         → isort + black"
    Write-Host "  test        → pytest (starts API if needed)"
    Write-Host "  check       → strip-BOM (if available) + clean + fmt"
  }
}

