# Publish an improvement: bumps the version (patch by default), refuses personal paths, commits and pushes.
# Everyone who added this marketplace gets the new version on their next update.
#   powershell -ExecutionPolicy Bypass -File publish.ps1 -Message "layers: sharper design pass" [-Bump minor]
param([Parameter(Mandatory)][string]$Message, [ValidateSet('patch', 'minor', 'major')][string]$Bump = 'patch', [switch]$Zips, [switch]$All)
$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$git = (Get-Command git -ErrorAction SilentlyContinue).Source
if (-not $git) { $git = "$env:USERPROFILE\dev\tools\git\bin\git.exe"; $env:PATH = (Split-Path $git) + ';' + $env:PATH }
$enc = New-Object Text.UTF8Encoding $false

# 1. nothing personal goes public
$bad = Get-ChildItem "$root\plugins" -Recurse -File | Select-String -Pattern 'Users[\\/](?!you\b)[A-Za-z0-9._-]+[\\/]|@gmail\.|@outlook\.|@hotmail\.'
if ($bad) { $bad | ForEach-Object { "PERSONAL: $($_.Path):$($_.LineNumber): $($_.Line.Trim())" }; throw 'Remove personal paths or emails first (use %USERPROFILE%).' }
foreach ($f in Get-ChildItem "$root\plugins" -Recurse -File -Include *.md, *.yml, *.html, *.css) {
  $b = [IO.File]::ReadAllBytes($f.FullName); if ($b.Length -ge 3 -and $b[0] -eq 0xEF -and $b[1] -eq 0xBB) { throw "BOM in $($f.FullName)" }
}
$pref = Get-Content "$root\plugins\layers-studio\skills\layers\references\preferences.md" -Raw
if ($pref -notmatch '\(for example') { throw 'layers/references/preferences.md is not the blank template; personal taste belongs in the private my-preferences skill.' }

# 2. bump the version of every plugin whose files changed since the last commit (all of them with -All)
$mj = "$root\.claude-plugin\marketplace.json"; $m = Get-Content $mj -Raw | ConvertFrom-Json
$changed = (& $git -C $root status --porcelain) -join "`n"
$bumped = @()
foreach ($e in $m.plugins) {
  $dir = $e.source.TrimStart('.', '/') -replace '/', '\'
  if (-not $All -and $changed -notmatch [regex]::Escape($dir.Replace('\', '/'))) { continue }
  $pj = Join-Path $root "$dir\.claude-plugin\plugin.json"; $p = Get-Content $pj -Raw | ConvertFrom-Json
  $v = [version]$p.version
  $new = switch ($Bump) { 'major' { "$($v.Major + 1).0.0" } 'minor' { "$($v.Major).$($v.Minor + 1).0" } default { "$($v.Major).$($v.Minor).$($v.Build + 1)" } }
  $p.version = $new; [IO.File]::WriteAllText($pj, ($p | ConvertTo-Json -Depth 5), $enc)
  $e.version = $new; $bumped += "$($e.name) $new"
}
[IO.File]::WriteAllText($mj, ($m | ConvertTo-Json -Depth 6), $enc)
$new = if ($bumped) { $bumped -join ', ' } else { 'no plugin changes' }

# 3. optional zips for people without GitHub (dist\ is not committed)
if ($Zips) {
  Add-Type -AssemblyName System.IO.Compression.FileSystem
  $d = "$root\dist\$new"; New-Item -ItemType Directory -Force $d | Out-Null
  foreach ($s in Get-ChildItem "$root\plugins\layers-studio\skills" -Directory) {
    $t = Join-Path $env:TEMP ("lsz_" + [guid]::NewGuid().ToString('N')); New-Item -ItemType Directory $t | Out-Null
    Copy-Item $s.FullName (Join-Path $t $s.Name) -Recurse
    [IO.Compression.ZipFile]::CreateFromDirectory($t, "$d\$($s.Name).zip"); Remove-Item $t -Recurse -Force
  }
  "zips in $d"
}

# 4. commit and push
& $git -C $root add -A
& $git -C $root commit -m "$Message ($new)" -m 'Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>'
if ($LASTEXITCODE -ne 0) { throw 'Commit failed.' }
& $git -C $root push
if ($LASTEXITCODE -ne 0) { throw "Push failed: v$new is committed here but not online. Sign in with: gh auth login, then gh auth setup-git (git must be on PATH), then git push." }
"Published v$new"
"claude.ai can take hours to notice. To pull it now: Plugins, Add, Manage marketplaces, ... next to layers-studio, Check for updates."
