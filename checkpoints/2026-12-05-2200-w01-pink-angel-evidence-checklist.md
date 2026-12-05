# W01 — Pink Angel / NX forecast-evidence checklist (2026-12-05)

Program MAPLE-WEEK-2026-12-05, work ID W01, round 1. Trigger: issue #7; report blob `dabc39782444341bf596b592defa1a679176391b`. Existing records only; no network, no new market data, no frozen forecast retuned.

## Verified from existing records (recomputed on Linux with Python 3)
- **Item universe:** `2026-12-02-nx-crate-release-catalog.csv` lists 50 Pink Angel rows. Pull rates are all present and sum to 100.0%. Source: msclassicfashion.com/en/mystery (as recorded; not re-fetched).
- **Window:** Dec 2 08:00 UTC to Dec 16 07:59 UTC. Modeled final opening date Dec 23. Cost 3,500 NX per crate, 35,000 NX per 11.
- **Price coverage:** `2026-12-03-pink-angel-crate-ev-partial.md` has 24 of 50 items priced (24h sold averages, Dec 3 snapshot). Covered probability is 42.5%. Known EV contribution is 67,049.5 mesos per pull; both recomputed and match.
- **Not priced:** 26 items, 57.5% of probability mass. No full EV can be stated (`tools/crate_ev.py` refuses below 100% coverage).

## Conditional analysis (scenarios, not forecasts)
The recorded scenarios assume an average price for the unpriced 57.5%. They are copied from the partial file and not independently re-priced.

| Unpriced avg (mesos) | EV per pull | Profit per 11 |
|---|---|---|
| 50,000 | 95,799.5 | 32,878 |
| 70,000 | 107,299.5 | 155,583 |
| 100,000 | 124,549.5 | 339,640 |

The recorded break-even for the unpriced average is about 44,641 mesos. This rests on a bundle opportunity cost (coupon 145,700 per 5,000 NX; 11 crates = 35,000 NX), unsynchronized snapshots, and the stated 3% fee. All of it is Dec 3 data and stale.

## Missing inputs (blocking a frozen pick)
1. Prices for the 26 unpriced items. Needs HeneFM or an equivalent source; the network hosts are still blocked and the HeneFM key is not configured.
2. A fresh, synchronized price snapshot (Dec 3 data is two days old).
3. Palette and Aurora stamp eligibility and groups of five are unverified. A full Aurora EV is unverified.
4. Seven-day reward duration implies resale and wear value differ; no wear-demand data for these items is in the repo.

## Checklist before Dec 16
- [ ] Network access or an authorized source for the 26 prices (user action)
- [ ] Fresh snapshot with one timestamp
- [ ] Run `python3 tools/crate_ev.py <csv> --units percent --cost-nx 3500` at 100% coverage
- [ ] Freeze picks with timestamp, assumptions and the missing-input list
- [ ] Grade later with the frozen lists. The forecast grader remains safety-blocked; not retried.

## Limitations
Nothing here is a forecast or a pick. No frozen forecast was changed. No tests were added; the only check was the recomputation above.
