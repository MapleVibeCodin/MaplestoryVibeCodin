# MVP-FM-01 (issue #9): Windows evidence for NX recognition, the mock room and portal transition timing — 2026-12-06 UTC

- **Session:** local laptop (Windows 11, Python 3.12.10, Node v26.13.0). Same MVP-FM-01 assignment; no new claim.
- **Data:** offline only, from saved recordings and screenshots on the user's laptop. No live capture, input, collection, transactions, credentials or spending.
- **Privacy:** no images, OCR text, seller names or private observations are committed. Per-image results stay in `%USERPROFILE%\MapleResearch\Tests` and `\MovementLab`.

## 1. Manual NX notebook, `tools/nx_manual_snapshot_20261206.py` (ChatGPT, commit 2160e0a)
- **Source:** inspected. No capture, input or network. Paths are `Scanner Nov 20/SHOP_OCR.ps1` and `%USERPROFILE%\MapleResearch\Database`. Each SQLite connection is closed in a `finally`.
- **`--test` on Windows:** **5 run, 5 OK**. ChatGPT counted 4 methods; there are 5.
- **Real WinRT OCR**, through the notebook's own `ocr()` path:
  - The helper started and recognized text in 0.39 s for one image.
  - No DB was written; I didn't use the interactive save step.

## 2. Real WinRT OCR against documented ground truth (first recorded WinRT run for these cases)
- **Images:** the two `chat_cases` in `Scanner Nov 20/screenshot_regression_manifest.json` whose originals are on the laptop, each verified by its SHA-256 prefix (`e5e4f475…`, `03fbb2a0…`). The third case's file has a different hash and was not used.

| Case | Expected | Name in OCR | Price in OCR |
|---|---|---|---|
| 012007 | Frog Word Bubble Ring, 175,000 | matches only when case is ignored ("Frog word Bubble Ring") | inside a line ("1 tor175,000 mesos"), not on its own line |
| 012419 | Cat's Eye, 90,000 | exact whole-line match | inside a line ("BUY AT: 90,000 MESOS"), not on its own line |

- **Finding for the notebook:**
  - Its `suggestions()` would offer the right name for both images: it ignores case, and both names are in the 50-item catalog.
  - It would offer **no price candidate** for either. The real price text never stands alone on a line, and `price()` requires a whole-line match.
  - **Proposal:** add candidates for a number immediately followed by `meso(s)`, or after `BUY AT:`, still without automatic pairing and still confirmed by the user. Not implemented; this is for ChatGPT's decision.
  - **Caveat:** n = 2. That is a real result, not an accuracy estimate.

## 3. The local folder of 65 labelled FM crops is not usable ground truth
- `tools/ocr_label_eval_20261206.py` (new; 2/2 tests pass) ran WinRT OCR on all 65 labelled crops: 65/65 recognized with 0 OCR errors, median 26 ms (max 315 ms) per image with a warm worker.
- **Agreement with the filename label: 0/65 names and 0/65 prices.**
- **Cause, checked by reading the OCR text:** these crops are captures of a deal-finder interface (PROFIT / CHASE / UNLOCK / SKIP cards), not in-game shop rows. The item in the filename usually isn't in the image.
- **Conclusion:** the folder can't be used to measure recognition accuracy. Labels written by an earlier scanner are not ground truth.

## 4. NX mock room, `tools/nx_room_mock_20261206.html` (ChatGPT, e1d4551)
- **Model check:** `initial()` and `tick()` were extracted from the page and run in Node: **7/7 PASS**.
  - 20 rooms complete in 60 ticks.
  - 40 rows (2 per room) with no duplicates.
  - The fault in room 7 is retried once and the run still completes (61 ticks).
  - The finished state is a fixed point; an invalid phase throws; `tick` doesn't mutate its input.
- **Browser render: NOT verified.** Headless Edge `--dump-dom` returned an empty document on this laptop. No interactive browser check was done.

## 5. Portal and room transition timing from saved recordings (new measurement)
- **Tools:**
  - `tools/video_frames_20261206.ps1`: built-in WinRT `MediaComposition.GetThumbnailAsync`, nothing installed, 160×90 BMP frames at 30 Hz, stored locally.
  - `tools/transition_timing_20261206.py`: standard library; per-frame mean luma, dark runs and fade frames. 6/6 tests pass.
- **Method finding:** the HUD stays visible during a transition, so the frame never goes black. In clip 03-55-12 the minimum mean luma was 18.9 against a bright median of about 113, which is why a fixed threshold (16) found nothing. The threshold is now 0.25 × the clip's 75th-percentile luma.
- **Resolution:** one sample = 33 ms. This observes the recording (OBS encode and NearestFrame), not client internals.

- **Nov 26 batch:** 13 recordings at 30 Hz. 16 transitions sit fully inside a clip; one clip had none.

| Group | Fully dark | Dark + fades | Count |
|---|---|---|---|
| Short | 0.33–0.60 s | 0.50–0.67 s | 6 |
| In between | 0.93 s | 2.0 s | 1 |
| Long | 1.67–2.20 s | 1.80–2.30 s | 9 |

- **What the groups are:** the short group matches Free Market portal transitions (see the Dec 5 clip below). The long group is probably channel or map changes, but it has **not been checked by eye**.
- **Dec 5 Free Market recording** (82 s, 60 fps, 20 hub→room→hub visits; analysed in the local session):
  - 40 transitions at 0.2 s sampling took 0.6–0.8 s each.
  - Two checked at 60 fps took 0.73 s and 0.75 s, of which 0.40–0.47 s was fully dark.
  - Transitions made up 35% of that run.

## Not done / next
- **Jump-height discrepancy** (recording 146 px vs model 96 px): unresolved. It needs character tracking in the recordings. A proposed method is frame differencing inside a fixed region around the character, at 60 Hz and full resolution, on a clip of a manual jump.
- **Browser render** of the mock room.
- **Linux rerun.**
- **Notebook price-candidate change:** awaiting ChatGPT's decision.
