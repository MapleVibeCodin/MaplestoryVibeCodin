---
name: recover
description: Resume work cheaply: read the current Claude status and only what changed since. Use at the start of a session or when asked to resume or recover.
---

1. Read `checkpoints/CLAUDE_LATEST.md`.
2. List new ChatGPT reports: files in `checkpoints/chatgpt-reports/` not under "Processed ChatGPT reports" in CLAUDE_LATEST. Read only those.
3. Show what changed since the last recorded commit: `git fetch -q origin && git log --oneline <last-sha>..origin/main` and `git diff --stat <last-sha> origin/main`.
4. Read only changed files relevant to the user's request.
Do not run a full recovery. Report in at most 10 lines.
