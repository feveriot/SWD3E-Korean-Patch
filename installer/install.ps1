param([string]$Root)
$ErrorActionPreference = 'Stop'
$src = Join-Path $Root 'KoreanPatch\files'
$bak = Join-Path $Root 'KoreanPatch\backup'
$exe = Join-Path $Root 'swd3e.exe'
$origSha1 = 'A7C3A02F9035CFA6C8C1014531DBA97871ED4B4E'
$doBackup = $true
if (-not (Test-Path (Join-Path $bak 'swd3e.exe'))) {
  $h = (Get-FileHash -Algorithm SHA1 $exe).Hash
  if ($h -ne $origSha1) {
    Write-Host '[WARN] swd3e.exe is not the original Steam file (already patched or different version).'
    Write-Host '       Backup is skipped. To restore later, use Steam "Verify integrity of game files".'
    $doBackup = $false
  }
}
$n = 0
Get-ChildItem -Path $src -Recurse -File | ForEach-Object {
  $rel = $_.FullName.Substring($src.Length).TrimStart('\')
  $dst = Join-Path $Root $rel
  $b = Join-Path $bak $rel
  if ($doBackup -and (Test-Path $dst) -and -not (Test-Path $b)) {
    New-Item -ItemType Directory -Force -Path (Split-Path $b) | Out-Null
    Copy-Item -LiteralPath $dst -Destination $b
  }
  New-Item -ItemType Directory -Force -Path (Split-Path $dst) | Out-Null
  Copy-Item -LiteralPath $_.FullName -Destination $dst -Force
  $n++
}
Write-Host "[OK] $n files installed."
