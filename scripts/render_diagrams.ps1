param(
  [string]$InputDir = "$(Join-Path (Split-Path $PSScriptRoot -Parent) 'Architecture')",
  [ValidateSet("svg","png","both")] [string]$OutFormat = "svg"
)
$ErrorActionPreference = "Stop"

# نستخدم mmdc العالمي فقط
$mmdc = (Get-Command mmdc -ErrorAction Stop).Path
$cfg  = Join-Path (Split-Path $PSScriptRoot -Parent) "tools\mermaid\mermaid-config.json"

# فقط .mmd (بدون أي raw.*)
$files = Get-ChildItem -Recurse -Path $InputDir -Filter *.mmd -File |
         Where-Object { $_.Name -notmatch '\.raw\.mmd$' }
if (-not $files) { Write-Host "No .mmd files under $InputDir"; exit 0 }

foreach ($f in $files) {
  $dir  = Split-Path $f.FullName -Parent
  $name = [IO.Path]::GetFileNameWithoutExtension($f.FullName)
  $svg  = Join-Path $dir ($name + ".svg")
  $png  = Join-Path $dir ($name + ".png")

  # نرسم مباشرة من ملف الـ .mmd نفسه
  $common = @('-i', $f.FullName, '-t','neutral')
  if (Test-Path $cfg) { $common += @('-C',$cfg) }

  if ($OutFormat -in @('svg','both')) { & $mmdc @common -o $svg }
  if ($OutFormat -in @('png','both')) { & $mmdc @common -o $png -b transparent -s 1.2 }

  Write-Host "✓ Rendered: $name"
}
