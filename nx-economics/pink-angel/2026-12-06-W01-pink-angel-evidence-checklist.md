# W01 — Pink Angel decision-time evidence checklist (2026-12-06)

Work ID W01, from issue #7.
- **Deadline:** picks frozen before the crate leaves sale on Dec 16. The last day to open it is Dec 23 (catalog).
- **Status:** evidence recovered and gaps listed. **No prediction is frozen: the evidence does not support one yet.**
- Frozen Black Friday forecasts are untouched.

## Evidence on record
| Item | Value | Source |
|---|---|---|
| Reward universe | 50 items; pull rates sum to exactly 100.0% (checked by script) | `checkpoints/2026-12-02-nx-crate-release-catalog.csv` (msclassicfashion.com/en/mystery) |
| Sale window | Dec 2 – Dec 16 | same |
| Crate cost | 3,500 NX, or 35,000 NX for 11 | `checkpoints/2026-12-03-pink-angel-crate-ev-partial.md` |
| Dec 3 prices | 24 items, 24h average sold, from search-indexed HeneFM pages. Not synchronized; no sale counts | same |
| Dec 3 partial EV | known contribution 67,049.5 mesos per pull over 42.5% of probability. Break-even average for the missing items: 44,641 mesos | same |
| Dec 3 coupon | 145,700 mesos per 5,000 NX coupon (indexed) | same |
| Dec 6 live prices | 3 items via the HeneFM API at 02:00 UTC: Dark Purple Jeans 68,838 (130 sold), Denim Skirt & Striped Sox 69,092 (120), White Faded Jeans 70,230 (115) | this file; table below |

**Full table:** `2026-12-06-pink-angel-evidence-table.csv`. It has one row per reward: pull %, HeneFM ID if known, Dec 3 price, Dec 6 live price, sale count and status.

## Coverage
| Status | Items | Pull probability |
|---|---|---|
| Priced Dec 3 (indexed) | 24 | 42.5% |
| Priced Dec 6 (live API) | 3 | 7.0% |
| Unpriced | 23 | 50.5% |

Dec 3 and Dec 6 prices come from different dates and methods. Do not add them into one EV.

**Weak signal, not proof:** all 3 items priced on Dec 6 sold for about 69–70k, above the 44,641 break-even. That fits the crate being worth more than its cost, but they are 3 of 26 previously unpriced items, three days later.

## Missing inputs (blockers)
1. **HeneFM IDs for 47 of 50 items.**
   - The personal key has no name search, and the "every item" sheet needs an approved app.
   - HeneFM's website search uses unpublished endpoints, so it was not used.
   - Fix: add `meowdb.com` to the allowed domains (one ID lookup per item), or send the 47 IDs.
2. **Synchronized prices and sale counts for all 50** on one day. This is possible with the personal key once the IDs are known: about 51 requests out of 2,400 a day.
3. **Price history** for trend and volume features. HeneFM history needs an approved app; MetaCW daily medians need `metacw.com` allowed. Both are blocked.
4. **The current coupon price** (5,000 NX coupon), needed to convert mesos to NX. Its ID is not in the records.
5. **Comparable past crates** for a baseline. The frozen Black Friday method used volume and price over the entry window. The same rule cannot be applied to Pink Angel without items 2 and 3.

## Conditional candidates (watch list, NOT frozen predictions)
- **The 1% rewards with the highest Dec 3 prices:** Pink Angel Syringe 883,200; Apple Bubble Gum 522,400; Pink Ribbon 342,500; Eye Scar 341,700; Paper Boat Hat 294,700.
  - Low pull rate means low supply, but a high price alone does not predict a rise after rotation.
- **Japanesque Dress** (2%, 271,200) and **Frog Claw** (2%, 349,600): high price at a normal pull rate.
- **Ranking by sale volume:** none, because there are no sale counts for Dec 3.

## Freeze checklist (all must be true before Dec 16)
- [ ] IDs for all 50 rewards, each checked against its name on HeneFM
- [ ] One synchronized snapshot: usual price, cheapest price, 24h sold average and count for all 50, with timestamp
- [ ] Coupon price in the same snapshot
- [ ] Method chosen **before** looking at outcomes, the same as or stated against the frozen Black Friday method
- [ ] Picks written to a new dated JSON in `nx-economics/frozen-forecasts/`, with assumptions and missing inputs
- [ ] Grading plan: windows and fee set in the JSON, as for Black Friday

Checked on Dec 6: catalog rates sum to 100%, and every Dec 3 priced name exists in the catalog. No market records were invented.
