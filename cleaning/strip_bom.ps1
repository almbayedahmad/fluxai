param([string[]]$Paths = @("."))
$ErrorActionPreference="Stop"
$utf8NoBom = New-Object System.Text.UTF8Encoding($false)
$targets = Get-ChildItem -Recurse -Path $Paths -Include *.ini,*.toml,*.yaml,*.yml,*.cfg,*.md,*.mmd,*.txt | Where-Object { -not $_.FullName.Contains("\.git\") }
foreach ($t in $targets) {
  $bytes = [IO.File]::ReadAllBytes($t.FullName)
  if ($bytes.Length -ge 3 -and $bytes[0] -eq 0xEF -and $bytes[1] -eq 0xBB -and $bytes[2] -eq 0xBF) {
    $text = [Text.Encoding]::UTF8.GetString($bytes, 3, $bytes.Length-3)
    [IO.File]::WriteAllText($t.FullName, $text, $utf8NoBom)
    Write-Host "Stripped BOM: $($t.FullName)"
  }
}
