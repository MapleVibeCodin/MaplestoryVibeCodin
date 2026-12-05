---
name: scanner-release
description: Change, test and release the user's Windows tools — FM Rush desktop scanner + browser extension (Scanner Nov 20/), Maple Research Scanner / Cash Overlay (cash-overlay-v1/), v2.7 launcher, overlays, EXP/meso scanners, G HUB macros. Use for bug reports with screenshots/videos, calibration fixes, new scanner features, or install/update commands.
---

# Scanner / overlay change and release

Defining records: `AGENTS.md` (FM Rush dated logs, mandatory delivery workflow, retention policy), `Scanner Nov 20/READ_ME_FIRST.txt` (stale versions — trust source), `Scanner Nov 20/UPDATE_FM_RUSH.ps1`, `Scanner Nov 20/priority-research/2026-12-03-*/` (unmerged builds v24.63.7/.8), `cash-overlay-v1/INSTALL.ps1`, `cash-overlay-v1/fixes/*.md`, `cash-overlay-v1/v27-preview/`, branch `performance-lab/*` and `fm-sprint/*` histories.

## Current runtime facts (verify in source each time)
- FM Rush desktop v24.63.6 (`fm_rush.py` title), extension v24.56.1 (`manifest.json`). Unmerged opt-in builds: manual-selection, prehighlight, auto-shop v24.63.7, pointer-repair v24.63.8.
- Cash scanner live v2.6 `f15375f27f622946586dd3e8dfbab83da118d614`; v2.7 additive launcher `8b3f9ef8b0452d437d357a79277a627f0c855b07`.
- Extension reads only rendered HeneFM `/flips/deals` DOM; no extra HeneFM requests; localhost bridge 127.0.0.1:18773.

## Procedure
1. Read the relevant failure records first; reproduce from the user's evidence (screenshot/video measurements in native pixels). Never guess calibrations from one screenshot for all rooms — isolate room/resolution.
2. Make the smallest targeted change; preserve UI, passive/read-only behavior, manual clicks, config and archives.
3. Add a regression fixture; run `bash .claude/hooks/run_tests.sh "Scanner Nov 20|cash-overlay"` (unittest loader — direct `python test_x.py` silently runs nothing in files without `unittest.main()`). Report executed vs staged-for-Windows tests separately. Known: `test_entrance_marker.py` needs tkinter; `test_shop_inventory.py::test_sold_and_duplicate` is stale since v24.62.0 (not run by the updater).
4. Write the failure record (symptom, demonstrated cause or "unverified", fix, fixture, result).
5. Commit on the `claude/*` branch; pin the exact commit SHA in the installer command; deliver via `windows-powershell-delivery`. Extension changes: add `-UpdateExtension` and tell the user to reload the extension and the HeneFM tab.
6. Never claim live Windows/game validation without the user's output; log the user's pasted results verbatim.
