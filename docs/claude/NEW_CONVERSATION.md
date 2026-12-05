# Starting a new conversation without losing continuity

## In Claude Code (recommended — iPhone app "Code" tab, claude.ai/code, or desktop)
1. Start a new session on repository **MapleVibeCodin/MaplestoryVibeCodin** (default branch `main`).
2. The SessionStart hook automatically verifies remote main twice and shows the newest checkpoints; `CLAUDE.md` loads the permanent rules.
3. Send one of these prompts:

**General resume**
```
Resume MapleStory. Run the maple-resume skill, report the ten continuity checks, then continue the highest-priority open item in PROJECT_INDEX.md unless I say otherwise.
```

**Topic resume** (replace the topic)
```
Resume MapleStory: <NX crate EV | farming session | FM Rush scanner | scrolling | quests | HeneFM positioning>. Run maple-resume for that project, recover prior results first, don't repeat completed research.
```

**Full exhaustive recovery** (long; continues the line-by-line ledger)
```
START GITHUB MEMORY — maximum recovery. Run maple-resume, then continue the newest coverage ledger from its first unread range. Report exactly what is read and unread.
```

**Before leaving a session**
```
Save checkpoint and give me the new-chat prompt.
```

## After a session's pull request is merged
New sessions start from `main`, so they see everything merged. Work from an unmerged session branch is visible to the next session only after merge — `maple-resume` also lists open `claude/*` branches (`git branch -r | grep claude/`) so unmerged work is never missed.

## In an ordinary claude.ai chat (no repository attached)
Create a claude.ai **Project** named "MapleStory" and paste [PROJECT_INSTRUCTIONS.md](PROJECT_INSTRUCTIONS.md) into its instructions. That chat cannot run git or hooks; use it for quick questions, and do repository work in Claude Code.
