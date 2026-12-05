---
name: scroll-ev
description: Equipment, scrolling, catalyst-crafting and level-50 gear decisions for MapleStory Classic (scroll EV, cost per stat, openers, catalyst craft EV, Steel Slain/Avarice claws, throwing stars, budget allocation, arbitrage gates, alert thresholds). Use for any scroll/craft/gear upgrade or equipment profitability question.
---

# Scroll / catalyst / equipment EV

Defining records: `scrolling-ev/README.md` (v1.0 engine), `scrolling-ev/RESEARCH_HANDOFF.md`, `scrolling-ev/CATALYST_RESEARCH.md`, `OVERALL_RESEARCH.md`, `CAPE_RESEARCH.md`, `GLOVE_RESEARCH.md`, the Dec 1–3 files in `scrolling-ev/` (Avarice, Slain, catalyst refresh), `level-50-equipment-upgrades/README.md` + `LATEST.md`, `scrolling-ev/records/` (attempt ledgers).

## Standing rules (user-set; newest dated record wins — check before applying)
- Self-scroll from clean bases; no citizenship-gated acquisition/recipes; no AP resets (no DEX→LUK). Buying finished/pre-scrolled gear was proposed but **not accepted** for personal gear; Dec 1–3 Avarice/Slain buy/resale work is labelled meso-making.
- Objective: highest displayed range; crit and combat damage reported separately. Always report **cost per stat**.
- Failed 4-slot zero-stat openers are NPC-sold. Overall-only: 100% Lesser allowed. Earrings: check the newest record (no-Lesser rule vs later allowance conflict is documented).
- Catalyst outcome convention 75% Intermediate / 20% Greater / 5% Chaos; armor/weapon catalyst stat 15% / 25% / 60% (user estimate). Catalyst price is a **current market input** (70k in older records; 96–115k Dec 1–2) — refresh, don't reuse.
- Weaponcrafting is capped at level 9 → Slain not craftable (Dec 1–2 records).
- Arbitrage gates: ≥24 qualifying cheap listings/24h, ≥10k net per transaction, ≤1–2h liquidation, buy/sell ≤90% of 24h avg sold, 3% fee.

## Tools
- `node -e "const e=require('./scrolling-ev/scrolling_ev_engine.js'); console.log(JSON.stringify(e.solve({...})))"` — finite-slot DP with renewal (see README for the input schema; regression: 5 slots, +7 target → 316,000).
- Catalyst net EV = 0.97·(0.75·I + 0.20·G + 0.05·C) − (catalyst + materials + fee); compute break-even catalyst price and multinomial loss probability for N crafts.
- Slain recurrence V(a,r): `scrolling-ev/2026-12-03-slain-profitability-recovery-and-model.md`.
Missing Python/Numba DP code from Nov 25–27 was never committed (results only) — if rebuilding, save the code this time.

## Procedure
Reuse prior tables → get fresh prices via `henefm-lookup` (Windows) or labelled secondary sources → compute with saved script → append attempt results to `scrolling-ev/records/` ledgers (append, don't overwrite) → `maple-checkpoint`.
