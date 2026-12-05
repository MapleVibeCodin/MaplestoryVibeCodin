---
name: maple-resume
description: Resume any MapleStory project from GitHub without losing continuity. Use at the start of every MapleStory session, when the user says "resume", "start GitHub memory", "resume checkpoint", "continue", or before any substantive MapleStory research, scanner or market work. Runs the established recovery protocol and the ten continuity checks.
---

# Resume MapleStory work (established recovery protocol, Claude edition)

Source of the protocol: user preferences (steps 1–10), `checkpoints/2026-11-29-full-repository-resume.md`, `checkpoints/2026-12-03-MASTER-TRANSITION.md` §1–2, `checkpoints/2026-12-03-user-pasted-master-recovery-verbatim.txt`. This skill operationalizes them; it does not relax them.

## Steps
1. **Verify remote main twice**: `git ls-remote origin refs/heads/main` (twice, a second apart; also `gh api repos/MapleVibeCodin/MaplestoryVibeCodin/branches/main --jq .commit.sha`). Report the SHA. If the clone is shallow: `git fetch --unshallow origin main` (the SessionStart hook does this in the background in cloud sessions).
2. **Read, in order**: `AGENTS.md` (top: mandatory rules; the "Resume now" and "Permanent retention policy" sections; then the section for the project at hand), `checkpoints/LATEST.md` (head rules + tail), `checkpoints/2026-11-29-full-repository-resume.md`, `cash-overlay-v1/NEXT_CHAT_HANDOFF.md` (last section), `checkpoints/2026-12-01-v27-installed-launcher-new-chat-handoff.md`, then `PROJECT_INDEX.md`, then the ChatGPT bridge: `checkpoints/CLAUDE_LATEST.md` and any `checkpoints/chatgpt-reports/` file newer than the last `checkpoints/claude-reports/` snapshot (ChatGPT findings to act on or rebut with evidence). Large files: read in contiguous numbered ranges (Read tool offset/limit); never mark a file read because it was listed.
3. **Recover newer records**: check unmerged session work first (`git branch -r | grep claude/` and `git log origin/main..origin/<branch> --stat`; the SessionStart hook lists them) — read those transcripts/checkpoints too. `LATEST.md` stopped at 2026-11-30. Run `ls checkpoints | sort | tail -40` and `git log --since=<last checkpoint date> --format='%ad %h %s' --date=short origin/main` and read every dated file newer than the last checkpoint you trust, plus the project's own handoff (see PROJECT_INDEX.md "Entry files").
4. **Reuse-first gate** (`checkpoints/2026-12-03-MASTER-TRANSITION-REUSE-FIRST-NX-QUEST-EV.md`): before computing anything, grep for prior results (`git grep -n -i "<item/map/topic>"`, `git log -S"<term>" --oneline`). Prior failure records: `cash-overlay-v1/fixes/`, AGENTS.md dated logs, `Scanner Nov 20/transcripts/`.
5. **Ten continuity checks** — report each as Verified / Partial / Not checked, with evidence:
   1. Remote main SHA + ancestry of the last checkpoint commit.
   2. Runtime versions/pins in source vs docs (FM Rush `fm_rush.py` title + `browser_extension/manifest.json`; Cash scanner v2.6 `f15375f…`, v2.7 launcher `8b3f9ef…`).
   3. Architecture/source actually present for the task (read the real files).
   4. Project data assets and calibrations (registers, CSVs, raw exports, pull-rate catalogs) and their dates.
   5. Prior failure records relevant to the task.
   6. Standing report formats and rules (farming metrics order, NX 100% coverage, HeneFM terms, scrolling rules).
   7. Installer/updater and the one-block PowerShell delivery pattern.
   8. Privacy and local-data protection (public repo; nothing private committed).
   9. Unverified live behavior and open tasks (PROJECT_INDEX.md "Open items").
   10. Checkpoint/transcript workflow working (Stop-hook archive present for recent sessions; `maple-checkpoint` ready).
6. **Coverage honesty**: state what was fully read, partially read, and not read. For a "full repository" request, continue the newest coverage ledger (`checkpoints/*coverage*.tsv`) from its first unread path instead of restarting; never claim complete recovery without the ledger proving it.
7. Output a short status table, then continue the user's task. Do not repeat completed research.

## Useful commands
```bash
git ls-remote origin refs/heads/main; sleep 1; git ls-remote origin refs/heads/main
git log --format='%ad %h %s' --date=short -20 origin/main
ls checkpoints | grep -E '^[0-9]{4}' | sort | tail -30
bash .claude/hooks/run_tests.sh            # executes every test suite runnable in the cloud
```
