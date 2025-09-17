# scripts/apply_ai_changes.ps1
param(
  [Parameter(Mandatory=$true)][string]$Input
)
$ErrorActionPreference = "Stop"

if (!(Test-Path $Input)) { throw "Input file not found: $Input" }

# اقرأ الملف بالكامل
$content = Get-Content -Path $Input -Raw

# Regex يلتقط كتل ```file ... ```
$pattern = "(?ms)```file\s+([^`]+?)\n(.*?)```"
$matches = [regex]::Matches($content, $pattern)

if ($matches.Count -eq 0) {
  Write-Error "لم يتم العثور على كتل ملفات بصيغة ```file ...```"
  exit 1
}

function Parse-Attrs($header) {
  $attrs = @{}
  # شكل السمات: key="value"
  $rx = [regex] '(\w+)\s*=\s*"([^"]*)"'
  foreach ($m in $rx.Matches($header)) {
    $attrs[$m.Groups[1].Value] = $m.Groups[2].Value
  }
  return $attrs
}

$allowedRoots = @("backend","frontend","tests","docs","scripts",".project","ARCHITECTURE.md","CHANGELOG.md","NEW_ADDITIONS.md")

foreach ($m in $matches) {
  $header = $m.Groups[1].Value.Trim()
  $body   = $m.Groups[2].Value

  $attrs = Parse-Attrs $header
  if (-not $attrs.ContainsKey("path")) { throw "كتلة بدون path: $header" }
  if (-not $attrs.ContainsKey("op"))   { throw "كتلة بدون op: $header" }
  $path = $attrs["path"]
  $op   = $attrs["op"]

  # أمان بسيط
  if ($path.StartsWith("/") -or $path.Contains("..")) {
    throw "مسار غير آمن: $path"
  }

  # فحص الجذر
  $rootDir = ($path -split "[/\\]")[0]
  if (-not $allowedRoots.Contains($rootDir)) {
    throw "مسار خارج الجذور المسموحة: $path"
  }

  $target = Join-Path (Get-Location) $path
  $dir = Split-Path -Parent $target
  if (!(Test-Path $dir)) { New-Item -ItemType Directory -Path $dir -Force | Out-Null }

  switch ($op) {
    "create" { $body | Set-Content -Path $target -Encoding UTF8 ; Write-Host "CREATED: $path" }
    "modify" { $body | Set-Content -Path $target -Encoding UTF8 ; Write-Host "MODIFIED: $path" }
    "rename" {
      if (-not $attrs.ContainsKey("from")) { throw "rename يتطلب from=..." }
      $from = Join-Path (Get-Location) $attrs["from"]
      if (!(Test-Path $from)) { throw "الملف الأصلي غير موجود: $($attrs["from"])" }
      Move-Item -Path $from -Destination $target -Force
      if ($body.Trim().Length -gt 0) {
        $body | Set-Content -Path $target -Encoding UTF8
      }
      Write-Host "RENAMED: $($attrs["from"]) -> $path"
    }
    "delete" {
      if (Test-Path $target) { Remove-Item -Path $target -Force ; Write-Host "DELETED: $path" }
      else { Write-Host "SKIP delete (not found): $path" }
    }
    default { throw "op غير مدعوم: $op" }
  }
}

Write-Host "`n✓ تمت معالجة جميع كتل الملفات."
