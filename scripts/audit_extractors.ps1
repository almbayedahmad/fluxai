Param(
  [string]$ProjectRoot = "."
)

# List extractors and their presence
Write-Host "`n[Fields extractors]" -ForegroundColor Cyan
Get-ChildItem "$ProjectRoot\backend\services\extractors" -Filter *.py | Where-Object Name -ne "__init__.py" | Select-Object Name, Length

Write-Host "`n[Spans extractors]" -ForegroundColor Cyan
Get-ChildItem "$ProjectRoot\backend\services\extractors_spans" -Filter *.py | Where-Object Name -ne "__init__.py" | Select-Object Name, Length

Write-Host "`n[Experimental extractors]" -ForegroundColor Cyan
if (Test-Path "$ProjectRoot\backend\services\extractors_experimental") {
  Get-ChildItem "$ProjectRoot\backend\services\extractors_experimental" -Filter *.py | Select-Object Name, Length
} else {
  Write-Host "(none)"
}
