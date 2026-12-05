# Software status, failing test cause and Windows validation steps (2026-12-05)

Nothing here was run on Windows or in the game. Linux results come from scratch copies in the cloud session.

## Failing test: `Scanner Nov 20/test_shop_inventory.py::test_sold_and_duplicate`
- **Cause: an outdated test, not a bug.**
  - The test expects duplicate matching rows to be returned as `[(0,'SOLD'),(5,'SOLD')]` with status `AMBIGUOUS`.
  - Commit `32d6cce` (v24.62.0, Nov 26) deliberately changed `pick_rows` to return no rows, with "Multiple sold matches · no highlight" or "Multiple exact matches · no highlight". AGENTS.md records this as "duplicate exact matches suppressed".
  - The test file was last edited at `8cd6900`, before that change, so it was never updated.
- **Checked by bisection:** the test passes at `32d6cce~1` and fails at `32d6cce`.
- The test is not in the `UPDATE_FM_RUSH.ps1` gate, so installs were never blocked.
- **Fix, not applied here:** update the expectation to the suppressed result. That edits an existing file, so it needs your approval.

## Unmerged work (all still on its own branch; nothing deleted)
| Branch / item | State |
|---|---|
| `checkpoint/*` (5 branches) | Equipment research. Copied to `scrolling-ev/recovered-checkpoint-branches/` |
| `fm-sprint/hybrid` ("The ultimate beast") | Hosted Windows test run 45969348478 passed 282/282 offline tests. FIX-004, FIX-005 and FIX-010 are still open. Linux runs fail only because the tests need Windows paths and `BEAST_PINNED_SCANNER` |
| `performance-lab/step-*` | Research steps up to Step 13; unmerged |
| MetaScanner v24.66.2, `fm-sprint/dual-engine`, `improve-name-locator`, `fm-rush-clean` | Diverged; unmerged; not reviewed line by line |
| FM Rush v24.63.7 / v24.63.8 (Dec 3) | On main through `INSTALL_POINTER_REPAIR.ps1`; 7/7 pinned files match; gate tests pass on Linux; no Windows confirmation |
| Maple Research Scanner v2.7 | Launcher on main; install and a fresh recording unconfirmed |

## Windows validation checklist (to run on the HP Victus)
For each app: install with its own pinned PowerShell command, run a short real session, then report the results back.
1. **Maple Research Scanner v2.7**
   - Install with the pinned v2.7 command in `cash-overlay-v1/`.
   - Record 10–15 minutes on one map.
   - Upload the core ZIP and JSON. Pass means the title shows v2.7, the export finishes and the journal check is clean.
2. **FM Rush v24.63.8**
   - Run `INSTALL_POINTER_REPAIR.ps1`. Its staged tests must all pass before it replaces any file.
   - Confirm the title, the shop hotkey and automatic shop placement in one FM room.
3. **The ultimate beast**
   - Re-run the hosted Windows workflow on `qa/beast-exact-full-regression-20261127` (free, public repo).
   - A live game test still needs your PC.

Until each result is reported, the status stays "not verified".
