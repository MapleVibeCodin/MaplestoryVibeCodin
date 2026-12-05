# Handoff for independent review by ChatGPT — 2026-12-05 (Claude Code cloud session)

**Branch:** `claude/repository-recovery-suy093`
**Base:** main `6df82f598111599b0d8cb95e287fa0cc7cddcbdd`, unchanged.
**Pull request:** #2, https://github.com/MapleVibeCodin/MaplestoryVibeCodin/pull/2, open and not merged.
- Branch commits: `a1812fc` (recovery record), `384497f` (Phase 2), `3ab2c9d` (efficiency rules), and the commit that adds this file.
- Only new files were added; no existing file was changed, renamed or deleted.

## Accomplished
1. **Read-only recovery of main and all 35 branches.**
   - Main has 1,099 commits and 785 files; there are 1,446 commits across all branches; `git fsck` is clean.
   - The findings were saved in an inventory of every file plus a recovery report.
   - Files were indexed and syntax-checked; only the master, handoff and Dec 1–5 files were read in full.
2. **Gaps found that the existing indexes miss.**
   - `checkpoints/LATEST.md` stops at Nov 30.
   - FM Rush v24.63.7 and v24.63.8 have no handoff note.
   - "The ultimate beast" (`fm-sprint/hybrid`) is never summarized on main.
   - Equipment research on `checkpoint/*` is marked "not recovered" but exists on those branches.
   - The farming register is missing 10 sessions.
3. **Equipment research recovered.** The files on the 5 `checkpoint/*` branches were copied unchanged and checked against their original hashes.
4. **Farming register supplement.** Adds the 10 missing Nov 30 – Dec 1 sessions; unknown values are left blank.
5. **Frozen Black Friday forecasts.** All 6 lists were copied unchanged into JSON. They are graded on Dec 13–15 median prices against Nov 29 – Dec 1 entry prices, coupon-normalized, after a 3% fee.
6. **Missing-file manifest.** Lists the 12 files cited in GitHub but absent from it.
7. **Failing-test cause.** `Scanner Nov 20/test_shop_inventory.py::test_sold_and_duplicate` was not updated after commit `32d6cce` (v24.62.0), which deliberately suppresses duplicate matches.
   - Bisection: the test passes at `32d6cce~1` and fails at `32d6cce`.
   - It is not in the updater's test gate. The test itself has not been fixed.
8. **Infrastructure:** hybrid architecture document, Windows setup script, compact `CLAUDE.md` with usage-efficiency rules, and a free PR validation workflow.
9. **Verbatim archive** of the exchanges, with supplement 01. Final replies 3 and 4 and this handoff request are not yet archived.

## Files added on this branch
- `.github/workflows/validate-additions.yml`
- `CLAUDE.md`
- `cash-overlay-v1/research/2026-12-05-personal-farming-session-register-supplement-01.tsv`
- `checkpoints/2026-12-05-claude-cloud-master-recovery-6df82f5.md`
- `checkpoints/2026-12-05-claude-cloud-recovery-inventory-branches.tsv`
- `checkpoints/2026-12-05-claude-cloud-recovery-inventory-main.tsv`
- `checkpoints/2026-12-05-claude-cloud-recovery-verbatim-exchange.md`
- `checkpoints/2026-12-05-claude-cloud-recovery-verbatim-supplement-01.md`
- `checkpoints/2026-12-05-claude-hybrid-architecture.md`
- `checkpoints/2026-12-05-missing-file-manifest-for-batch-transfer.md`
- `checkpoints/2026-12-05-software-status-and-windows-validation.md`
- `nx-economics/frozen-forecasts/2026-12-05-black-friday-frozen-forecasts.json`
- `scrolling-ev/recovered-checkpoint-branches/LATEST-additions-from-branches.md`
- `scrolling-ev/recovered-checkpoint-branches/MANIFEST.tsv`
- `scrolling-ev/recovered-checkpoint-branches/README.md`
- `scrolling-ev/recovered-checkpoint-branches/armor-catalyst-odds-2026-11-25/2026-11-25-claw-lesser-70k.md`
- `scrolling-ev/recovered-checkpoint-branches/armor-catalyst-odds-2026-11-25/BOOTS_RESEARCH.md`
- `scrolling-ev/recovered-checkpoint-branches/armor-catalyst-odds-2026-11-25/CLAW_CATALYST_RESEARCH.md`
- `scrolling-ev/recovered-checkpoint-branches/armor-catalyst-odds-2026-11-25/CLAW_RESEARCH.md`
- `scrolling-ev/recovered-checkpoint-branches/armor-catalyst-odds-2026-11-25/GLOVE_5M_COMPARISON.md`
- `scrolling-ev/recovered-checkpoint-branches/boots-5m-2026-11-25/BOOTS_RESEARCH.md`
- `scrolling-ev/recovered-checkpoint-branches/claw-5m-2026-11-25/CLAW_RESEARCH.md`
- `scrolling-ev/recovered-checkpoint-branches/hat-accuracy-baseline-2026-11-26/CLAW_CATALYST_RESEARCH.md`
- `scrolling-ev/recovered-checkpoint-branches/hat-accuracy-baseline-2026-11-26/HAT_RESEARCH.md`
- `scrolling-ev/recovered-checkpoint-branches/shared-5m-range-2026-11-26/SHARED_5M_RANGE.md`
- `setup/WINDOWS_SETUP.ps1`
- `tools/__pycache__/crate_ev.cpython-313.pyc`
- `tools/__pycache__/grade_frozen_forecasts.cpython-313.pyc`
- `tools/crate_ev.py`
- `tools/grade_frozen_forecasts.py`
- `checkpoints/2026-12-05-chatgpt-review-handoff.md` (this file)

## Tests (Linux cloud only; nothing run on Windows or in-game)
**Passed:**
- **Maple Research Scanner v2.6:** 17 suites, 97 tests.
- **FM Rush v24.63.6:** every suite except one test.
- **FM Rush v24.63.8 candidate:** all gate suites (7/7 pinned files match).
- **New scripts:** `tools/crate_ev.py` and `tools/grade_frozen_forecasts.py` on sample data only.

**Failing:**
- `test_sold_and_duplicate`: an outdated expectation; cause documented above.

**Could not run here:**
- **The ultimate beast:** it needs Windows paths. Hosted Windows run 45969348478 passed 282/282 (seen via the API).
- `setup/WINDOWS_SETUP.ps1` and `.github/workflows/validate-additions.yml`: neither has been run yet.

## Usage optimizations
**Implemented:**
- `CLAUDE.md` as the compact entry point: start from the recovery inventory and never repeat the recovery.
- Search with `git grep`, then read only the matching line ranges.
- Deterministic scripts in `tools/` for crate EV and forecast grading.
- No subagents unless asked; short replies.
- A free GitHub Actions check on PRs.

**Not implemented:**
- **SQLite full-text search index:** the attempt was stopped by a safety check in the session and not retried.
- **Strict append-only enforcement:** the workflow only lists changes to existing files and warns.
- **Market data cache:** blocked by network access.

## Blockers
1. **Cloud network:** all 11 research hosts get HTTP 403 from the proxy. They are henefm.com, www.henefm.com, metacw.com, classicrank.com, www.nexon.com, ms-classic.com, meowdb.com, www.reddit.com, cozy.markets, kerning.gg and mcwo.app. Programmatic allowlist requests were rejected; the user must add them in the environment settings.
2. **HeneFM:** the API key is not configured. History and bulk access require an approved app.
3. **Still incomplete:** the all-50 long-hold ranking, the GMS retail predictions, a fully priced crate EV, and freezing the Pink Angel picks (due before Dec 16).
4. **Not confirmed on Windows:** Scanner v2.7, FM Rush v24.63.8 and the ultimate beast's live behavior.
5. **Not available to Claude:** the 12 ChatGPT/Library files and the private recordings.

## iPhone and Windows setup
- **iPhone:** use the Claude app for cloud sessions, and to steer and approve the PC session.
- **Windows (HP Victus):** run `setup/WINDOWS_SETUP.ps1` once. It installs Git, Python 3.12 and Claude Code if missing, and clones or updates the repo to `%USERPROFILE%\MaplestoryVibeCodin`.
- Then run `claude remote-control` in that folder. The session appears in the iPhone app. Permission prompts stay on.

## Security and credentials
- The repository is public: no credentials, balances, account names or private recordings in it.
- The HeneFM key goes only through Claude's secure credential form after the hosts are allowed. It is never put in chat, files or environment variables.
- Respect HeneFM's limits: 30 requests per minute and 2,400 per day.
- Spending limit: Claude Pro at $20/month, $0 extra. Free GitHub Actions minutes depend on the repository staying public.

## Recommended next steps
1. Add the 11 domains, then re-test connectivity.
2. Freeze the Pink Angel picks before Dec 16.
3. Run the Windows setup, then the checklist in `checkpoints/2026-12-05-software-status-and-windows-validation.md`.
4. Upload the 12 missing files in one batch.
5. Review and merge PR #2.
6. With approval, update the outdated test expectation.
7. Grade the frozen forecasts after Dec 15 using `tools/grade_frozen_forecasts.py`.

## Review requests for ChatGPT
- Check the 10 farming supplement rows against their source files in `cash-overlay-v1/research/`.
- Check that the frozen forecast JSON matches lines 30–32 of `checkpoints/2026-12-03-nx-top-five-regime-and-rank-regression-validation.md` and line 23 of `checkpoints/2026-12-03-nx-cross-game-economics-and-divergence-test.md`.
- Review the reasoning for the failing-test cause, and the setup script, before anyone runs it.
