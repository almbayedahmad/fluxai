$ErrorActionPreference = "Stop"

function Get-ConfigFromOrders($path){
  if (-not (Test-Path $path)) { return $null }
  $raw  = Get-Content $path -Raw
  $trim = $raw.TrimStart()
  if ($trim.StartsWith("{") -or $trim.StartsWith("[")) {
    try { return $raw | ConvertFrom-Json } catch { return $null }
  }
  $venv   = if ($raw -match 'C:\\venvs\\flux') { 'C:\venvs\flux' } else { 'C:\venvs\flux' }
  $apiP   = 8020; if ($raw -match 'API\s*\(FastAPI[^\)]*\)\s*:\s*(\d{3,5})') { $apiP=[int]$matches[1] } elseif ($raw -match 'المنافذ[^\n]*API[^\d]*(\d{3,5})') { $apiP=[int]$matches[1] }
  $uiP    = 8502; if ($raw -match 'UI\s*\(Streamlit[^\)]*\)\s*:\s*(\d{3,5})') { $uiP=[int]$matches[1] } elseif ($raw -match 'المنافذ[^\n]*UI[^\d]*(\d{3,5})') { $uiP=[int]$matches[1] }
  $appDir = 'backend'
  $module = 'app.main:app'
  $apiUrl = "http://127.0.0.1:$apiP"
  return [pscustomobject]@{
    env   = [pscustomobject]@{ venv_path=$venv; extract_api_url=$apiUrl }
    ports = [pscustomobject]@{ api=$apiP; ui=$uiP }
    api   = [pscustomobject]@{ module=$module; app_dir=$appDir }
  }
}

$ScriptDir = Split-Path $MyInvocation.MyCommand.Path -Parent
$Root      = Split-Path $ScriptDir -Parent
$CfgPath   = Join-Path $Root "Chatgpt.orders"
$Cfg       = Get-ConfigFromOrders $CfgPath

$Venv = if ($env:VENV_FLUX) { $env:VENV_FLUX } elseif ($Cfg -and $Cfg.env.venv_path) { $Cfg.env.venv_path } else { "C:\venvs\flux" }
$Py   = Join-Path $Venv "Scripts\python.exe"
$apiPort = if ($Cfg -and $Cfg.ports.api) { [int]$Cfg.ports.api } else { 8020 }
$uiPort  = if ($Cfg -and $Cfg.ports.ui)  { [int]$Cfg.ports.ui  } else { 8502 }

# حرّر المنافذ
foreach($p in @($apiPort,$uiPort)){
  $c = Get-NetTCPConnection -State Listen -LocalAddress 127.0.0.1 -LocalPort $p -ErrorAction SilentlyContinue
  if($c){ try{ Stop-Process -Id $c.OwningProcess -Force }catch{} }
}

# شغّل
Start-Process powershell -WorkingDirectory $Root -ArgumentList "`"$Py`" -m uvicorn app.main:app --host 127.0.0.1 --port $apiPort --app-dir `"$Root\backend`"" -WindowStyle Minimized
Start-Sleep -Seconds 1
$env:EXTRACT_API_URL = "http://127.0.0.1:$apiPort"
Start-Process "http://127.0.0.1:$uiPort" -ErrorAction SilentlyContinue | Out-Null
Start-Process powershell -WorkingDirectory $Root -ArgumentList "`"$Py`" -m streamlit run `"$Root\frontend\app.py`" --server.port $uiPort" -WindowStyle Minimized
Start-Process "http://127.0.0.1:$apiPort/docs" -ErrorAction SilentlyContinue | Out-Null
