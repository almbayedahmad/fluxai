Param([string]$ProjectRoot = ".")
function Copy-IfDifferent([string]$src,[string]$dst){
  $srcFull = (Resolve-Path $src).Path
  $dstFull = (Resolve-Path $dst).Path
  if ($srcFull -eq $dstFull) {
    Write-Host "Skip: $dst already up-to-date" -ForegroundColor Yellow
  } else {
    Copy-Item $src $dst -Force
  }
}
# 1) Fix spans registry
Copy-IfDifferent "$PSScriptRoot\..\backend\services\extractors_spans\__init__.py" "$ProjectRoot\backend\services\extractors_spans\__init__.py"
# 2) Patch aggregator
Copy-IfDifferent "$PSScriptRoot\..\backend\services\aggregator.py" "$ProjectRoot\backend\services\aggregator.py"
# 3) Experimental package + move free_text_*
$exp = Join-Path $ProjectRoot "backend\services\extractors_experimental"
if (!(Test-Path $exp)) { New-Item -ItemType Directory -Path $exp | Out-Null }
Copy-IfDifferent "$PSScriptRoot\..\backend\services\extractors_experimental\__init__.py" "$exp\__init__.py"
$src = Join-Path $ProjectRoot "backend\services\extractors"
Get-ChildItem $src -Filter "free_text_*.py" | ForEach-Object {
  Move-Item $_.FullName (Join-Path $exp $_.Name) -Force
}
Write-Host "Done. To enable experimental extractors, set FLUX_ENABLE_EXPERIMENTAL=1"