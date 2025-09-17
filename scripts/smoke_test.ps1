param([switch]$StartUI = $false)

$ErrorActionPreference = "Stop"

# -------- إعدادات --------
$Project = (Convert-Path ".")
$Venv    = if ($env:VENV_FLUX) { $env:VENV_FLUX } else { "C:\venvs\flux" }
$py      = Join-Path $Venv "Scripts\python.exe"
$env:PYTHONPATH = $Project

# قراءة المنافذ
$apiPort = 8020; $uiPort = 8502
if (Test-Path "$Project\.runtime_ports.json") {
  try {
    $rp = Get-Content "$Project\.runtime_ports.json" -Raw | ConvertFrom-Json
    if ($rp.api) { $apiPort = [int]$rp.api }
    if ($rp.ui)  { $uiPort  = [int]$rp.ui  }
  } catch {}
}
$apiUrl = "http://127.0.0.1:$apiPort"

# -------- دوال --------
function Kill-Port([int]$Port) {
  Get-NetTCPConnection -State Listen -LocalAddress 127.0.0.1 -LocalPort $Port -ErrorAction SilentlyContinue |
    Select-Object -ExpandProperty OwningProcess -Unique |
    ForEach-Object { try { Stop-Process -Id $_ -Force -ErrorAction SilentlyContinue } catch {} }
}

function Wait-Health([string]$Url, [int]$Tries=60) {
  for ($i=0; $i -lt $Tries; $i++) {
    try {
      $h = Invoke-RestMethod -Uri "$Url/healthz" -TimeoutSec 1
      if ($h.ok -eq $true) { return $true }
    } catch {}
    Start-Sleep -Milliseconds 300
  }
  return $false
}

function Post-Multipart([string]$Url, [string]$FilePath) {
  Add-Type -AssemblyName System.Net.Http
  $client = [System.Net.Http.HttpClient]::new()
  $mp     = [System.Net.Http.MultipartFormDataContent]::new()
  $fs = [System.IO.File]::OpenRead((Resolve-Path $FilePath))
  $sc = [System.Net.Http.StreamContent]::new($fs)
  $sc.Headers.ContentType = [System.Net.Http.Headers.MediaTypeHeaderValue]::Parse("application/vnd.openxmlformats-officedocument.wordprocessingml.document")
  $mp.Add($sc, "file", [System.IO.Path]::GetFileName($FilePath))
  $resp = $client.PostAsync($Url, $mp).Result
  $body = $resp.Content.ReadAsStringAsync().Result
  $fs.Close(); $fs.Dispose(); $client.Dispose()
  return ($body | ConvertFrom-Json)
}

function Assert($cond, $msg) {
  if (-not $cond) { Write-Host "FAIL: $msg" -ForegroundColor Red; $script:__fail__++ } else { Write-Host "PASS: $msg" -ForegroundColor Green }
}

# -------- إيقاف المستمعين/استعمال سكربت التوقيف إن وُجد --------
if (Test-Path "$Project\scripts\stop.ps1") {
  powershell -ExecutionPolicy Bypass -File "$Project\scripts\stop.ps1"
} else {
  Kill-Port $apiPort
  if ($StartUI) { Kill-Port $uiPort }
}

# -------- تشغيل الـAPI (اعتمد سكربتاتك أولًا، وإلا تشغيل يدوي صحيح) --------
$apiStarted = $false
if (Test-Path "$Project\run_api.ps1") {
  Start-Process PowerShell -ArgumentList @('-NoExit','-Command', "& `"$Project\run_api.ps1`"") | Out-Null
  $apiStarted = $true
} elseif (Test-Path "$Project\run_all.ps1") {
  Start-Process PowerShell -ArgumentList @('-NoExit','-Command', "& `"$Project\run_all.ps1`"") | Out-Null
  $apiStarted = $true
}

if (-not $apiStarted) {
  Start-Process PowerShell -ArgumentList @(
    '-NoExit','-Command',
    '$env:PYTHONPATH = "'+$Project+'"; & "'+$py+'" -m uvicorn app.main:app --host 127.0.0.1 --port '+$apiPort+' --app-dir "'+$Project+'\backend"'
  ) | Out-Null
}

# (اختياري) تشغيل UI
if ($StartUI -and (Test-Path "$Project\run_ui.ps1")) {
  Start-Process PowerShell -ArgumentList @('-NoExit','-Command', "& `"$Project\run_ui.ps1`"") | Out-Null
} elseif ($StartUI) {
  Start-Process PowerShell -ArgumentList @(
    '-NoExit','-Command',
    '& "'+$py+'" -m streamlit run "'+$Project+'\frontend\app.py" --server.port '+$uiPort
  ) | Out-Null
}

# -------- انتظار الصحة --------
if (-not (Wait-Health -Url $apiUrl -Tries 60)) {
  Write-Host "FAIL: API healthz did not become ready at $apiUrl" -ForegroundColor Red
  exit 1
}
Write-Host "PASS: healthz ($apiUrl/healthz)" -ForegroundColor Green

# -------- فحص المسارات --------
try {
  $openapi = Invoke-RestMethod -Uri "$apiUrl/openapi.json" -TimeoutSec 2
  $paths = $openapi.paths.Keys
} catch {
  Write-Host "FAIL: openapi.json not available" -ForegroundColor Red
  exit 1
}
$hasExtractFile = $paths -contains "/v1/extract-file"
$hasExtractDocx = $paths -contains "/v1/extract-docx"
if (-not ($hasExtractFile -or $hasExtractDocx)) {
  Write-Host "FAIL: required routes not found" -ForegroundColor Red
  ($paths | Sort-Object) -join "`n" | Write-Host
  exit 1
}
Write-Host "PASS: routes present (`"/v1/extract-file`" or `"/v1/extract-docx`")" -ForegroundColor Green

# -------- تحضير ملف DOCX عبر سكربت بايثون مؤقت (بدون بايب لاين) --------
$demoPy = Join-Path $Project "artifacts\smoke\make_demo_docx.py"
@"
from docx import Document
doc = Document()
t = doc.add_table(rows=0, cols=2)
rows = [
 ("Vertragsnummer","123-ABC-2024"),
 ("Vertragspartner","Krankenhaus Nordwest GmbH"),
 ("Vertragsgegenstand","Wartung von Defibrillatoren"),
 ("Vertragsbeginn","01.01.2024"),
 ("Vertragsende","31.12.2024"),
 ("Kündigungsfrist","3 Monate zum Monatsende"),
 ("Verlängerung","automatisch um 12 Monate"),
 ("Vertragslaufzeit","12 Monate"),
 ("Kosten (p.A.)","12.000,00 €"),
 ("Kosten (p.M.)","1.000,00 €"),
 ("Zusatzkosten","0,00 €"),
 ("Zahlungsweise","monatlich"),
 ("Leistungsumfang (jährlich)","Jährliche Wartung und Funktionsprüfung"),
 ("Pflichten des Kunden","Zugang zu den Geräten sicherstellen"),
 ("Haftung","Nach AGB des Dienstleisters"),
 ("Kontakt","Max Mustermann, 069/123456"),
 ("Status","aktiv"),
]
for k,v in rows:
    r = t.add_row().cells
    r[0].text = k; r[1].text = v
doc.save(r".\samples\demo_vertrag.docx")
print("created")
"@ | Set-Content -Encoding UTF8 $demoPy

# تأكد من وجود python-docx
try { & $py -c "import docx; print('OK')" | Out-Null } catch { & $py -m pip install -q python-docx }

& $py $demoPy | Out-Null

# -------- رفع الملف + Assertions --------
$__fail__ = 0
$endpoint = if ($hasExtractFile) { "$apiUrl/v1/extract-file" } else { "$apiUrl/v1/extract-docx" }
$result   = Post-Multipart -Url $endpoint -FilePath "$Project\samples\demo_vertrag.docx"

Assert ($result.ok -eq $true) "API ok"
Assert ($null -ne $result.fields) "fields exist"
Assert ($result.fields.Vertragsnummer -eq "123-ABC-2024") "Vertragsnummer"
Assert ($result.fields.Vertragspartner -eq "Krankenhaus Nordwest GmbH") "Vertragspartner"
Assert ($result.fields.Kosten.pa_eur -eq 12000) "Kosten pa_eur = 12000"
Assert ($result.fields.Kosten.pm_eur -eq 1000)  "Kosten pm_eur = 1000"
Assert ($result.fields."Pflichten des Kunden" -eq "Zugang zu den Geräten sicherstellen") "Pflichten des Kunden"

# حفظ النتائج
($result | ConvertTo-Json -Depth 12) | Set-Content -Encoding UTF8 "$Project\artifacts\smoke\last_result.json"

if ($__fail__ -gt 0) { Write-Host "=== RESULT: FAIL ($__fail__ checks) ===" -ForegroundColor Red; exit 1 }
Write-Host "=== RESULT: ALL GOOD ✅  (API=$apiUrl) ===" -ForegroundColor Green
