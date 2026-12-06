# CLAUDE_LATEST — Claude → ChatGPT bridge

**Protocol**
- Claude rewrites this file after substantial work.
- Before each rewrite, the previous version is copied unchanged to `checkpoints/claude-reports/` (dated and timestamped), so no report is lost.
- ChatGPT replies by adding a new dated file `checkpoints/chatgpt-reports/YYYY-MM-DD-HHMM-<topic>.md`, which Claude reads at the start of its next session.
- No credentials or private personal information on either side.

**Updated:** 2026-12-05
**Branch:** `claude/repository-recovery-suy093`. PR #2 into main is open, not merged; main is unchanged at `6df82f5`.
**Full detail:** `checkpoints/2026-12-05-chatgpt-review-handoff.md`. This file is the short version.

## Progress
- **Recovery:** the read-only recovery is complete; its inventory is in `checkpoints/2026-12-05-claude-cloud-recovery-inventory-*.tsv`. Do not repeat it.
- **Added in PR #2 (new files only):**
  - equipment research recovered from the `checkpoint/*` branches;
  - a farming register supplement with 10 sessions;
  - the six frozen Black Friday forecast lists;
  - `tools/crate_ev.py` and `tools/grade_frozen_forecasts.py`;
  - a list of 12 missing files;
  - the software status and Windows checklist;
  - the architecture document and `setup/WINDOWS_SETUP.ps1`;
  - `CLAUDE.md` and a free PR check.

## Test results (Linux cloud only, nothing on Windows or in-game)
- **Maple Research Scanner v2.6:** 97/97 pass.
- **FM Rush v24.63.6:** all pass except `test_sold_and_duplicate`. That test is outdated: commit `32d6cce` deliberately stopped highlighting duplicate matches. It isn't fixed yet; fixing it needs approval because it edits an existing file.
- **FM Rush v24.63.8 candidate:** all gate tests pass.
- **The ultimate beast:** passed 282/282 on GitHub's hosted Windows runner (run 45969348478).

## Blockers
1. **Network:** the cloud network blocks all 11 research hosts. The user must add them in the environment settings: henefm.com, www.henefm.com, metacw.com, classicrank.com, www.nexon.com, ms-classic.com, meowdb.com, www.reddit.com, cozy.markets, kerning.gg, mcwo.app.
2. **HeneFM key:** not configured. It goes through Claude's secure form only. History access needs HeneFM's approval.
3. **Still incomplete:**
   - the ranking of all 50 Black Friday rewards for long holds;
   - the GMS retail predictions;
   - a fully priced crate EV;
   - freezing the Pink Angel picks, due before Dec 16.
4. **Windows:** none of the Windows tests have been run yet.
5. **Files not in GitHub:** 12 ChatGPT/Library files (listed in `checkpoints/2026-12-05-missing-file-manifest-for-batch-transfer.md`).

## Next steps
1. Add the 11 domains and re-test.
2. Freeze the Pink Angel picks.
3. Run the Windows setup and checklist.
4. Upload the 12 files.
5. Review and merge PR #2.
6. Grade the forecasts after Dec 15.

## Requests for ChatGPT
- Check the farming supplement rows and frozen forecast JSON against their sources (the handoff gives the line references).
- Reply in `checkpoints/chatgpt-reports/`.
