# MVP-FM-01 local synthetic FM dashboard (2026-12-06)
Issue #9; source report `chatgpt-reports/2026-12-06-prototype-first-dispatch.md` (blob d915fb4d). Claim made at branch head edcedb6.

## Use
- Launch (PowerShell, repo root): `python tools\fm_dashboard_20261206.py serve` (optional `--db PATH --port N`). Default DB: `~/.fm_synthetic_demo/fm_demo.db`, separate from every other database.
- Open `http://127.0.0.1:8765/`, press "Load demo data". Binds 127.0.0.1 only; requests with a non-loopback Host header get 403.
- Stop: Ctrl+C, or the "Stop server" button (POST /api/stop).
- Page shows: synthetic-only banner, empty state, room coverage/freshness (never/partial_only/stale/fresh at a fixed synthetic "now"), price stats with observations vs distinct listings, observed_sold_out vs unknown classes, synthetic portfolio from 1,000,000 meso.

## Evidence (Linux, Python 3.13.18; Windows NOT tested)
- `python3 tools/fm_dashboard_20261206.py test`: 7 ran, 7 OK, 0 failures. Covers empty data, invalid fixture (atomic reject), stale/partial coverage, accounting totals, idempotent import, restart persistence, HTTP end to end (load, idempotent reload, 403 bad host, stop, restart). Temp-dir cleanup errors are not suppressed.
- `python3 -m unittest discover -s tools -p 'fm_market_lab_ext_v2*.py'`: 12 ran, OK.
- Real launch on port 8765: demo load wrote 4 snapshots; Playwright page text showed banner, coverage 797/1/1/1, 13 observations / 10 distinct listings for variant a, transitions, portfolio; /api/stop then refused connections.
- Two expected values were first wrong in my own tests (13 vs 14 observations; unchanged 3 vs 2). Both were re-derived by hand from the fixtures and corrected; no code logic changed.

## Limits
Demo data only; not production; no scanner, collection, recommendation, transaction or input integration; Windows launch and SQLite cleanup unverified.
