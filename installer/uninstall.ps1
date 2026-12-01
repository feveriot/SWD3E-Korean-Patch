param([string]$Root)
$ErrorActionPreference = 'Stop'
$bak = Join-Path $Root 'KoreanPatch\backup'
if (-not (Test-Path $bak)) { Write-Host '[ERROR] No backup found. Use Steam "Verify integrity of game files".'; exit 1 }
$n = 0
Get-ChildItem -Path $bak -Recurse -File | ForEach-Object {
  $rel = $_.FullName.Substring($bak.Length).TrimStart('\')
  Copy-Item -LiteralPath $_.FullName -Destination (Join-Path $Root $rel) -Force
  $n++
}
Write-Host "[OK] $n files restored."
