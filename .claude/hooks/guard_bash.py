#!/usr/bin/env python3
"""PreToolUse guard for Bash: enforces the repository's append-only, no-history-rewrite rules.

Blocks (exit code 2, reason on stderr, shown to Claude):
  - force pushes (--force*, -f, --mirror, +refspec), pushes to main/master (explicit, or a bare push while on main),
    remote branch/tag deletion, git update-ref -d
  - history rewriting: rebase, reset --hard, filter-branch/filter-repo, commit --amend, replace
  - local branch deletion / forced rename, tag deletion/overwrite, git clean -f
  - rm/mv/shred/truncate/git rm/git mv, checkout/restore, cp/tee/install and '>' overwrites of
    archived records inside the repository (checkpoints/, research/, market-data/raw|results, */transcripts/, */fixes/, AGENTS.md)
Commands are tokenized with shell quoting rules and heredoc bodies are ignored, so text inside quoted
strings (e.g. commit messages) is not mistaken for commands. `bash -c`/`sh -c` strings are checked recursively.
Not covered: deletions performed from inside interpreters (python -c, node -e); reviewers still check the PR diff.
"""
import json
import os
import re
import shlex
import subprocess
import sys

SEPARATORS = {"&&", "||", ";", "|", "&", "(", ")", ";;", "|&", "\n"}
PREFIXES = {"sudo", "nohup", "env", "command", "exec", "time", "nice", "xargs"}
SHELLS = {"bash", "sh", "zsh", "dash"}
FORCE_FLAGS = ("-f", "--force", "--mirror", "--delete", "-d", "--prune")

ROOT = ""
CWD = ""


def block(reason):
    sys.stderr.write("Blocked by repository guard (.claude/hooks/guard_bash.py): " + reason +
                     " Repository rules: append-only history, no force-push, no deletions, PRs instead of pushing to main."
                     " If the user explicitly asked for this, tell them to run it themselves.\n")
    sys.exit(2)


def protected(path):
    if not path or path.startswith("-") or not ROOT:
        return False
    full = os.path.normpath(os.path.join(CWD or ROOT, os.path.expanduser(path)))
    rel = os.path.relpath(full, ROOT)
    if rel.startswith(".."):
        return False  # outside the repository (e.g. scratch folders)
    comps = rel.replace("\\", "/").split("/")
    return (rel == "AGENTS.md" or comps[0] in ("checkpoints", "research")
            or rel.startswith("market-data/raw") or rel.startswith("market-data/results")
            or "transcripts" in comps or "fixes" in comps)


def strip_heredocs(cmd):
    out, lines, i = [], cmd.split("\n"), 0
    while i < len(lines):
        line = lines[i]
        out.append(line)
        m = re.search(r"<<-?\s*(['\"]?)([A-Za-z_][A-Za-z0-9_]*)\1", line)
        i += 1
        if m:
            tag = m.group(2)
            while i < len(lines) and lines[i].strip() != tag:
                i += 1
            i += 1  # skip terminator
    return "\n".join(out)


def tokenize(cmd):
    lex = shlex.shlex(strip_heredocs(cmd).replace("\n", " ; "), posix=True, punctuation_chars=";&|()<>")
    lex.whitespace_split = True
    lex.commenters = ""
    try:
        return list(lex)
    except ValueError:
        return cmd.split()


def current_branch():
    try:
        return subprocess.run(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=CWD or None,
                              capture_output=True, text=True, timeout=5).stdout.strip()
    except Exception:
        return ""


def check_git(args):
    i = 0
    while i < len(args) and args[i].startswith("-"):
        i += 2 if args[i] in ("-C", "-c") else 1
    if i >= len(args):
        return
    sub, rest = args[i], args[i + 1:]
    opts = [a for a in rest if a.startswith("-")]
    pos = [a for a in rest if not a.startswith("-")]
    if sub == "push":
        if any(a in FORCE_FLAGS or a.startswith("--force") for a in opts):
            block("force/delete/mirror push.")
        for r in pos[1:]:
            if r.startswith(("+", ":")):
                block("forced or deleting refspec '%s'." % r)
            if r.split(":")[-1] in ("main", "master", "refs/heads/main", "refs/heads/master"):
                block("direct push to main.")
        if len(pos) <= 1 and current_branch() in ("main", "master"):
            block("bare push while on main.")
    elif sub in ("rebase", "filter-branch", "filter-repo", "replace"):
        block("history rewrite (git %s)." % sub)
    elif sub == "update-ref" and "-d" in opts:
        block("ref deletion.")
    elif sub == "reset" and "--hard" in opts:
        block("git reset --hard can discard work.")
    elif sub == "commit" and "--amend" in opts:
        block("commit --amend rewrites history.")
    elif sub == "branch" and any(a in ("-D", "-d", "--delete", "-M") for a in opts):
        block("branch deletion/forced rename.")
    elif sub == "tag" and any(a in ("-d", "--delete", "-f", "--force") for a in opts):
        block("tag deletion/overwrite.")
    elif sub in ("rm", "mv", "checkout", "restore") and any(protected(a) for a in pos):
        block("removing/moving/reverting archived records.")
    elif sub == "clean" and any(a.startswith("-") and not a.startswith("--") and "f" in a or a == "--force" for a in opts):
        block("git clean -f deletes untracked files.")


def check_command(tok):
    while tok and (tok[0] in PREFIXES or re.match(r"^[A-Za-z_][A-Za-z0-9_]*=", tok[0])):
        tok = tok[1:]
    if tok and tok[0] == "timeout":
        tok = tok[1:]
        while tok and (tok[0].startswith("-") or re.match(r"^\d+(\.\d+)?[smhd]?$", tok[0])):
            tok = tok[1:]
    if not tok:
        return
    cmd, args = tok[0].rsplit("/", 1)[-1], tok[1:]
    if cmd in SHELLS and "-c" in args and args.index("-c") + 1 < len(args):
        check_all(args[args.index("-c") + 1])
    elif cmd == "git":
        check_git(args)
    elif cmd in ("rm", "mv", "shred", "truncate", "unlink"):
        if any(protected(a) for a in args):
            block("deleting/moving archived records.")
    elif cmd in ("cp", "install", "tee", "dd"):
        targets = args[-1:] if cmd in ("cp", "install") else [a for a in args if not a.startswith("-") and "=" not in a] + \
            [a.split("=", 1)[1] for a in args if a.startswith("of=")]
        if cmd == "tee" and ("-a" in args or "--append" in args):
            targets = []
        if any(protected(t) and os.path.isfile(os.path.join(CWD or ROOT, t)) for t in targets):
            block("overwriting an existing archived record.")


def check_all(command):
    tokens = tokenize(command)
    seg = []
    for idx, t in enumerate(tokens + [";"]):
        if t in SEPARATORS or t in ("<", "<<"):
            if seg:
                check_command(seg)
            seg = []
        elif t == ">" or t == ">|":
            nxt = tokens[idx + 1] if idx + 1 < len(tokens) else ""
            if protected(nxt) and os.path.isfile(os.path.join(CWD or ROOT, nxt)):
                block("'>' would overwrite an existing archived record (use '>>' to append).")
            if seg:
                check_command(seg)
            seg = []
        else:
            seg.append(t)


def main():
    global ROOT, CWD
    try:
        data = json.load(sys.stdin)
    except Exception:
        return
    CWD = data.get("cwd") or os.getcwd()
    ROOT = os.environ.get("CLAUDE_PROJECT_DIR") or ""
    if not ROOT:
        try:
            ROOT = subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=CWD, capture_output=True,
                                  text=True, timeout=5).stdout.strip()
        except Exception:
            ROOT = ""
    check_all((data.get("tool_input") or {}).get("command") or "")


if __name__ == "__main__":
    main()
