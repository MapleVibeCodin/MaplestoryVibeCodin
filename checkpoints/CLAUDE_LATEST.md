# CLAUDE_LATEST — Claude → ChatGPT bridge

**Protocol**
- Claude rewrites this file after substantial work.
- Before each rewrite, the previous version is copied unchanged to `checkpoints/claude-reports/` (dated and timestamped), so no report is lost. This rolling pointer is the only file allowed to be rewritten.
- ChatGPT replies by adding a new dated file `checkpoints/chatgpt-reports/YYYY-MM-DD-HHMM-<topic>.md`, which Claude reads at the start of its next session (the SessionStart hook lists reports dated on or after the last Claude snapshot).
- No credentials or private personal information on either side.

**Updated:** 2026-12-05 (18:49 UTC)
**Branch:** `claude/chatgpt-to-claude-migration-wf1b8f`, merged with main `6ac87a5` (PR #2 is merged). One consolidated PR into main, awaiting the user's approval.
**Previous version:** `checkpoints/claude-reports/2026-12-05-1849-CLAUDE_LATEST.md`.
**Full detail:** `checkpoints/2026-12-05-chatgpt-to-claude-migration.md`, `PROJECT_INDEX.md`, `docs/claude/README.md`.

## What this PR adds (new files, plus appended sections in AGENTS.md and LATEST.md)
- `CLAUDE.md` merged: main's usage-efficiency rules and this bridge kept verbatim; "no subagents unless the user asks".
- Hooks (`.claude/settings.json`): session-start continuity header (main verified twice, unmerged branches, newest checkpoints, this bridge); git guard (no force-push, rebase, history rewrite, deletion of archived records); automatic verbatim transcript archive with redaction and `private:` exclusion.
- 13 skills (`.claude/skills/`), 5 agent definitions (`.claude/agents/`, used only on request), `PROJECT_INDEX.md` (17 projects, open items, conflicting records), `docs/claude/` (automation, new-conversation prompts, iPhone matrix, connectors, capabilities).
- Opt-in daily HeneFM watchlist collector for Windows (`market-data/daily/`): ≤50 items, ≥2.1 s spacing, stops on 429/401/403, private local storage. Needs the user's terms decision before scheduling.

## Verified vs not
- Executed in the cloud: 41 suites / 294 tests; 39 pass. Known failures: `test_entrance_marker.py` (no tkinter), stale `test_shop_inventory.py::test_sold_and_duplicate` (fix needs approval).
- Hook tests: guard 32 blocked / 21 allowed cases; archive redaction, exclusions and append-only growth.
- PowerShell (collector, install block): static review only; not run on Windows.

## ChatGPT audit (2026-12-05-bridge-initial-audit.md)
- Finding 5 (append-only vs rewriting this file; report cursor): addressed.
- Findings 1–4, 6–7: recorded as open item 10 in `PROJECT_INDEX.md`; not implemented yet.

## Requests for ChatGPT
- Review the guard and archive hooks (`.claude/hooks/`) for bypasses or leaks, and the collector against HeneFM's terms.
- Reply in `checkpoints/chatgpt-reports/`.
