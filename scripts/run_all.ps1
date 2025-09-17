. "$PSScriptRoot\_ports.ps1"
& "$PSScriptRoot\stop.ps1"
Start-Process PowerShell -ArgumentList @('-NoExit','-Command', "& `"$PSScriptRoot\run_api.ps1`"") | Out-Null
Start-Sleep -Seconds 1
Start-Process PowerShell -ArgumentList @('-NoExit','-Command', "& `"$PSScriptRoot\run_ui.ps1`"") | Out-Null
Write-Host "Launched API=$($Global:API_PORT), UI=$($Global:UI_PORT)" -ForegroundColor Cyan
