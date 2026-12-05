---
name: henefm-lookup
description: Get current HeneFM prices through the user's verified Windows API client (on-demand, rate-limited), or parse HeneFM JSON the user pastes. Use whenever a calculation needs fresh HeneFM prices for specific item IDs.
---

# HeneFM on-demand price lookup

Defining records: `market-data/README.md` (CURRENT workflow, faster wrapper, banner failure, clipboard/execution-policy regressions, verified four-item refresh), `market-data/Get-HeneFMPrice.ps1`, `checkpoints/2026-11-25-henemarket-transcript-02-api-setup.md`, `checkpoints/2026-12-03-MASTER-TRANSITION.md` §7.

## Hard constraints
- The API key exists only on the user's PC, DPAPI-encrypted at `%LOCALAPPDATA%\HeneFM Personal Research\key.dpapi`. Never ask for it, print it, store it, or send it to a cloud session. Never ask the user to reset a working key.
- Terms (henefm.com/terms): on-demand personal lookups only — no bulk archive, republication, deal/flip finding, polling, or limit bypass. The cloud sandbox cannot reach henefm.com (proxy-blocked) — so lookups run on Windows.
- Limits: 30 req/min, 2,400/day, distinct items/day 300 (older record) vs 1,000 (Dec 3 record): read live limits from `/me`, default to 300. Space call starts ≥ 2,100 ms; stop on rate-limit errors, don't hammer.
- Personal key: `/me`, `/market`, `/items/{id}/price` only. History needs an approved `hfm_app_` key with history scope (not held).

## Command pattern (one block, already verified on the user's PC)
One PowerShell process, process-scoped ExecutionPolicy Bypass, `& script` with `6>$null`, regex-extract JSON (the client prints a "Prices from HeneFM" banner first), validate itemId and asOf, stop on first failure, clipboard only on full success:
```powershell
powershell.exe -NoProfile -ExecutionPolicy Bypass -Command { $ids=@(4130003,2040705); $s=Join-Path $env:LOCALAPPDATA 'Get-HeneFMPrice.ps1'; $out=@(); foreach($id in $ids){ $sw=[Diagnostics.Stopwatch]::StartNew(); $raw=(& $s -ItemId $id -Json 6>$null | Out-String); if($LASTEXITCODE -and $LASTEXITCODE -ne 0){throw "Lookup failed $id"}; $m=[regex]::Match($raw,'(?s)\{.*\}'); if(-not $m.Success){throw "No JSON for $id"}; $o=$m.Value|ConvertFrom-Json -ErrorAction Stop; $out+=$o; if($id -ne $ids[-1]){ Start-Sleep -Milliseconds ([Math]::Max(0,2100-$sw.ElapsedMilliseconds)) } }; $j=$out|ConvertTo-Json -Depth 8; $j|Set-Clipboard; Write-Host ("Copied {0} HeneFM prices to clipboard" -f $out.Count) -ForegroundColor Green }
```
Edit only `$ids` (validated numeric item IDs). The user pastes the clipboard into the same conversation opened on the PC (claude.ai in a browser or the Claude desktop app — the session is shared with the iPhone app). There is no Windows→iPhone clipboard sync, so this step needs the PC.

## After receiving JSON
Record `asOf` and source attribution; distinguish asking prices from reported sales; do not commit raw API responses — derived figures only, labelled with asOf.
