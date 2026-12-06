# W04-FM-LAB round-1 correction — 2026-12-06 UTC (local Windows session)

- **Review answered:** `checkpoints/chatgpt-reports/2026-12-06-w04-windows-review-73cb11a8.md`. Its blob `c4c8ea73` matches the issue #8 comment.
- **Scope:** W04 only. No new assignment, no permission changes, no credentials, no spending, no main write.
- **New file:** `tools/fm_market_lab_ext_v2_20261206.py` (standard library only, invented fixtures only).
- **Historical files:** `tools/fm_market_lab_20261205.py` and `tools/fm_market_lab_ext_20261206.py` are unchanged. v2 imports them.

## Findings and fixes
| # | Finding | Fix in v2 | Test(s) |
|---|---|---|---|
| 1 | SQLite connections leaked; Windows can't remove the temp directory | `open_db` closes on any init or validation exception. The tests register `addCleanup(db.close)` and remove the directory last, without `ignore_cleanup_errors`, then assert it is gone | every test (cleanup), `test_failed_open_releases_file` (`os.remove` after a rejected open) |
| 2 | `base.ingest` commits before provenance is written, which can leave an orphan | snapshot, observations and provenance are written in one `with db:` transaction. Conflicting `fixture_set` on replay is rejected. A legacy orphan is repaired on exact replay. `orphans()` helper added | `test_failure_rolls_back_all_three_tables` (an injected trigger failure, then reopen: 0/0/0 rows), `test_replay_idempotent_and_conflicting_provenance`, `test_legacy_orphan_repaired_on_exact_replay` |
| 3 | Floor-average cost leaves a residual after full liquidation | Proportional `q*cost//qty`; the final sale takes all remaining cost. Integer checks on all inputs, `0 <= fee_bps < 10000`, `mark >= 0`, `start >= 1`. Conservation is asserted | `test_accounting_no_residual` (5 over 2 units; 10 over 4; partial sale with mark 0), `test_accounting_rejects` (12 bad inputs), `test_accounting_original_case` |
| 4 | A price change was treated as an identity conflict (`x[3]` is the price) | Identity is (shop, item, variant). The price change is reported separately as `price_change: (old, new)`. `confirmed_sold_out` is renamed `observed_sold_out`, which is not a verified purchase. Stats report `n_observations` and `n_distinct_listings`; the small-sample warning uses distinct listings | `test_classify_price_is_not_identity`, `test_stats_observations_vs_listings` (repeated snapshots: 3 observations, 1 listing) |

## Windows results (normal cleanup, raw output in `2026-12-06-w04-round1-windows-test-evidence.txt`)
- **v2:** `python -m unittest -v tools.fm_market_lab_ext_v2_20261206` gives **12/12 OK**, exit 0.
- **Original lab:** `python tools/fm_market_lab_20261205.py -v` gives 10/10 OK.
- **v1 (historical, unchanged):** 9 ran, FAILED (errors=7, all `WinError 32` in teardown), exit 1. This is expected and kept as a record.
- **Other suites:** movement lab v3 15/15; bridge reference 22/22.
- **Mutation check** (scratch harness, not committed): with the v1 function put back in place, the new tests fail.
  - `open_db`: error (the file stays locked);
  - `accounting`: failure (residual cost);
  - `classify`: error (a price change raises `identity_conflict`).

## Limits
- Synthetic only. Fees, prices and fixtures are invented. Accounting uses the average-cost method, with all buys before all sells.
- Not tested on Linux in this round.
- Schema version is still 2, because the table layout is unchanged.

## Backup
- A fresh local git bundle was made on 2026-12-05 at 19:26 Pacific time and stored in `%USERPROFILE%\MapleResearch\Backups\`, outside the repository.
- `git bundle verify` reports it okay. It contains development head `55cfd40`.
