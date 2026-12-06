---
name: recover-full
description: Full repository recovery. Use ONLY when the user explicitly asks for a full recovery; it is expensive.
---

1. Confirm the user asked for a full recovery, not a resume (`/recover`).
2. Reuse `checkpoints/2026-12-05-claude-cloud-recovery-inventory-main.tsv` as the baseline. Re-inventory only paths added or changed since main `6df82f5` (`git diff --name-status 6df82f5 origin/main`).
3. Write a new dated inventory supplement; never edit the old one.
4. Run `python tools/make_index.py` to refresh `checkpoints/INDEX.md`.
