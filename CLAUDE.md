# Claude entry point (compact)

The full rules are in `AGENTS.md`; they still apply. To save usage, read only what the task needs:
- **Rules that never change:** append-only (never edit, rename or delete existing files; add new dated files); public repo, so no credentials, balances or private recordings; ordinary chat only; Windows steps as one copy-paste PowerShell block; farming results lead with EXP/hr, then wallet/hr, then wallet+known NPC/hr, with potion costs excluded.
- **Latest state:** the newest `checkpoints/2026-12-0*` files, then `checkpoints/2026-12-05-*`. `checkpoints/LATEST.md` stopped updating on Nov 30.
- **Architecture and setup:** `checkpoints/2026-12-05-claude-hybrid-architecture.md`.
- **Find a topic:** `git grep -n "<words>"`. Read only the matching line ranges, not whole folders.
- **Do not repeat the full recovery.** The inventory is in `checkpoints/2026-12-05-claude-cloud-recovery-inventory-main.tsv`.
- **Reusable scripts:**
  - `tools/crate_ev.py`: crate EV; refuses to report a full EV unless coverage is 100%.
  - `tools/grade_frozen_forecasts.py`: grades the frozen Black Friday lists.

## Usage efficiency (user instruction, 2026-12-05; $0 extra spending)
- Start from `checkpoints/2026-12-05-claude-cloud-recovery-inventory-main.tsv`; never repeat the full recovery or re-verify unchanged data.
- Find with `git grep -n`, then read only the matching line ranges.
- Compute with Python scripts instead of reasoning in chat; reuse `tools/`.
- No subagents unless the user asks. Keep replies short.
- Windows work runs on the user's laptop via Remote Control; the iPhone is the control interface.

## ChatGPT bridge
- At start, read `checkpoints/CLAUDE_LATEST.md` and any new files in `checkpoints/chatgpt-reports/`.
- After substantial work:
  1. copy the current `CLAUDE_LATEST.md` to `checkpoints/claude-reports/<date>-<HHMM>-CLAUDE_LATEST.md`;
  2. rewrite `CLAUDE_LATEST.md` briefly;
  3. commit and push.
- No credentials or private personal information.

## Bridge clarifications (2026-12-05, from ChatGPT audit)
- **Exception to append-only:** only `checkpoints/CLAUDE_LATEST.md` may be rewritten. Before each rewrite, its current text is copied to `checkpoints/claude-reports/` and the copy is read back. Every other existing file stays append-only.
- `checkpoints/LATEST.md` remains the historical index and is not edited. `CLAUDE_LATEST.md` is the current Claude status.
- Processed ChatGPT reports are listed in `CLAUDE_LATEST.md` under "Processed ChatGPT reports". Read only reports not yet listed.
- **Public repo:** the missing-file manifest is not permission to publish. Import only reviewed, sanitized files; never credentials, personal details, private recordings or restricted market data.

## Skills and routing (2026-12-05)
- **Skills in `.claude/skills/`:** `/recover` (cheap resume, default), `/recover-full` (only on explicit request), `/nx`, `/market`, `/ev`, `/training`, `/research`, `/verify`, `/archive`, `/optimize`.
- **Agent:** `lookup` uses a cheaper model for broad read-only searches. No other subagents unless the user asks.
- **Compact index:** `checkpoints/INDEX.md`, regenerated with `python tools/make_index.py`.
- **Edits to code and tools** go through PR review. Historical archives, transcripts and frozen forecasts are never edited.
