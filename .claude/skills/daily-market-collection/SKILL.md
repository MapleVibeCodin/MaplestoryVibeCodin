---
name: daily-market-collection
description: Set up, run, extend or analyze the daily personal HeneFM watchlist snapshots (market-data/daily/), and plan any other recurring market data collection within API quotas and site terms. Use for "track prices daily", "daily data", watchlist changes, or analyzing collected snapshots.
---

# Daily market data collection

Read `market-data/daily/README.md` first (constraints, design, pinned install command, verification status).

## Rules
- Collection runs on the Windows PC with the existing DPAPI-protected client; the cloud never holds the HeneFM key and cannot reach henefm.com.
- Small personal watchlist (≤50 verified numeric IDs), once per day, ≥2.1 s spacing, stop on rate limit, no retries loop. Never expand into market-wide scraping, deal-finding, or republication (HeneFM terms). Quota conflict (300 vs 1,000 distinct/day) stays unresolved until `/me` output is seen — stay far below both.
- Raw JSONL stays private (local or Google Drive); only derived, labelled figures (with asOf) enter the public repo.
- Secondary sites: only after their hosts are allowed for cloud sessions and their terms are checked; always labelled as secondary.

## Tasks
- **Add items**: verify each item ID from an existing record or the item's HeneFM URL; give the user a one-line PowerShell edit or a full replacement `watchlist.json` block.
- **Analyze**: `python3 market-data/daily/summarize_daily.py <uploaded folder or .jsonl> --out /tmp/.../daily_summary.csv`, then feed the series into `nx-item-report`, `nx-crate-ev` (coupon item C) or `scroll-ev` (catalyst price). Missing days stay missing.
- **Change the collector**: update `Collect-DailyMarket.ps1`, rerun static review, recompute SHA256, pin the new commit in the README install block (new dated section; keep the old one), add a test where Python-side logic changes.
- **Cloud-side recurring work** (optional, needs the user's request): a Claude scheduled task can run daily analysis on whatever the user has uploaded/committed (e.g. "update NX coverage table", "grade the frozen forecast on Dec 15") — it cannot fetch HeneFM.
