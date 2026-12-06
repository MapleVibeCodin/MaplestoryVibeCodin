# Local Windows recovery and verification — 2026-12-06 03:22 UTC

The user requested this session ("START LOCAL PROJECT RECOVERY"). It ran on the user's laptop (Windows 11, Python 3.12.10, Node v26.13.0). It was a cheap resume (`/recover`), not a full recovery. No new assignment was started.

## Repository
- origin `MapleVibeCodin/MaplestoryVibeCodin`; `ls-remote` main `21aef25`; development branch `071ee1b` before this commit.
- The local branch was 17 commits behind and was fast-forwarded (`--ff-only`). No main write.

## Local storage (outside the repository, private)
- `%USERPROFILE%\MapleResearch\` holds 11 folders: Backups, ChatGPTArchives, ClaudeArchives, Database, Logs, MarketData, MovementLab, Recordings, Research, Screenshots, Tests.
- All are empty except Backups.
- **Backup:** one git bundle, made 2026-12-05 19:10 local time, about 166 MB. `git bundle verify` reports it okay and complete. Its development head is `5f90bb0`, so it is now 17 commits old.
- **No automated backup:** there is no backup script in the repository and no Windows scheduled task matching "Maple". The backup was made by hand once.

## Offline tests run on Windows (first Windows run of these)
| Test | Result |
|---|---|
| `python tools/fm_market_lab_20261205.py` | 10/10 OK |
| `python -m unittest tools.fm_market_lab_ext_20261206` (W04) | **9 ran, 7 errors**, 0 assertion failures |
| Same W04 tests with `TemporaryDirectory(ignore_cleanup_errors=True)` (scratch harness, not committed) | 9/9 OK |
| `node tools/movement_lab_v3/test_physics.js` | 15/15 |
| `node tools/bridge_decision_reference_20261205.js` | 22/22 |
| `node tools/synthetic_room_observation_20261205.js` | ran, synthetic output |

## W04 review finding (Windows only)
- `Tests.tearDown` calls `TemporaryDirectory.cleanup()`, but 7 tests leave the SQLite connection open. On Windows the open file cannot be deleted (`PermissionError: [WinError 32]`). The tests pass on Linux.
- **Proposed fix** (for the reviewed W04 round; the file was not edited because of the append-only rule):
  - close each `db` in the tests, or register `self.addCleanup(db.close)`;
  - or create the directory with `TemporaryDirectory(ignore_cleanup_errors=True)`.

## Not found or not done
- **Screenshot-recognition research exists in `Scanner Nov 20/`:** `SHOP_OCR.ps1`, `SCREENSHOT_REGRESSION.md`, `camera_alignment.py`, `fm_rush.py` and the variants in `priority-research/2026-12-03-*`.
  - It was inventoried only; nothing was run.
  - The `fm_rush` and pointer scripts drive the live client, so they stay outside the current authorized scope (no live-game automation).
- The local Database, MarketData and Recordings folders are empty; no private data was found or published.
- The two tracked `.pyc` files remain. Removing them still needs the user's approval.
