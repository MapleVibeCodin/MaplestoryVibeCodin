#!/usr/bin/env bash
# Runs every tracked test_*.py through the unittest loader (direct `python test_x.py` silently runs
# nothing for files without unittest.main()). Prints one line per suite and a total. Linux/cloud safe.
# Usage: bash .claude/hooks/run_tests.sh [path-filter-regex]
set -u
root=$(git rev-parse --show-toplevel) || exit 1
cd "$root"
python3 -c 'import cv2, numpy, PIL' 2>/dev/null || python3 -m pip install -q opencv-python-headless numpy pillow >/dev/null 2>&1
logdir=$(mktemp -d)
filter=${1:-.}
total=0; ok=0; bad=0
while IFS= read -r -d '' f; do
  echo "$f" | grep -qE "$filter" || continue
  d=$(dirname "$f"); m=$(basename "$f" .py)
  extra=""; case "$d" in *priority-research*) extra="$root/Scanner Nov 20";; esac
  log="$logdir/$(echo "$f" | tr '/ ' '__').log"
  (cd "$d" && PYTHONPATH="$PWD${extra:+:$extra}" timeout 300 python3 -B -m unittest "$m" >"$log" 2>&1)
  rc=$?
  ran=$(grep -oE '^Ran [0-9]+' "$log" | awk '{print $2}'); ran=${ran:-0}
  total=$((total + ran))
  if [ $rc -eq 0 ]; then ok=$((ok + 1)); status=OK; else bad=$((bad + 1)); status=FAIL; fi
  printf '%-4s %4s tests  %s\n' "$status" "$ran" "$f"
  [ $rc -ne 0 ] && grep -E '^(FAIL|ERROR):|Error:' "$log" | head -3 | sed 's/^/        /'
done < <(git ls-files -z | grep -zE '(^|/)test_[^/]*\.py$')
echo "suites ok=$ok failed=$bad tests=$total (logs: $logdir)"
[ $bad -eq 0 ]
