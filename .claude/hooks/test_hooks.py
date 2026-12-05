"""Regression tests for the Claude hooks (guard + transcript archive). Run: python3 -m unittest test_hooks (from .claude/hooks)."""
import json
import os
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, HERE)
import archive_transcript as at  # noqa: E402


def guard(cmd):
    p = subprocess.run([sys.executable, os.path.join(HERE, "guard_bash.py")],
                       input=json.dumps({"tool_name": "Bash", "cwd": REPO, "tool_input": {"command": cmd}}),
                       capture_output=True, text=True)
    return p.returncode


class GuardTests(unittest.TestCase):
    def test_blocks_destructive(self):
        for cmd in ["git push --force origin claude/x", "git push -f", "git push origin +claude/x",
                    "git push origin main", "git push origin HEAD:main", "git push origin --delete old",
                    "git push origin :old", "git rebase -i HEAD~3", "git reset --hard origin/main",
                    "git commit --amend -m x", "git branch -D backup/foo", "git filter-branch --all",
                    "cd x && git rm checkpoints/LATEST.md", "rm -rf checkpoints", "rm checkpoints/a.md",
                    "git -C repo push --force-with-lease", "git tag -d v1", "git clean -fdx",
                    "echo ok; git push --force origin x", "mv market-data/raw/a.txt /tmp/",
                    # bypasses found by the 2026-12-05 independent verifier
                    'bash -c "git push --force origin x"', "env git push -f", "command git push --force",
                    "git update-ref -d refs/heads/main", "git push origin HEAD:refs/heads/main",
                    "git push --force-with-lease=main", "git checkout -- checkpoints/LATEST.md",
                    "git restore AGENTS.md", "echo x > checkpoints/LATEST.md", "cp /dev/null AGENTS.md",
                    "timeout 30 git push -f origin x", "sudo rm -rf research"]:
            self.assertEqual(guard(cmd), 2, cmd)

    def test_allows_normal(self):
        for cmd in ["git push -u origin claude/chatgpt-to-claude-migration-wf1b8f", "git status",
                    "git log --oneline -5", "git commit -m 'Append checkpoint'", "git add checkpoints/new.md",
                    "rm -f /tmp/claude-0/s/x/scratch.txt", "git fetch origin main", "ls checkpoints",
                    "git reset --soft HEAD", "git branch -a", "python3 -m unittest test_hooks",
                    # false positives found by the 2026-12-05 independent verifier
                    'git commit -m "fix; rm checkpoints/x"', "git commit -F - <<'EOF'\ngit push origin main\nrm -rf checkpoints\nEOF",
                    "rm research_notes.txt", "mv fixes.txt fixes2.txt", "rm -rf /tmp/claude-0/s/x/scratchpad/checkpoints",
                    "git branch -m old new", "echo note >> checkpoints/LATEST.md", "grep -n 'a|b' AGENTS.md | head",
                    "python3 x.py 2>/dev/null > /tmp/out.txt", "git push origin claude/x 2>&1 | tail -2"]:
            self.assertEqual(guard(cmd), 0, cmd)


def write_jsonl(path, rows):
    with open(path, "w", encoding="utf-8") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")


def u(text, ts="2026-12-05T01:00:00Z", **kw):
    return dict(type="user", timestamp=ts, message={"role": "user", "content": text}, **kw)


def a(text, ts="2026-12-05T01:00:01Z"):
    return dict(type="assistant", timestamp=ts, message={"role": "assistant", "content": [
        {"type": "thinking", "thinking": "HIDDENTHOUGHT"}, {"type": "text", "text": text},
        {"type": "tool_use", "name": "Bash", "input": {"command": "secret-cmd"}}]})


class ArchiveTests(unittest.TestCase):
    def run_archive(self, rows, repo):
        t = os.path.join(repo, "t.jsonl")
        write_jsonl(t, rows)
        env = dict(os.environ, CLAUDE_PROJECT_DIR=repo, MAPLE_ARCHIVE_GIT="0")
        subprocess.run([sys.executable, os.path.join(HERE, "archive_transcript.py")],
                       input=json.dumps({"transcript_path": t, "session_id": "abcdef1234"}), env=env, text=True)
        d = os.path.join(repo, at.OUT_DIR)
        return {f: open(os.path.join(d, f)).read() for f in sorted(os.listdir(d))} if os.path.isdir(d) else {}

    def test_verbatim_redaction_and_exclusions(self):
        with tempfile.TemporaryDirectory() as repo:
            rows = [u("Hello <system-reminder>INJECTED</system-reminder>my mail is a.b@example.com key hfm_ABCDEFGH12345678"),
                    a("Reply with C:\\Users\\Alice\\Desktop path"),
                    dict(type="user", timestamp="x", message={"content": [{"type": "tool_result", "content": "TOOLOUT"}]}),
                    u("<task-notification>agent done</task-notification>"),
                    u("private: my passport number"), a("private reply"),
                    u("sidechain", isSidechain=True), u("COMPACTSUMMARY of files", isCompactSummary=True),
                    u("<bash-input>ls</bash-input><bash-stdout>SHELLOUT</bash-stdout>"),
                    u("<command-message>x</command-message><command-name>/maple-resume</command-name><command-args>NX crates please</command-args>"),
                    u("Back to Maple"), a("Final answer")]
            files = self.run_archive(rows, repo)
            self.assertEqual(list(files), ["2026-12-05-abcdef12.md"])
            text = files["2026-12-05-abcdef12.md"]
            for bad in ("INJECTED", "a.b@example.com", "hfm_ABCDEFGH", "Alice", "TOOLOUT", "agent done",
                        "passport", "private reply", "sidechain", "HIDDENTHOUGHT", "secret-cmd", "COMPACTSUMMARY", "SHELLOUT", "<command"):
                self.assertNotIn(bad, text)
            for good in ("Hello", "[REDACTED-EMAIL]", "[REDACTED-HENEFM-KEY]", "C:\\Users\\[USER]\\Desktop",
                         "Back to Maple", "Final answer", "Private turn excluded", "/maple-resume NX crates please"):
                self.assertIn(good, text)

    def test_append_only_growth_and_new_part(self):
        with tempfile.TemporaryDirectory() as repo:
            rows = [u("one"), a("two")]
            first = self.run_archive(rows, repo)["2026-12-05-abcdef12.md"]
            grown = self.run_archive(rows + [u("three")], repo)
            self.assertTrue(grown["2026-12-05-abcdef12.md"].startswith(first.rstrip("\n")))
            changed = self.run_archive([u("one"), a("DIFFERENT")], repo)  # history would change
            self.assertEqual(sorted(changed), ["2026-12-05-abcdef12-part2.md", "2026-12-05-abcdef12.md"])
            self.assertIn("three", changed["2026-12-05-abcdef12.md"])  # original preserved


if __name__ == "__main__":
    unittest.main()
