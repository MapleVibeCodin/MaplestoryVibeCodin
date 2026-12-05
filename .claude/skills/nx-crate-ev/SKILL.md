---
name: nx-crate-ev
description: Compute or extend NX crate / Cash Shop bundle expected value, pull-rate coverage, daily EV backtests and crate production estimates (Teddy, Tania, Pink Angel, Black Friday, Grand Launch, Halloween, Founder, Aurora, new rotations). Use for any crate EV, pull rate, "is this crate worth opening", or rotation question.
---

# NX crate EV (100% coverage rule)

Defining records (read before computing): `checkpoints/2026-12-05-november-crate-bundle-ev-backtest.md` (current formula), `checkpoints/2026-12-05-strict-100-percent-crate-coverage-audit.md` (current coverage truth), `checkpoints/2026-12-05-crate-ev-daily-gap-recovery.md`, `checkpoints/2026-12-05-nx-crate-ev-continuation.md`, `checkpoints/2026-12-02-nx-crate-release-catalog.csv`, `checkpoints/2026-12-03-nx-winner-pull-rates-and-palette-valuation.json`, `checkpoints/2026-12-03-nx-coupon-normalized-aurora-history.md`, `checkpoints/2026-11-25-nx-crate-ev-state.md` (v1 historical).

## Rules
- A crate/date is **complete only when priced rewards cover 100% of verified pull probability**. Otherwise publish it as a *lower bound* with the coverage %. Never fill missing prices with guesses; never call 96% "complete".
- Pull rates need a cited source (msclassicfashion.com, metaroad.gg, gms-hub.com, official notice, or the user's private file — cite path/name). Sum must equal 100% ± rounding; record the source per item.
- Formula (current): bundle gross NX-equivalent = 11 × Σ(pᵢ × priceᵢ × 5000 / C), C = meso price of a 5,000-NX Selective 5-slot coupon on the same day; bundle cost 35,000 NX (standard) or 49,000 (premium); 3% fee applied to sales. Prices = same-day sold medians; label the source (HeneFM primary; MetaCW `/price-check/{id}`, maplestory-classic.com market.json, Cozy = labelled secondary).
- Coupon promos, maintenance-day timing, and partial days must be flagged, not smoothed.
- Keep a per-date coverage table: date, items priced / total, probability covered, EV (or lower bound), sources.

## Procedure
1. Reuse-first: load prior CSV/JSON results; only fill gaps listed as missing in the newest audit (e.g. Grand Launch 7 items, Halloween Cat Soul & Ragged Gomushin, Black Friday Frog rings Nov 25–28, Orange Hooded Zip-Up Dec 1, Tania <100% on all dates).
2. Coverage gate first: `python3 tools/crate_ev.py REWARDS.csv [cost_nx]` (columns reward,pull_rate,price_nx; exits 2 and prints only a priced-only partial EV unless coverage is 100%). Then compute the bundle/daily series with a script (Python/Node) saved under `checkpoints/` or `market-data/models/` with inputs pinned; print coverage before EV.
3. Use the `maple-researcher` agent for missing pull rates/prices (cited), `maple-verifier` to recompute from inputs.
4. Frozen forecasts: grade, never edit, `nx-economics/frozen-forecasts/*.json` with `tools/grade_frozen_forecasts.py`.
5. Save with `maple-checkpoint` (CSV + method note). Exact HeneFM history backtests remain blocked until an approved `hfm_app_` history key exists — say so rather than approximating.
