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
Step 'layers-studio + windows-kit (your own skills)' @(
  'claude plugin marketplace add alisalmukhtar-afk/layers-studio',
  'claude plugin marketplace update layers-studio',
  'claude plugin install layers-studio@layers-studio',
  'claude plugin install windows-kit@layers-studio')
Step 'Elephant-Goldfish (fresh-eyes spec reviews for big builds)' @(
  'claude plugin marketplace add google/elephant-goldfish-model',
  'claude plugin install egm@egm')
Step 'Context7 (current docs for any library)' @(
  'claude plugin marketplace add anthropics/claude-plugins-official',
  'claude plugin install context7@claude-plugins-official')
Step 'Claude HUD (shows context use and what Claude is doing)' @(
  'claude plugin marketplace add jarrodwatts/claude-hud',
  'claude plugin install claude-hud@claude-hud')
Step 'unslop (/unslop strips AI tells from writing)' @(
  'npx -y skills add https://github.com/cursor/plugins --skill unslop --agent claude-code -y')

# --- video: HTML-to-video and editing your own footage -----------------------
if ($Video) {
  Need ffmpeg 'Gyan.FFmpeg'
  Step 'HyperFrames (make videos and animations from HTML)' @(
    'claude plugin marketplace add heygen-com/hyperframes',
    'claude plugin install hyperframes@hyperframes')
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
Write-Host "`nNext: open Claude Code, run /hud once to turn the HUD on, then start a new session." -ForegroundColor Yellow
