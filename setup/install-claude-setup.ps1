# Installs the recommended Claude Code setup from setup/RECOMMENDED.md on this Windows PC.
# Safe to run again: anything already installed is skipped or updated.
#
#   powershell -ExecutionPolicy Bypass -File setup\install-claude-setup.ps1            # core set
#   powershell -ExecutionPolicy Bypass -File setup\install-claude-setup.ps1 -Video     # + video tools
#   powershell -ExecutionPolicy Bypass -File setup\install-claude-setup.ps1 -AgentReach
#   add -DryRun to print every command without running it
param([switch]$Video, [switch]$AgentReach, [switch]$DryRun)
$ErrorActionPreference = 'Continue'
$results = [System.Collections.Generic.List[string]]::new()

function Step([string]$Name, [string[]]$Commands) {
  Write-Host "`n== $Name" -ForegroundColor Cyan
  foreach ($c in $Commands) {
    Write-Host "   > $c" -ForegroundColor DarkGray
    if ($DryRun) { continue }
    $global:LASTEXITCODE = 0
    Invoke-Expression $c
    # "marketplace add" fails harmlessly when it was added before
    if ($LASTEXITCODE -ne 0 -and $c -notmatch 'marketplace add') { $results.Add("FAILED  $Name  ($c)"); return }
  }
  $results.Add(($(if ($DryRun) { 'DRY-RUN ' } else { 'OK      ' })) + $Name)
}

function Need([string]$Exe, [string]$WingetId) {
  if (Get-Command $Exe -ErrorAction SilentlyContinue) { return }
  Step "Install $Exe" @("winget install --id $WingetId -e --accept-source-agreements --accept-package-agreements")
  $env:PATH = [Environment]::GetEnvironmentVariable('PATH', 'Machine') + ';' + [Environment]::GetEnvironmentVariable('PATH', 'User')
}

if (-not (Get-Command claude -ErrorAction SilentlyContinue) -and -not $DryRun) {
  throw 'Claude Code (the "claude" command) was not found. Install it first, then run this again.'
}
Need node 'OpenJS.NodeJS.LTS'
Need git 'Git.Git'

# --- core: every PC ---------------------------------------------------------
Step 'Your marketplace (layers-studio)' @(
  'claude plugin marketplace add alisalmukhtar-afk/layers-studio',
  'claude plugin marketplace update layers-studio')
# Each of these comes from your marketplace, which points at the author's own repo.
foreach ($p in 'layers-studio', 'windows-kit', 'extras', 'egm', 'context7', 'hud') {
  Step "Plugin $p" @("claude plugin install $p@layers-studio")
}

# --- video: HTML-to-video and editing your own footage -----------------------
if ($Video) {
  Need ffmpeg 'Gyan.FFmpeg'
  Step 'HyperFrames (make videos and animations from HTML)' @('claude plugin install hyperframes@layers-studio')
  Step 'ffmpeg-skill (cut, caption and export your own footage)' @('npx -y ffmpeg-skill setup')
}

# --- Agent Reach: read Reddit, X, YouTube and more ---------------------------
if ($AgentReach) {
  Need uv 'astral-sh.uv'
  # Only from GitHub: the PyPI package with the same name is a different project.
  Step 'Agent Reach' @(
    'uv tool install --force https://github.com/Panniantong/Agent-Reach/releases/latest/download/agent-reach.zip',
    'agent-reach setup')
}

Write-Host "`n== Summary" -ForegroundColor Cyan
$results | ForEach-Object { Write-Host "   $_" }
Write-Host "`nNext: open Claude Code, run /hud once (or /hud:hud) to turn the HUD on, then start a new session." -ForegroundColor Yellow
