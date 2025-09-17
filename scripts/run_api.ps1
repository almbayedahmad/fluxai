$ErrorActionPreference = "Stop"

# ---- إعدادات ثابتة/أوتوماتيكية ----
try {
  $cfgPath = Join-Path $PSScriptRoot "_ports.ps1"
  if (Test-Path $cfgPath) { . $cfgPath } else { throw "_ports.ps1 not found" }
} catch {
  if (-not $Global:PROJECT)  { $Global:PROJECT  = (Split-Path -Parent (Split-Path -Parent $PSCommandPath)) }
  if (-not $Global:API_HOST) { $Global:API_HOST = "127.0.0.1" }
  if (-not $Global:API_PORT) { $Global:API_PORT = 8020 }
  if (-not $Global:UI_PORT)  { $Global:UI_PORT  = 8502 }
  if (-not $Global:PY) {
    if ($env:VENV_FLUX -and (Test-Path (Join-Path $env:VENV_FLUX "Scripts\python.exe"))) {
      $Global:PY = Join-Path $env:VENV_FLUX "Scripts\python.exe"
    } else { $Global:PY = "python" }
  }
}

$env:PYTHONPATH = $Global:PROJECT
Write-Host "==[RUN_API] PROJECT : $($Global:PROJECT)"
Write-Host "==[RUN_API] PYTHON  : $($Global:PY)"
Write-Host "==[RUN_API] API     : http://$($Global:API_HOST):$($Global:API_PORT)"

# ---- تنظيف كاش ----
try {
  Get-ChildItem -Recurse -Force (Join-Path $Global:PROJECT 'backend') -Include '__pycache__' -Directory -ErrorAction SilentlyContinue |
    Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
  Write-Host "==[RUN_API] Cleared __pycache__"
} catch {}

# ---- قتل أي مستمع قديم ----
Get-NetTCPConnection -LocalPort $Global:API_PORT -ErrorAction SilentlyContinue |
  Select-Object -ExpandProperty OwningProcess -Unique |
  ForEach-Object { try { Stop-Process -Id $_ -Force -ErrorAction SilentlyContinue } catch {} }
Write-Host "==[RUN_API] Killed listeners on $($Global:API_PORT)"

# ---- تشغيل Uvicorn ----
$uvArgs = @(
  '-m','uvicorn','backend.app.main:app',
  '--host',$Global:API_HOST,'--port',"$($Global:API_PORT)",
  '--app-dir',"$($Global:PROJECT)",'--log-level','info'
)
Write-Host "==[RUN_API] Start: $($Global:PY) $($uvArgs -join ' ')" -ForegroundColor Cyan
Start-Process -FilePath $Global:PY -WorkingDirectory $Global:PROJECT -ArgumentList $uvArgs -WindowStyle Normal | Out-Null

# ---- انتظار الصحة ----
$apiUrl = "http://$($Global:API_HOST):$($Global:API_PORT)"
$ok=$false
1..60 | ForEach-Object {
  try { if ((Invoke-RestMethod "$apiUrl/healthz" -TimeoutSec 1).ok) { $ok=$true; break } } catch {}
  Start-Sleep -Milliseconds 250
}
if (-not $ok) { Write-Host "FAIL: API not ready $apiUrl" -ForegroundColor Red; exit 1 }
Write-Host "==[RUN_API] Health OK: $apiUrl/healthz" -ForegroundColor Green

# ---- OpenAPI + المسارات ----
try {
  $openapi = Invoke-RestMethod -Uri "$apiUrl/openapi.json" -TimeoutSec 2
  # المفتاح: خُذ أسماء الخصائص هكذا بدل .Keys
  $paths = $openapi.paths.PSObject.Properties.Name
  Write-Host "==[RUN_API] Title : $($openapi.info.title) v$($openapi.info.version)"
  Write-Host "==[RUN_API] Paths :`n$($paths | Sort-Object -Unique -join "`n")"
  if (($paths -notcontains "/v1/extract-file") -or ($paths -notcontains "/v1/extract-docx")) {
    Write-Host "FAIL: extract routes missing" -ForegroundColor Red
    $srvPid = (Get-NetTCPConnection -State Listen -LocalAddress 127.0.0.1 -LocalPort $Global:API_PORT -ErrorAction SilentlyContinue |
               Select-Object -First 1 -ExpandProperty OwningProcess)
    if ($srvPid) {
      Get-CimInstance Win32_Process -Filter "ProcessId=$srvPid" |
        Select-Object ProcessId, Name, CommandLine | Format-List
    }
    exit 1
  }
} catch {
  Write-Host "FAIL: can't fetch openapi.json" -ForegroundColor Red
  exit 1
}

Write-Host "==[RUN_API] API ready with extract routes" -ForegroundColor Green
