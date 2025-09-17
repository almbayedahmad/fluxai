. "$PSScriptRoot\_ports.ps1"

# اكتب secrets ليربط الواجهة بـ API الثابت
$secrets = Join-Path $Global:PROJECT 'frontend\.streamlit\secrets.toml'
@"
API_URL = "http://$($Global:API_HOST):$($Global:API_PORT)"
EXTRACT_PATH = "/v1/extract-docx"
EXTRACT_FILE_PATH = "/v1/extract-file"
"@ | Set-Content -Encoding UTF8 $secrets

# أوقف فقط بورت الـUI
Get-NetTCPConnection -LocalPort $Global:UI_PORT -ErrorAction SilentlyContinue |
  Select-Object -ExpandProperty OwningProcess -Unique |
  ForEach-Object { try { Stop-Process -Id $_ -Force -ErrorAction SilentlyContinue } catch {} }

# شغّل Streamlit على 8502
Start-Process -FilePath $Global:PY `
  -WorkingDirectory $Global:PROJECT `
  -ArgumentList @('-m','streamlit','run',"$($Global:PROJECT)\frontend\app.py",'--server.port',"$($Global:UI_PORT)") `
  -WindowStyle Normal | Out-Null

Write-Host "UI UP http://$($Global:API_HOST):$($Global:UI_PORT)" -ForegroundColor Green
