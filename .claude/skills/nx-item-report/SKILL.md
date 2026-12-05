---
name: nx-item-report
description: Write a fundamental analysis / buy-hold-sell report for an NX cosmetic or Cash Shop item (supply, demand, equipped counts, rarity, slot scarcity, class restrictions, liquidity, historical prices, NX-to-meso coupon normalization, long-hold ranking). Use for any NX item valuation, "should I buy/hold", Black Friday item, or ranking request.
---

# NX item fundamental report

Standard and policy (read first): `checkpoints/2026-12-03-nx-item-report-standard-and-research-index.md`, `checkpoints/2026-12-03-permanent-nx-fundamental-analysis-policy.md`, model report `checkpoints/2026-12-03-slime-stick-fundamental-analysis.md`, `checkpoints/2026-12-03-henefm-primary-pricing-source.md`, `checkpoints/2026-12-03-nx-mandatory-24h-average-acquisition-policy.md`, `checkpoints/2026-12-03-nx-stock-flow-consumption-palette-model.md`, `checkpoints/2026-12-03-nx-ranking-method-v3-all-obtainable-slot-scope.md`, `checkpoints/2026-12-03-MASTER-TRANSITION.md` §4–9.

## Pricing rules
- HeneFM is primary. **Acquisition price = HeneFM trailing 24h average sold price.** Representative value = mean(lowest ask, 24h avg sold, recent quantity-weighted median) when all three exist. Quick-sale value and liquidity reported separately.
- Secondary sources (MetaCW, Cozy.markets, mesos.watch, maplestory-classic.com, ClassicRank wear counts, Club FM) are labelled cross-checks, never disguised HeneFM prices.
- NX-equivalent = P × 5000 / C (C = 5,000-NX Selective 5-slot coupon meso price, same day). Latest recorded: 31.24 mesos/NX on Dec 5 — re-verify.
- HeneFM history tables: use "View as a table" / indexed 7d/30d variants; normalize timezone (UTC vs Taipei unverified), dedupe overlapping intervals; missing sales stay missing.

## Report sections (same order as the Slime Stick standard)
Production/original supply → remaining supply and consumption (palette conversion floor) → genuine demand and rarity-adjusted demand (equipped counts, class/slot restrictions) → liquidity (sales/day, sellers, listings) → price history (daily, coupon-normalized) → valuation (acquisition, representative, quick-sale) → long-hold score (v3 weights 30/25/20/5/6/4/10) → risks and unknowns → decision with 14–30 day horizon. Every number labelled observed/estimated/missing with source and timestamp.

## Procedure
Reuse prior item rows (`checkpoints/2026-12-0*-nx-*.csv|json`, `2026-12-02-black-friday-all-50-market-audit.csv`). Prices the user can only get on Windows → `henefm-lookup`. Save via `maple-checkpoint`.
