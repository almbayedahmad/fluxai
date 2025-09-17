# scripts/build_manifest.ps1
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root\..

$OUT = ".project\PROJECT_MANIFEST.json"
$IGN = @(".venv", "__pycache__", ".pytest_cache", ".mypy_cache", ".git", ".idea", ".vscode", "node_modules", ".project\diffs")

function Get-Hash([string]$path) {
  $sha = [System.Security.Cryptography.SHA256]::Create()
  $fs = [System.IO.File]::OpenRead($path)
  try {
    $hash = $sha.ComputeHash($fs)
  } finally { $fs.Close() }
  -join ($hash | ForEach-Object { $_.ToString("x2") })
}

$files = @()

$roots = @("backend","frontend","tests","scripts","docs","ARCHITECTURE.md","CONVENTIONS.md","CHANGELOG.md","NEW_ADDITIONS.md","run_api.py","run_all.ps1","run_ui.ps1","start_all.bat")
foreach ($r in $roots) {
  if (Test-Path $r) {
    if ((Get-Item $r).PSIsContainer) {
      Get-ChildItem -Recurse -File $r | ForEach-Object {
        $skip = $false
        foreach ($k in $IGN) { if ($_.FullName -like "*$k*") { $skip = $true; break } }
        if ($skip) { return }
        $rel = Resolve-Path -Relative $_.FullName
        $files += @{
          path = $rel.Replace("\","/")
          size = $_.Length
          mtime = [int][double]([datetimeoffset]$_.LastWriteTimeUtc).ToUnixTimeSeconds()
          hash = Get-Hash $_.FullName
          tags = @(
            (if ($rel -like "*backend\app\routers*") {"public-endpoint"}),
            (if ($rel -like "*backend\app\main.py") {"entrypoint"}),
            (if ($rel -like "*frontend\app.py") {"ui"}),
            (if ($rel -like "*tests\*") {"test"}),
            (if ($rel -like "*scripts\*") {"script"})
          ) | Where-Object { $_ }
        }
      }
    } else {
      $path = (Resolve-Path -Relative $r).Replace("\","/")
      $files += @{
        path=$path; size=(Get-Item $r).Length;
        mtime=[int][double]([datetimeoffset](Get-Item $r).LastWriteTimeUtc).ToUnixTimeSeconds();
        hash=Get-Hash $r; tags=@()
      }
    }
  }
}

$manifest = @{
  manifest_schema = "1.0"
  project_version = "0.1.0"
  generated_at = (Get-Date).ToString("s") + "Z"
  hash_algo = "sha256"
  files = $files
}

$manifest | ConvertTo-Json -Depth 6 | Set-Content -Path $OUT -Encoding UTF8
Copy-Item $OUT ".project\snapshots\unreleased.json" -Force

Write-Host "✓ Manifest written to $OUT (and snapshots/unreleased.json)"
