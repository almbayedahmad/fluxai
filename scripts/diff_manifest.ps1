# scripts/diff_manifest.ps1
$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root\..

$CUR = ".project\PROJECT_MANIFEST.json"
$SNAP = ".project\snapshots\unreleased.json"
$DIFF_DIR = ".project\diffs"
$CHANGELOG = "CHANGELOG.md"
$NEWADD = "NEW_ADDITIONS.md"

if (!(Test-Path $CUR)) { throw "Missing $CUR. Run build_manifest.ps1 first." }
if (!(Test-Path $SNAP)) { Copy-Item $CUR $SNAP -Force }

function Read-Json($p) { Get-Content $p -Raw | ConvertFrom-Json }

$now = Get-Date -Format "yyyy-MM-ddTHH-mm-ss"
$cur = Read-Json $CUR
$old = Read-Json $SNAP

$mapOld = @{}
foreach ($f in $old.files) { $mapOld[$f.path] = $f }

$mapCur = @{}
foreach ($f in $cur.files) { $mapCur[$f.path] = $f }

$added = @()
$removed = @()
$modified = @()
$moved = @()

# Detect added/modified
foreach ($p in $mapCur.Keys) {
  if (-not $mapOld.ContainsKey($p)) {
    $added += $p
  } else {
    if ($mapCur[$p].hash -ne $mapOld[$p].hash) {
      $isPublic = ($mapCur[$p].tags -contains "public-endpoint")
      $modified += @{ path=$p; public_api=$isPublic }
    }
  }
}

# Detect removed
foreach ($p in $mapOld.Keys) {
  if (-not $mapCur.ContainsKey($p)) { $removed += $p }
}

# Naive move detection: same hash but different path
$hashToOld = @{}
foreach ($f in $old.files) { $hashToOld[$f.hash] = $f.path }
foreach ($f in $cur.files) {
  if ($hashToOld.ContainsKey($f.hash)) {
    $oldPath = $hashToOld[$f.hash]
    if ($oldPath -ne $f.path -and $removed -contains $oldPath -and $added -contains $f.path) {
      $moved += @{ from=$oldPath; to=$f.path }
    }
  }
}

$diff = @{
  added=$added; removed=$removed; moved=$moved; modified=$modified;
  deps_changed=$false; config_changed=@()
}

# Write diff file
New-Item -ItemType Directory -Force -Path $DIFF_DIR | Out-Null
$diffPath = Join-Path $DIFF_DIR "$now.json"
$diff | ConvertTo-Json -Depth 6 | Set-Content -Path $diffPath -Encoding UTF8
Write-Host "✓ Diff written: $diffPath"

# Update CHANGELOG/NEW_ADDITIONS (basic)
if (!(Test-Path $CHANGELOG)) {
  @"
# 📘 CHANGELOG
## [Unreleased]
### Added
- 
### Changed
- 
"@ | Set-Content -Path $CHANGELOG -Encoding UTF8
}
if (!(Test-Path $NEWADD)) {
  @"
# 🆕 NEW_ADDITIONS
"@ | Set-Content -Path $NEWADD -Encoding UTF8
}

# Insert into CHANGELOG [Unreleased]
$lines = Get-Content $CHANGELOG
$unrelIdx = ($lines | Select-String -Pattern "^\s*## \[Unreleased\]" -SimpleMatch).LineNumber | Select-Object -First 1
if (-not $unrelIdx) { throw "[Unreleased] not found in CHANGELOG.md" }

function InsertBullet($section, $text) {
  $lines = Get-Content $CHANGELOG
  $secHeader = "### $section"
  $secIdx = ($lines | Select-String -Pattern "^\s*$secHeader\s*$" -SimpleMatch).LineNumber | Select-Object -First 1
  if (-not $secIdx) {
    # create section under [Unreleased]
    $insertPos = $unrelIdx
    $before = $lines[0..($insertPos)]
    $after  = $lines[($insertPos+1)..($lines.Count-1)]
    $newSec = @("### $section", "- ")
    ($before + $newSec + $after) | Set-Content -Path $CHANGELOG -Encoding UTF8
    $lines = Get-Content $CHANGELOG
    $secIdx = ($lines | Select-String -Pattern "^\s*$secHeader\s*$" -SimpleMatch).LineNumber | Select-Object -First 1
  }
  $insertAt = $secIdx + 1
  $before = $lines[0..($insertAt-1)]
  $after  = $lines[$insertAt..($lines.Count-1)]
  ($before + "- $text" + $after) | Set-Content -Path $CHANGELOG -Encoding UTF8
}

foreach ($p in $added)   { InsertBullet "Added"  ("Add " + $p) }
foreach ($m in $modified){ InsertBullet "Changed" ("Modify " + $m.path) }

# New additions log: only for added files
$date = Get-Date -Format "yyyy-MM-dd"
foreach ($p in $added) { Add-Content -Path $NEWADD -Value ("- {0}: Add {1}" -f $date, $p) -Encoding UTF8 }

Write-Host "✓ CHANGELOG/NEW_ADDITIONS updated"
