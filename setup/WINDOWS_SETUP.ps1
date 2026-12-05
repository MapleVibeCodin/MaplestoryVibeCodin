# One-time setup for the HP Victus: repository copy + Claude Code, so Claude on
# your iPhone can work on this PC through Remote Control.
# Safe to re-run. Does not change permissions or disable confirmations.
# Never modifies an existing checkout that has local changes or another branch.
$ErrorActionPreference = 'Stop'
$repo   = Join-Path $env:USERPROFILE 'MaplestoryVibeCodin'
$origin = 'https://github.com/MapleVibeCodin/MaplestoryVibeCodin.git'

function Refresh-Path {
  $env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User')
}
function Ensure($cmd, [scriptblock]$install) {
  if (Get-Command $cmd -ErrorAction SilentlyContinue) { return }
  & $install
  if ($LASTEXITCODE -and $LASTEXITCODE -ne 0) { throw "Installing $cmd failed (exit $LASTEXITCODE)." }
  Refresh-Path
  if (-not (Get-Command $cmd -ErrorAction SilentlyContinue)) { throw "$cmd still not found. Open a new PowerShell window and run this again." }
}

Ensure git    { winget install --id Git.Git -e --source winget --accept-package-agreements --accept-source-agreements }
Ensure py     { winget install --id Python.Python.3.12 -e --source winget --accept-package-agreements --accept-source-agreements }
Ensure claude { irm https://claude.ai/install.ps1 | iex }

if (Test-Path (Join-Path $repo '.git')) {
  $url = git -C $repo remote get-url origin
  if ($url -notmatch 'MapleVibeCodin/MaplestoryVibeCodin') { throw "$repo points to $url, not this project. Nothing changed." }
  $branch = git -C $repo rev-parse --abbrev-ref HEAD
  $dirty  = git -C $repo status --porcelain
  if ($branch -ne 'main' -or $dirty) {
    Write-Warning "Left $repo unchanged (branch '$branch', local changes: $([bool]$dirty))."
  } else {
    git -C $repo pull --ff-only
    if ($LASTEXITCODE -ne 0) { throw "git pull failed (exit $LASTEXITCODE)." }
  }
} else {
  git clone $origin $repo
  if ($LASTEXITCODE -ne 0) { throw "git clone failed (exit $LASTEXITCODE)." }
}

Write-Host "Ready. To control this PC from your iPhone, run in a new terminal:"
Write-Host "  cd `"$repo`"; claude remote-control"
