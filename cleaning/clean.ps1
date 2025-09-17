param()
$ErrorActionPreference="Stop"
# caches
Get-ChildItem -Recurse -Directory -Force -ErrorAction SilentlyContinue `
  | Where-Object { $_.Name -in @("__pycache__", ".pytest_cache", ".ruff_cache", ".mypy_cache") } `
  | Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
# pyc
Get-ChildItem -Recurse -Include *.pyc -File -ErrorAction SilentlyContinue | Remove-Item -Force
# raw mermaid
Get-ChildItem -Recurse -Include *.raw.mmd,*.raw.svg,*.raw.png -File -ErrorAction SilentlyContinue | Remove-Item -Force
Write-Host "✓ cleaning done"
