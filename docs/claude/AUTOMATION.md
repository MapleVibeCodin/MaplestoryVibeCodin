# Automatic checkpoint and conversation archival

What runs automatically (configured in `.claude/settings.json`, committed with the repository, so every Claude Code session on this repo — cloud, iPhone, desktop — gets it):

| When | Hook | What it does |
|---|---|---|
| Session start | `.claude/hooks/session_start.sh` | Reads remote main SHA twice and prints it; branch and how far behind main; last LATEST.md section; 8 newest dated checkpoints; reminder to run `maple-resume`. Cloud only, in the background: unshallows the clone and installs test deps (numpy, opencv-headless, pillow). |
| Before every shell command | `.claude/hooks/guard_bash.py` | Blocks force-push, push to main, remote branch/tag deletion, rebase, reset --hard, commit --amend, filter-branch, branch/tag deletion, `git clean -f`, and rm/mv/git rm of archive folders. Enforces the append-only, no-history-rewrite rules. |
| After every Claude reply | `.claude/hooks/archive_transcript.py` | Writes the **verbatim** user + assistant dialogue to `checkpoints/transcripts/claude/<date>-<session8>.md`, commits only that file and pushes it to the current `claude/*` branch (never main, never forced). |

## Transcript archive details
- Included verbatim: every user message and assistant text reply, chronologically, with UTC timestamps.
- Omitted by design (and stated in each file's header): tool calls/outputs, hidden reasoning, system/harness reminders, subagent internals, images/attachments.
- Redacted automatically: emails, HeneFM/GitHub/API keys, bearer tokens, password/secret assignments, Windows/macOS profile names.
- **Private turns**: start a message with `private:` — that message and Claude's reply are replaced by a one-line placeholder. Use this for anything personal or unrelated to MapleStory (the repository is public).
- Append-only: the file only grows; if earlier content would ever change, a new `-partN` file is written instead of overwriting.
- Toggles (environment variables): `MAPLE_ARCHIVE=0` off, `MAPLE_ARCHIVE_GIT=0` write without committing, `MAPLE_ARCHIVE_PUSH=0` commit without pushing.
- Tested: `.claude/hooks/test_hooks.py` (redaction, exclusions, append-only growth, guard allow/deny lists) and a dry run on the migration session's real transcript (2026-12-05).

## What is still a deliberate, explicit step
- **Checkpoint supplements** (`maple-checkpoint` skill): a dated summary with labelled results, failures, next action and readback. The archive is the raw record; the checkpoint is the index. Say "save checkpoint" or Claude runs it after substantive results (CLAUDE.md rule).
- **Merging to main**: archives and checkpoints accumulate on the session's `claude/*` branch and reach main through a pull request you approve. Nothing is pushed to main automatically.
- The cloud container is deleted after inactivity: the Stop hook pushes after each reply precisely so nothing is lost.

## Limits (honest)
- Hooks run only in Claude Code sessions opened on this repository. Ordinary claude.ai chats (no repository) are not archived automatically — paste their text into a Claude Code session and ask to archive it as a user-supplied transcript, or use claude.ai's export.
- Hook configuration is loaded at session start; a session that started before these files existed (like the migration session itself) does not run them.
- Conversations from ChatGPT are not reachable from Claude; only what is already in GitHub (or pasted/uploaded) is recoverable.
