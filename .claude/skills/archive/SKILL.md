---
name: archive
description: Archive the conversation and update the ChatGPT bridge. Use after substantial work or when asked to save or checkpoint.
---

1. Copy `checkpoints/CLAUDE_LATEST.md` to `checkpoints/claude-reports/<YYYY-MM-DD>-<HHMM>-CLAUDE_LATEST.md` and confirm with `cmp`.
2. Rewrite CLAUDE_LATEST briefly: progress, tests actually run, blockers, next steps, processed ChatGPT reports.
3. For word-for-word archives, add a new dated transcript supplement; label omissions.
4. Commit and push to the session branch. No credentials or private data.
