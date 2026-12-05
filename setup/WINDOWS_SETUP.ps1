# One-time setup for the HP Victus: repository copy + Claude Code, so Claude on
# your iPhone can work on this PC through Remote Control.
# Safe to re-run. It does not change permissions or disable confirmations.
$ErrorActionPreference = 'Stop'
$repo = Join-Path $env:USERPROFILE 'MaplestoryVibeCodin'

if (-not (Get-Command git -ErrorAction SilentlyContinue)) { winget install --id Git.Git -e --source winget }
if (-not (Get-Command py -ErrorAction SilentlyContinue)) { winget install --id Python.Python.3.12 -e --source winget }
if (-not (Get-Command claude -ErrorAction SilentlyContinue)) { irm https://claude.ai/install.ps1 | iex }

if (Test-Path (Join-Path $repo '.git')) { git -C $repo pull --ff-only }
else { git clone https://github.com/MapleVibeCodin/MaplestoryVibeCodin.git $repo }

Write-Host "Ready. To control this PC from your iPhone, run in a new terminal:"
Write-Host "  cd `"$repo`"; claude remote-control"
Write-Host "Then open the Claude app on your iPhone; the session appears under Claude Code."
