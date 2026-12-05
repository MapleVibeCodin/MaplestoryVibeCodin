#!/usr/bin/env python3
"""Stop hook: automatic word-for-word archive of the user-visible Claude dialogue.

Implements the AGENTS.md mandatory archival rule for Claude sessions:
  - user messages and assistant text replies, verbatim, chronological, with timestamps;
  - explicit omissions header (tool calls/results, hidden reasoning, system/harness text, subagent internals);
  - secret/PII redaction (emails, HeneFM/GitHub/API keys, bearer tokens, Windows profile names);
  - turns whose user message starts with "private:" are excluded together with the reply;
  - append-only: if the new rendering no longer extends the existing file, a new -partN file is written;
  - commits only this file, and pushes only to a non-main branch (never main, never forced).

Environment toggles: MAPLE_ARCHIVE=0 disables; MAPLE_ARCHIVE_GIT=0 writes without committing; MAPLE_ARCHIVE_PUSH=0 commits without pushing.
The script never fails the session: all errors are swallowed (exit 0).
"""
import json
import os
import re
import subprocess
import sys
from datetime import datetime, timezone

OUT_DIR = os.path.join("checkpoints", "transcripts", "claude")

REDACTIONS = [
    (re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"), "[REDACTED-EMAIL]"),
    (re.compile(r"\bhfm_(?:app_)?[A-Za-z0-9_\-]{8,}"), "[REDACTED-HENEFM-KEY]"),
    (re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr|github_pat)_[A-Za-z0-9_]{16,}"), "[REDACTED-GITHUB-TOKEN]"),
    (re.compile(r"\bsk-[A-Za-z0-9_\-]{16,}"), "[REDACTED-API-KEY]"),
    (re.compile(r"\bAKIA[0-9A-Z]{16}\b"), "[REDACTED-AWS-KEY]"),
    (re.compile(r"(?i)(bearer\s+)[A-Za-z0-9._\-]{16,}"), r"\1[REDACTED-TOKEN]"),
    (re.compile(r"(?i)((?:api[_-]?key|token|password|secret)\s*[:=]\s*['\"]?)[^\s'\"]{8,}"), r"\1[REDACTED]"),
    (re.compile(r"(?i)([A-Z]:\\Users\\)[^\\\s\"']+"), r"\1[USER]"),
    (re.compile(r"(/Users/|/home/)(?!user/)[^/\s\"']+"), r"\1[USER]"),
]
STRIP_BLOCKS = re.compile(r"<(system-reminder|local-command-stdout|local-command-stderr|command-message|bash-stdout|bash-stderr)[^>]*>.*?</\1[^>]*>", re.S)
COMMAND_NAME = re.compile(r"<command-name>(.*?)</command-name>", re.S)
COMMAND_ARGS = re.compile(r"<command-args>(.*?)</command-args>", re.S)
NON_HUMAN_PREFIXES = ("<task-notification", "[SYSTEM NOTIFICATION", "<system-reminder", "Caveat:", "<local-command", "<bash-")


def redact(text: str) -> str:
    for pat, rep in REDACTIONS:
        text = pat.sub(rep, text)
    return text


def clean_user(text: str) -> str:
    name = COMMAND_NAME.search(text)
    if name:  # slash command: keep what the user typed, verbatim, as "/name args"
        args = COMMAND_ARGS.search(text)
        return ("/" + name.group(1).strip().lstrip("/") + (" " + args.group(1).strip() if args and args.group(1).strip() else "")).strip()
    return STRIP_BLOCKS.sub("", text).strip()


def message_text(content) -> str:
    if isinstance(content, str):
        return content
    if isinstance(content, list):
        parts = [b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text"]
        return "\n\n".join(p for p in parts if p)
    return ""


def load_turns(path: str):
    turns = []  # list of (role, timestamp, text)
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            try:
                d = json.loads(line)
            except ValueError:
                continue
            if d.get("isSidechain") or d.get("isMeta") or d.get("isCompactSummary") or d.get("type") not in ("user", "assistant"):
                continue
            msg = d.get("message") or {}
            content = msg.get("content")
            if d["type"] == "user":
                if isinstance(content, list) and any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content):
                    continue
                text = clean_user(message_text(content))
                if not text or text.startswith(NON_HUMAN_PREFIXES):
                    continue
                turns.append(("user", d.get("timestamp", ""), text))
            else:
                text = message_text(content).strip()
                if text:
                    turns.append(("assistant", d.get("timestamp", ""), text))
    return turns


def render(session_id: str, turns, first_ts: str) -> str:
    out = [
        "# Claude session transcript (automatic verbatim archive)",
        "",
        "- Session: `%s`" % session_id,
        "- Started (UTC): %s" % (first_ts or "unknown"),
        "- Generator: `.claude/hooks/archive_transcript.py` (Stop hook). Content grows append-only during the session.",
        "- Included verbatim: every user message and every assistant text reply, in order.",
        "- Omitted by design: tool calls and tool outputs, hidden reasoning, system/harness reminders and notifications, context-compaction summaries, `!` shell-mode commands and their output, subagent-internal transcripts, attachments/images (not available as text).",
        "- Redacted: emails, API keys/tokens, Windows/macOS profile names (marked `[REDACTED-*]` / `[USER]`). Turns starting with `private:` and their replies are excluded entirely.",
        "",
    ]
    skip_reply = False
    for role, ts, text in turns:
        if role == "user":
            skip_reply = text.lower().startswith("private:")
            if skip_reply:
                out += ["## User · %s" % ts, "", "[Private turn excluded by user request.]", ""]
                continue
            out += ["## User · %s" % ts, "", redact(text), ""]
        else:
            if skip_reply:
                continue
            out += ["## Assistant · %s" % ts, "", redact(text), ""]
    return "\n".join(out).rstrip() + "\n"


def git(*args, timeout=30):
    return subprocess.run(["git", *args], capture_output=True, text=True, timeout=timeout)


def commit_and_push(path: str, session_id: str) -> None:
    if os.environ.get("MAPLE_ARCHIVE_GIT", "1") == "0":
        return
    branch = git("rev-parse", "--abbrev-ref", "HEAD").stdout.strip()
    gitdir = git("rev-parse", "--git-dir").stdout.strip() or ".git"
    if branch in ("", "HEAD", "main", "master"):
        return  # never commit archives straight onto main or a detached HEAD
    if any(os.path.exists(os.path.join(gitdir, p)) for p in ("rebase-merge", "rebase-apply", "MERGE_HEAD", "CHERRY_PICK_HEAD")):
        return
    git("add", "--", path)
    if not git("diff", "--cached", "--quiet", "--", path).returncode:
        return  # nothing new
    res = git("commit", "-q", "--no-verify", "-m", "Archive Claude session transcript %s (automatic, verbatim)" % session_id[:8], "--", path)
    if res.returncode != 0 or os.environ.get("MAPLE_ARCHIVE_PUSH", "1") == "0":
        return
    for _ in range(2):
        try:
            if git("push", "-q", "-u", "origin", branch, timeout=40).returncode == 0:
                return
        except subprocess.TimeoutExpired:
            pass


def main() -> None:
    if os.environ.get("MAPLE_ARCHIVE", "1") == "0":
        return
    try:
        data = json.load(sys.stdin)
    except ValueError:
        data = {}
    tpath = data.get("transcript_path") or (sys.argv[1] if len(sys.argv) > 1 else "")
    session_id = data.get("session_id") or os.path.splitext(os.path.basename(tpath))[0]
    if not tpath or not os.path.exists(tpath):
        return
    root = os.environ.get("CLAUDE_PROJECT_DIR") or git("rev-parse", "--show-toplevel").stdout.strip()
    if root:
        os.chdir(root)
    turns = load_turns(tpath)
    if not any(r == "user" for r, _, _ in turns):
        return
    first_ts = turns[0][1]
    day = (first_ts[:10] if re.match(r"\d{4}-\d{2}-\d{2}", first_ts or "") else datetime.now(timezone.utc).strftime("%Y-%m-%d"))
    os.makedirs(OUT_DIR, exist_ok=True)
    text = render(session_id, turns, first_ts)
    base = os.path.join(OUT_DIR, "%s-%s" % (day, session_id[:8]))
    path, n = base + ".md", 1
    while os.path.exists(path):
        old = open(path, encoding="utf-8").read()
        if old == text:
            return
        if text.startswith(old.rstrip("\n")):
            break  # pure extension of our own earlier output: safe to grow
        n += 1  # existing content would change: never overwrite, start a new part
        path = "%s-part%d.md" % (base, n)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    commit_and_push(path, session_id)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
