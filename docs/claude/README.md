# Claude system for the MapleStory repository

One integrated system: rules load automatically, hooks verify and archive automatically, skills hold each workflow, subagents are available for big jobs only when the user asks (usage-efficiency rule), and every change arrives as one pull request.

| Component | Path | Purpose |
|---|---|---|
| Rule layer | `CLAUDE.md` | Compact always-loaded rules; points to AGENTS.md (authoritative) |
| Master index | `PROJECT_INDEX.md` | All 17 projects, entry files, latest state, open items, conflicts, branches, privacy flags |
| Hooks | `.claude/settings.json`, `.claude/hooks/` | Session-start continuity header; git guard; verbatim transcript archive; test runner |
| Skills (13) | `.claude/skills/` | maple-resume, maple-checkpoint, farming-session-report, nx-crate-ev, nx-item-report, henefm-lookup, daily-market-collection, scroll-ev, scanner-release, windows-powershell-delivery, hene-positioning-replay, assassin-training-and-quests (+ the tools from the parallel session in `tools/`) |
| Subagents (5) | `.claude/agents/` | maple-researcher, maple-data-analyst, maple-verifier, maple-scanner-engineer, maple-archivist |
| Daily collection | `market-data/daily/` | Opt-in Windows watchlist collector + cloud summarizer |
| Automation details | [AUTOMATION.md](AUTOMATION.md) | What runs automatically, what is still explicit |
| New conversations | [NEW_CONVERSATION.md](NEW_CONVERSATION.md), [PROJECT_INSTRUCTIONS.md](PROJECT_INSTRUCTIONS.md) | Prompts and claude.ai Project text |
| iPhone | [IPHONE.md](IPHONE.md) | Tested matrix: cloud vs Windows |
| Connectors | [CONNECTORS.md](CONNECTORS.md) | What to connect and permissions needed |
| Capabilities | [CAPABILITIES.md](CAPABILITIES.md) | Claude features mapped to existing processes |
| PC setup / architecture | `setup/WINDOWS_SETUP.ps1`, `checkpoints/2026-12-05-claude-hybrid-architecture.md` | From the parallel recovery session |

## Workflow → skill map (existing workflows recovered from the repository)
| Existing workflow (defining record) | Skill |
|---|---|
| START GITHUB MEMORY / resume + ten continuity checks (`checkpoints/2026-11-29-full-repository-resume.md`, `2026-12-03-MASTER-TRANSITION.md`) | `maple-resume` |
| Save checkpoint, verbatim archive, readback (AGENTS.md, `2026-11-29-continuous-chat-commands.md`) | `maple-checkpoint` + Stop hook |
| Session analysis EXP/hr → wallet/hr → wallet+NPC/hr (`cash-overlay-v1/RESEARCH_OBJECTIVES.md`) | `farming-session-report` |
| Crate EV with 100% coverage (`2026-12-05-*crate*`) | `nx-crate-ev` |
| NX fundamental report (Slime Stick standard) | `nx-item-report` |
| HeneFM clipboard lookup (`market-data/README.md`) | `henefm-lookup` |
| Daily collection (new) | `daily-market-collection` |
| Scroll/catalyst EV, arbitrage gates (`scrolling-ev/`, `level-50-equipment-upgrades/`) | `scroll-ev` |
| Scanner change + updater (AGENTS.md delivery workflow, `fixes/`) | `scanner-release` |
| One-block PowerShell (AGENTS.md) | `windows-powershell-delivery` |
| Frozen prospective replay (`market-data/`) | `hene-positioning-replay` |
| Map/quest/damage planning (Dec 1–3 checkpoints) | `assassin-training-and-quests` |

## Verification against the repository's existing instructions (item 14)
| Instruction (source) | How the system complies | Evidence |
|---|---|---|
| Verify remote main twice; read AGENTS.md, LATEST.md, full-repository-resume, NEXT_CHAT_HANDOFF, v27 handoff (user prefs 1–6) | SessionStart hook reads main twice; `maple-resume` reads the five files in order | Hook output tested 2026-12-05 |
| Recover every newer checkpoint (prefs 7) | Hook lists newest dated checkpoints and unmerged `claude/*` branches; LATEST.md staleness documented | Hook found the parallel session's unmerged branch, which was then merged |
| Append-only; never delete/overwrite history; no force-push (AGENTS.md retention policy) | Git guard hook + deny rules; transcript archive never overwrites; only new files added in this PR, plus untracking two compiled caches from the unmerged parallel branch | `test_hooks.py` 32 blocked / 21 allowed cases (incl. verifier-found bypasses and false positives); PR diff shows no modified historical records except appended sections |
| Reviewed commits and PRs (prefs) | All work on `claude/*` branch → one PR; no pushes to main | This PR |
| Verbatim archival with explicit omissions (AGENTS.md 2026-11-27) | Stop hook archive with omission header; `maple-checkpoint` for user-supplied transcripts | Tests + dry run on this session |
| Readback of every write (AGENTS.md) | `maple-checkpoint` step 7; `maple-verifier` | Readback performed for this PR's push |
| Failure records before code changes (AGENTS.md 2026-11-27) | `scanner-release` + `maple-scanner-engineer` require reading `fixes/` first | Stale test found and recorded rather than silently "fixed" |
| No credentials/private data in public repo | Redaction in archive, `private:` exclusion, verifier grep, DPAPI key never leaves PC | History-wide secret scan clean 2026-12-05 |
| Never invent data; label facts/estimates; 100% pull-rate rule | CLAUDE.md rule 5, `nx-crate-ev` gate + `tools/crate_ev.py`, analyst/verifier agents | — |
| Farming metrics order, potion costs excluded | CLAUDE.md, `farming-session-report` | — |
| One complete copy-paste PowerShell block; say when Windows is needed | `windows-powershell-delivery`, CLAUDE.md rule 8 | Daily collector install block |
| Respect API quotas and terms | `henefm-lookup`, `daily-market-collection` (≤50 items, 2.1 s, stop on limit) | Quota conflict 300/1,000 documented |
| Distinguish executed tests from static review | run_tests.sh uses unittest loader; docs label PowerShell as static-only | 289 tests executed; PS1 not executed |
| Keep unrelated personal conversations separate | `private:` prefix; PROJECT_INSTRUCTIONS; CLAUDE.md rule 7 | — |
| "Normal ChatGPT only; never suggest Work or Codex" | Reinterpreted for the migration the user requested: stay in normal Claude chat/Code sessions; still never suggest Work or Codex | AGENTS.md appended section |
| Full line-by-line repository reading (2026-11-29 protocol) | **Not claimed.** Structural inventory of every file/branch/commit done; line-by-line ledger continues via `maple-resume` | PROJECT_INDEX.md #16 |
