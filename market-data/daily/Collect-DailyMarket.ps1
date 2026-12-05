# Daily personal watchlist price snapshot — Windows PowerShell 5.1.
# Uses the user's already-installed, verified client (%LOCALAPPDATA%\Get-HeneFMPrice.ps1) and its DPAPI key.
# Personal on-demand research only: small fixed watchlist, once per UTC day, private local storage,
# no republication, no deal-finding, no polling, no limit bypass. See market-data/daily/README.md.
[CmdletBinding()]
param(
    [string]$Watchlist = (Join-Path $env:LOCALAPPDATA 'MapleResearch\daily\watchlist.json'),
    [string]$OutDir    = (Join-Path $env:LOCALAPPDATA 'MapleResearch\daily'),
    [ValidateRange(1,100)][int]$MaxItems = 50,      # hard cap, far below the 300 distinct/day personal limit
    [ValidateRange(2100,60000)][int]$SpacingMs = 2100, # >= 2.1 s between call starts (< 30/min)
    [switch]$Force                                     # re-run even if today's snapshot is complete
)
$ErrorActionPreference = 'Stop'
$client  = Join-Path $env:LOCALAPPDATA 'Get-HeneFMPrice.ps1'
$keyFile = Join-Path $env:LOCALAPPDATA 'HeneFM Personal Research\key.dpapi'
$day     = (Get-Date).ToUniversalTime().ToString('yyyy-MM-dd')
New-Item -ItemType Directory -Path $OutDir -Force | Out-Null
$out     = Join-Path $OutDir "$day.jsonl"
$log     = Join-Path $OutDir 'collector.log'
function Log([string]$m) { $line = '{0:o} {1}' -f (Get-Date), $m; Add-Content -LiteralPath $log -Value $line; Write-Host $line }

if (!(Test-Path -LiteralPath $client))  { Log 'ABORT: Get-HeneFMPrice.ps1 not installed'; exit 2 }
if (!(Test-Path -LiteralPath $keyFile)) { Log 'ABORT: no saved HeneFM key (run Get-HeneFMPrice.ps1 once interactively); will not open a key prompt unattended'; exit 2 }
if (!(Test-Path -LiteralPath $Watchlist)) { Log "ABORT: watchlist missing at $Watchlist"; exit 2 }

$items = @((Get-Content -LiteralPath $Watchlist -Raw | ConvertFrom-Json).items | Where-Object { $_.id -match '^\d{1,9}$' })
if ($items.Count -eq 0) { Log 'ABORT: watchlist has no valid numeric item ids'; exit 2 }
if ($items.Count -gt $MaxItems) { Log "ABORT: watchlist has $($items.Count) items > cap $MaxItems"; exit 2 }

$done = @{}
if ((Test-Path -LiteralPath $out) -and -not $Force) {
    foreach ($l in Get-Content -LiteralPath $out) { try { $done[[string]($l | ConvertFrom-Json).itemId] = $true } catch {} }
}
$todo = @($items | Where-Object { -not $done.ContainsKey([string]$_.id) })
if ($todo.Count -eq 0) { Log "Already complete for $day ($($items.Count) items)"; exit 0 }
Log "Collecting $($todo.Count) of $($items.Count) watchlist items for $day"

$ok = 0; $failed = 0; $consecutive = 0; $stop = $false
foreach ($it in $todo) {
    $sw = [Diagnostics.Stopwatch]::StartNew()
    try {
        # The client reports failures with Write-Host (stream 6) + exit 1, so capture stream 6 and check the exit code.
        $global:LASTEXITCODE = 0
        $raw = (& $client -ItemId ([int]$it.id) -Json 6>&1 | Out-String)
        $code = $LASTEXITCODE
        $http = [regex]::Match($raw, 'HeneFM HTTP error: (\d+)')
        if ($http.Success) { throw ('HTTP ' + $http.Groups[1].Value) }
        if ($code -ne 0) { throw "client exit code $code" }
        $m = [regex]::Match($raw, '(?s)\{.*\}')
        if (-not $m.Success) { throw 'no JSON in client output' }
        $price = $m.Value | ConvertFrom-Json -ErrorAction Stop
        $rec = [ordered]@{ itemId = [int]$it.id; label = $it.label; collectedUtc = (Get-Date).ToUniversalTime().ToString('o'); source = 'henefm.com personal API /items/{id}/price'; response = $price }
        Add-Content -LiteralPath $out -Value ($rec | ConvertTo-Json -Depth 10 -Compress) -Encoding UTF8
        $ok++; $consecutive = 0
    } catch {
        $failed++; $consecutive++
        $msg = $_.Exception.Message -replace 'hfm_[A-Za-z0-9_-]+', '[REDACTED]'
        Log "Item $($it.id) failed: $msg"
        if ($msg -match 'HTTP (429|401|403)') { Log 'Stopping: rate limit or authorization error (no retries by design)'; $stop = $true }
        elseif ($consecutive -ge 2) { Log 'Stopping: two consecutive failures'; $stop = $true }
    }
    if ($stop) { break }
    if ($it -ne $todo[-1]) { Start-Sleep -Milliseconds ([Math]::Max(0, $SpacingMs - $sw.ElapsedMilliseconds)) }
}
Log "Done $day ok=$ok failed=$failed file=$out"
if ($failed -gt 0) { exit 1 } else { exit 0 }
