#!/usr/bin/env python3
"""PreToolUse guard for Bash: enforces the repository's append-only, no-history-rewrite rules.

Blocks (exit code 2, reason on stderr, shown to Claude):
  - any force push (--force, -f, --force-with-lease, +refspec)
  - pushing to main/master, or deleting remote branches/tags
  - history rewriting: rebase, reset --hard, filter-branch, filter-repo, commit --amend
  - deleting branches or tags locally
  - git rm / rm / mv of tracked files under archive folders (checkpoints, transcripts, raw data, fixes)
The user can still run any of these themselves; this only stops Claude from doing it silently.
"""
import json
import re
import shlex
import sys

ARCHIVE_DIRS = ("checkpoints", "transcripts", "market-data/raw", "fixes", "research",
                "market-data/results", "AGENTS.md", "LATEST.md")


def block(reason: str) -> None:
    sys.stderr.write("Blocked by repository guard (.claude/hooks/guard_bash.py): " + reason +
                     " Repository rules: append-only history, no force-push, no deletions, PRs instead of pushing to main."
                     " If the user explicitly asked for this, tell them to run it themselves.\n")
    sys.exit(2)


def check_segment(seg: str) -> None:
    s = seg.strip()
    try:
        tok = shlex.split(s)
    except ValueError:
        tok = s.split()
    if not tok:
        return
    # strip leading env assignments / timeout wrappers
    while tok and (re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", tok[0]) or tok[0] in ("timeout", "nohup", "sudo")):
        tok = tok[1:]
        if tok and re.match(r"^\d+[smh]?$", tok[0]):
            tok = tok[1:]
    if not tok:
        return
    cmd = tok[0].rsplit("/", 1)[-1]
    args = tok[1:]
    if cmd == "git":
        # skip global options like -C dir, -c k=v
        i = 0
        while i < len(args) and args[i].startswith("-"):
            i += 2 if args[i] in ("-C", "-c") else 1
        if i >= len(args):
            return
        sub, rest = args[i], args[i + 1:]
        if sub == "push":
            if any(a in ("-f", "--force", "--force-with-lease", "--force-if-includes", "--mirror", "--delete", "-d", "--prune")
                   or a.startswith("--force") for a in rest):
                block("force/delete/mirror push.")
            refs = [a for a in rest if not a.startswith("-")]
            for r in refs[1:]:
                if r.startswith("+") or r.startswith(":"):
                    block("forced or deleting refspec '%s'." % r)
                dst = r.split(":")[-1]
                if dst in ("main", "master", "refs/heads/main", "refs/heads/master"):
                    block("direct push to main.")
        elif sub in ("rebase", "filter-branch", "filter-repo", "replace"):
            block("history rewrite (git %s)." % sub)
        elif sub == "reset" and "--hard" in rest:
            block("git reset --hard can discard work.")
        elif sub == "commit" and "--amend" in rest:
            block("commit --amend rewrites history.")
        elif sub == "branch" and any(a in ("-D", "-d", "--delete", "-M", "-m") for a in rest):
            block("branch deletion/rename.")
        elif sub == "tag" and any(a in ("-d", "--delete", "-f") for a in rest):
            block("tag deletion/overwrite.")
        elif sub in ("rm", "mv") and any(a.startswith(ARCHIVE_DIRS) or "/transcripts/" in a or "/fixes/" in a for a in rest):
            block("removing/moving archived records.")
        elif sub == "clean" and any(a.startswith("-") and "f" in a for a in rest):
            block("git clean -f deletes untracked files.")
    elif cmd in ("rm", "mv", "shred", "truncate"):
        if any(a.startswith(ARCHIVE_DIRS) or "/checkpoints/" in a or "/transcripts/" in a or "/fixes/" in a
               or a.rstrip("/").endswith(("checkpoints", "transcripts")) for a in args):
            block("deleting/moving archived records.")


def main() -> None:
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    command = (data.get("tool_input") or {}).get("command") or ""
    for seg in re.split(r"&&|\|\||;|\||\n|\$\(|`", command):
        check_segment(seg)


if __name__ == "__main__":
    main()
