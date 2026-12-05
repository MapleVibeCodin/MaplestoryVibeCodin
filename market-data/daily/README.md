# Daily market data collection (design + opt-in collector) — 2026-12-05

## Constraints recovered before designing (do not relax)
- HeneFM is the primary price source. Terms (henefm.com/terms) restrict **bulk storage, republication and deal/flip-finding**; the repository's established use is on-demand personal lookups (`../README.md`).
- Personal key: `/me`, `/market`, `/items/{id}/price`; 30 req/min, 2,400/day; distinct items/day recorded as 300 (2026-11-25) and 1,000 (2026-12-03) — unverified which is current, so this design stays far below both. History needs an approved `hfm_app_` key (not held).
- The key exists only on the Windows PC (DPAPI, `%LOCALAPPDATA%\HeneFM Personal Research\key.dpapi`); the installed client opens a GUI prompt when the key file is missing, which would hang an unattended task.
- Cloud sessions cannot reach henefm.com or the secondary market sites (sandbox proxy 403, see `docs/claude/CONNECTORS.md`).
- Public repository: raw API responses are never committed.

## Design
| Layer | Where | What | Limits |
|---|---|---|---|
| Collect | Windows scheduled task, once a day | `Collect-DailyMarket.ps1` calls the **already installed, verified** `Get-HeneFMPrice.ps1` for each watchlist item | ≤50 items (hard cap 100), ≥2.1 s between calls, one pass per UTC day (idempotent re-runs only fill missing items), stops on any rate-limit error, aborts if the key file is missing |
| Store | `%LOCALAPPDATA%\MapleResearch\daily\YYYY-MM-DD.jsonl` (private, local) | One JSON line per item: itemId, label, collectedUtc, source, raw response | Never uploaded to GitHub |
| Summarize | Cloud or PC | `summarize_daily.py <folder>` → `daily_summary.csv` of derived numeric fields; missing stays blank | Tested (`test_summarize_daily.py`) |
| Analyze | Claude Code session | Upload the CSV (or JSONL) → NX/crate/scroll skills use it as labelled HeneFM observations with asOf | Derived figures only in repo |
| Secondary sources (MetaCW, Cozy, maplestory-classic.com market.json, ClassicRank) | Not automated | Requires allowing their hosts for cloud sessions **and** checking each site's terms first | Labelled cross-checks only |

**Your decision needed:** a daily snapshot of a small personal watchlist kept privately is the narrowest form of "daily collection" possible with the current key. Confirm it fits your reading of HeneFM's terms before enabling the schedule; otherwise run the collector manually on demand (same script, no schedule).

## Install (Windows, one block) — needs your PC
Pinned to commit `883e7f1be1f58fb31f442fb706aa177975c67430` (includes the verifier fix so rate-limit and authorization errors stop the run); SHA256 of all three files verified; your existing watchlist is never overwritten; registers a daily task at 21:17 local time as your user (runs only while you are logged on), runs it once and shows the result. Wrapped in `& { }` so it does not change your console's settings.
```powershell
& { $ErrorActionPreference='Stop'; $ref='883e7f1be1f58fb31f442fb706aa177975c67430'; $dir=Join-Path $env:LOCALAPPDATA 'MapleResearch\daily'; New-Item -ItemType Directory -Path $dir -Force | Out-Null; $stage=Join-Path $env:TEMP ('maple_daily_'+[guid]::NewGuid().ToString('N')); New-Item -ItemType Directory -Path $stage | Out-Null; $base="https://raw.githubusercontent.com/MapleVibeCodin/MaplestoryVibeCodin/$ref/market-data/daily"; $files=@{'Collect-DailyMarket.ps1'='7DA12C4EF5E3FBC68A642EA7F44624B112EE469ABDDFFEE8302FE244F74A9942';'watchlist.example.json'='1520D62006C04E6419A7F97691AC567F69AA7F4D97E3CE8783407575F9325E47';'summarize_daily.py'='DF5F400F3A0D5851EAFB62E0A6321D47FB5E2BA42EC3262FC414BA086693ED7D'}; foreach($f in $files.Keys){ $p=Join-Path $stage $f; Invoke-WebRequest -UseBasicParsing "$base/$f" -OutFile $p; if((Get-FileHash $p -Algorithm SHA256).Hash -ne $files[$f]){ throw "Checksum failed: $f" } }; if(!(Test-Path (Join-Path $env:LOCALAPPDATA 'Get-HeneFMPrice.ps1'))){ throw 'Get-HeneFMPrice.ps1 is not installed; install the verified client first' }; if(!(Test-Path (Join-Path $env:LOCALAPPDATA 'HeneFM Personal Research\key.dpapi'))){ throw 'No saved HeneFM key; run Get-HeneFMPrice.ps1 once interactively first' }; foreach($f in 'Collect-DailyMarket.ps1','summarize_daily.py'){ Copy-Item (Join-Path $stage $f) (Join-Path $dir $f) -Force }; $wl=Join-Path $dir 'watchlist.json'; if(!(Test-Path $wl)){ Copy-Item (Join-Path $stage 'watchlist.example.json') $wl }; $script=Join-Path $dir 'Collect-DailyMarket.ps1'; $act=New-ScheduledTaskAction -Execute 'powershell.exe' -Argument ('-NoProfile -ExecutionPolicy Bypass -WindowStyle Hidden -File "'+$script+'"'); $trg=New-ScheduledTaskTrigger -Daily -At '21:17'; $set=New-ScheduledTaskSettingsSet -StartWhenAvailable -ExecutionTimeLimit (New-TimeSpan -Minutes 15); Register-ScheduledTask -TaskName 'MapleResearch Daily Watchlist' -Action $act -Trigger $trg -Settings $set -Description 'Personal HeneFM watchlist snapshot (on-demand client, capped, private)' -Force | Out-Null; & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $script; if($LASTEXITCODE -ne 0){ Write-Host "Collector exit code $LASTEXITCODE - see $dir\collector.log" -ForegroundColor Yellow } else { Write-Host "DAILY COLLECTOR INSTALLED. Files: $dir" -ForegroundColor Green } }
```
- Edit the watchlist: `notepad "$env:LOCALAPPDATA\MapleResearch\daily\watchlist.json"` (verified numeric item IDs only; at most 50).
- Disable: `Unregister-ScheduledTask -TaskName 'MapleResearch Daily Watchlist' -Confirm:$false` (keeps all collected files).
- Share with Claude (raw files stay out of GitHub): `py -3 "$env:LOCALAPPDATA\MapleResearch\daily\summarize_daily.py" "$env:LOCALAPPDATA\MapleResearch\daily" --out "$env:USERPROFILE\Desktop\daily_summary.csv"`, then attach `daily_summary.csv` in the Claude session.
- Superseded: an earlier block pinned to `3d1f62a` in this same pull request had a dead rate-limit stop; do not use it.

## Verification status (2026-12-05)
- `summarize_daily.py`: unit test executed in the cloud — passes.
- `Collect-DailyMarket.ps1` and the install block: **statically reviewed only**; not executed (no Windows PowerShell available in the cloud). First run on the PC is the qualification; paste the output back.
- Response fields, from the installed client's own display code: itemId, asOf, cheapestPrice, usualPrice, usualPriceBasis, sold24h.count, sold24h.averagePrice, listings, sellers, fewSellers. The summarizer flattens whatever numeric fields are present, so schema changes do not break it.
- Independent verifier (2026-12-05) found and this PR fixed: the dead rate-limit stop, plus `$ErrorActionPreference` leaking into the console and the summarizer not being installed.
