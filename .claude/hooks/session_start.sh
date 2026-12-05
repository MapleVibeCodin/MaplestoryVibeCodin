#!/usr/bin/env bash
# SessionStart hook: injects a short, verified continuity header into every Claude session.
# Output on stdout becomes session context. Keep it short; never print secrets.
set -u
cd "${CLAUDE_PROJECT_DIR:-$(git rev-parse --show-toplevel 2>/dev/null || pwd)}" || exit 0

sha1=$(timeout 20 git ls-remote origin refs/heads/main 2>/dev/null | cut -f1)
sleep 1
sha2=$(timeout 20 git ls-remote origin refs/heads/main 2>/dev/null | cut -f1)
branch=$(git rev-parse --abbrev-ref HEAD 2>/dev/null)
head=$(git rev-parse --short HEAD 2>/dev/null)

echo "## MapleStory repo continuity header (automatic SessionStart hook)"
if [ -n "$sha1" ] && [ "$sha1" = "$sha2" ]; then
  echo "- Remote main verified twice: $sha1"
else
  echo "- WARNING: remote main not verified (read1='${sha1:-none}', read2='${sha2:-none}'). Re-verify before relying on it."
fi
echo "- Working branch: $branch @ $head"
if [ -n "$sha1" ]; then
  timeout 30 git fetch -q origin main 2>/dev/null
  behind=$(git rev-list --count HEAD..origin/main 2>/dev/null || echo "?")
  echo "- Commits on main not in this branch: $behind"
fi
if [ -n "$sha1" ]; then
  timeout 30 git fetch -q origin '+refs/heads/claude/*:refs/remotes/origin/claude/*' 2>/dev/null
  unmerged=$(for b in $(git for-each-ref --format='%(refname:short)' refs/remotes/origin/claude/ 2>/dev/null); do
    n=$(git rev-list --count origin/main..$b 2>/dev/null || echo 0); [ "$n" != 0 ] && echo "${b#origin/}($n)"; done | tr '\n' ' ')
  echo "- Unmerged Claude branches (commits not on main): ${unmerged:-none}"
fi
echo "- checkpoints/LATEST.md last section: $(grep '^## ' checkpoints/LATEST.md 2>/dev/null | tail -1 | cut -c4-90)"
if [ -f checkpoints/CLAUDE_LATEST.md ]; then echo "- ChatGPT bridge: checkpoints/CLAUDE_LATEST.md -> $(grep -m1 -v '^\s*$' checkpoints/CLAUDE_LATEST.md | cut -c1-90)"; fi
last_snap=$(ls checkpoints/claude-reports 2>/dev/null | sort | tail -1 | cut -c1-10)
newrep=$(ls checkpoints/chatgpt-reports 2>/dev/null | sort | awk -v s="$last_snap" '$0>=s' | tr '\n' ' ')
[ -n "$newrep" ] && echo "- ChatGPT reports to read (on/after last Claude snapshot): $newrep"
echo "- Newest dated checkpoints (LATEST.md may lag; these are newer records):"
ls -1 checkpoints 2>/dev/null | grep -E '^[0-9]{4}-[0-9]{2}-[0-9]{2}' | sort | tail -8 | sed 's/^/    /'
echo "- Start MapleStory work with the maple-resume skill; cross-project map: PROJECT_INDEX.md; rules: CLAUDE.md -> AGENTS.md."
echo "- Messages starting with 'private:' are excluded from the automatic transcript archive."

# Cloud-only background setup: full history (recovery needs it) and test deps. Never blocks the session.
if [ "${CLAUDE_CODE_REMOTE:-}" = "true" ]; then
  (
    [ "$(git rev-parse --is-shallow-repository 2>/dev/null)" = "true" ] && timeout 300 git fetch -q --unshallow origin main
    python3 -c 'import cv2, numpy, PIL' 2>/dev/null || timeout 300 python3 -m pip install -q opencv-python-headless numpy pillow
  ) >/dev/null 2>&1 &
fi
exit 0
