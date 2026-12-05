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
