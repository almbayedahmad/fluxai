. "$PSScriptRoot\_ports.ps1"

function Kill-Port([int]$Port) {
  Get-NetTCPConnection -LocalPort $Port -ErrorAction SilentlyContinue |
    Select-Object -ExpandProperty OwningProcess -Unique |
    ForEach-Object { try { Stop-Process -Id $_ -Force -ErrorAction SilentlyContinue } catch {} }
}

# أوقف المستمعين على المنافذ الثابتة
Kill-Port $Global:API_PORT
Kill-Port $Global:UI_PORT

# تنظيف أي uvicorn/streamlit قديم
Get-CimInstance Win32_Process | Where-Object { $_.CommandLine -match 'uvicorn|streamlit' } |
  ForEach-Object { try { Stop-Process -Id $_.ProcessId -Force -ErrorAction SilentlyContinue } catch {} }

Write-Host "Stopped anything on API=$($Global:API_PORT), UI=$($Global:UI_PORT)" -ForegroundColor Yellow
