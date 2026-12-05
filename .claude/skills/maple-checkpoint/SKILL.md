---
name: maple-checkpoint
description: Save a durable MapleStory checkpoint to GitHub (dated append-only supplement, index updates, verbatim transcript, commit, push, readback). Use when the user says "save checkpoint", "save to github", "record verbatim", "move to new chat", after any substantive research/code result, and before ending a long session.
---

# Save checkpoint (append-only, verified)

Defines the "Save checkpoint" phrase from AGENTS.md and requirement 13/19 of the master recovery protocol.

## Steps
1. **Pre-write check**: `git fetch origin main`; record remote main SHA (verify twice). If main moved, merge it into the working branch (`git merge --no-edit origin/main`) — never rebase or force.
2. **Write a dated supplement** (never edit old ones): `checkpoints/YYYY-MM-DD-<topic>.md` (date in Taipei time, matching existing files) or inside the project folder that owns the topic. Contents:
   - user's exact instruction(s) for this work, verbatim;
   - what was done, results with labels: observed / reconstructed / reported / estimated / assumed / missing;
   - executed tests vs static review vs prior evidence;
   - exact commit SHAs, file paths, pinned runtime refs;
   - failures: symptom, demonstrated root cause, fix, regression fixture, test result (or "cause unverified");
   - next action and anything that needs the Windows PC.
3. **Indexes (append, don't rewrite)**: append a dated section to `checkpoints/LATEST.md`; update the project's row and "Open items" in `PROJECT_INDEX.md` (a living index — edits there are allowed; historical files are not); append to the project's own handoff if it has one (`cash-overlay-v1/NEXT_CHAT_HANDOFF.md`, `market-data/2026-11-27-scanner-research-LATEST.md`, `level-50-equipment-upgrades/LATEST.md`, …). Data rows go to the registers as new rows (e.g. `cash-overlay-v1/research/personal-farming-session-register.tsv`).
3b. **ChatGPT bridge** (CLAUDE.md): after substantial work, copy `checkpoints/CLAUDE_LATEST.md` to `checkpoints/claude-reports/<YYYY-MM-DD>-<HHMM>-CLAUDE_LATEST.md` first, then rewrite `CLAUDE_LATEST.md` briefly (branch/PR, what changed, verified vs unverified, open items, what ChatGPT should review). This rolling pointer is the only file that may be rewritten, and only after the snapshot.
4. **Transcript**: the Stop hook already writes `checkpoints/transcripts/claude/<date>-<session>.md` verbatim. If the user pasted dialogue from elsewhere, save it separately as a labelled user-supplied transcript. State omissions (tool output, images, private turns).
5. **Privacy pass**: `git diff --cached | grep -nEi 'hfm_|bearer|@[a-z0-9-]+\.[a-z]{2,}|C:\\Users\\[^\\[]'` must be empty; no raw recordings/screenshots/account identifiers.
6. **Commit and push** to the current `claude/*` branch: `git add <files> && git commit -m "Append <topic> checkpoint" && git push -u origin <branch>` (retry with backoff on network errors). Never push to main; changes reach main through the PR the user approves.
7. **Readback**: `git fetch origin <branch> && git diff --quiet HEAD origin/<branch> && git show origin/<branch>:<path> | diff - <path>`; report the commit SHA, file paths and the new-chat prompt from `docs/claude/NEW_CONVERSATION.md`.
