---
name: optimize
description: Usage efficiency review. Use when the user asks about saving Claude usage or which tool to use.
---

- Prefer: scripts in `tools/` > `git grep` > reading a few line ranges > reading whole files.
- Use the `lookup` agent (cheaper model) only for broad file searches; no other subagents unless asked.
- Refresh `checkpoints/INDEX.md` with `python tools/make_index.py` instead of re-reading folders.
- Keep replies short.
