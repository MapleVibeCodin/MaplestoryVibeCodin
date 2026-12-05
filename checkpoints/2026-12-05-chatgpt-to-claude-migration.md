# 2026-12-05 — ChatGPT → Claude migration: recovery, audit and system build

## User instruction (verbatim)
Complete my migration from ChatGPT to Claude using our existing GitHub repository as the permanent source of truth.

Perform all of the following in one comprehensive session:

1. Complete the established GitHub recovery protocol.
2. Read and inventory every project, dataset, checkpoint and conversation archive.
3. Identify incomplete research, outdated information and missing records.
4. Establish CLAUDE.md with permanent instructions compatible with our existing AGENTS.md.
5. Design reusable Claude Skills for each of our existing workflows.
6. Establish specialized agents where useful for research, coding, data analysis and verification.
7. Create a master project index.
8. Establish an automatic checkpoint and conversation archival workflow.
9. Identify all useful MCP connectors and integrations.
10. Design daily market data collection using our existing APIs and respecting their limits.
11. Establish a system for starting new conversations without losing continuity.
12. Test whether all workflows can be operated remotely from my iPhone.
13. Identify additional Claude capabilities that could improve our existing processes.
14. Verify the entire proposed system against the repository's existing instructions.

Recover everything before creating new systems. Do not unnecessarily duplicate existing work.

Preserve all historical records. Never expose credentials, delete archives or rewrite Git history.

Prepare changes on a separate branch and present a single consolidated pull request for my approval.

Minimize manual intervention. I want one integrated system rather than having to manage every individual component.

Complete as much as technically possible using your cloud environment. Clearly identify anything requiring additional permissions or my physical Windows computer.

## 1. Recovery protocol — what was actually done (Claude Code cloud session)
- Remote main verified twice: `6df82f598111599b0d8cb95e287fa0cc7cddcbdd` (git ls-remote ×2; working branch created at the same commit).
- Read in full: `checkpoints/2026-11-29-full-repository-resume.md`, `checkpoints/2026-12-01-v27-installed-launcher-new-chat-handoff.md`; read the AGENTS.md rules sections (supplied in full in session context), LATEST.md lines 500–578 plus all headings, NEXT_CHAT_HANDOFF.md last section plus all headings, MASTER-TRANSITION §1–2 and §5–7, market-data/README.md lines 1–80.
- Clone was shallow (50 commits); unshallowed to **1,099 commits on main** (2026-11-16 → 2026-12-05) and fetched **36 remote branches**; 30 branches hold commits not on main; 341 historical paths exist only in history.
- Inventory of all 785 tracked files by five parallel read-only subagents (checkpoints, market-data, cash-overlay-v1, Scanner Nov 20 + research + macros, level-50 + scrolling-ev). They read headings, opening/closing sections, all Dec 1–5 files in full and grepped every file for pending/next steps. **This is a structural and state inventory, not a line-by-line read of every file**; the line-by-line coverage ledger (`2026-12-01-fresh-full-recovery-a15c39e-coverage.tsv`) is not advanced by this work.
- A parallel Claude session (`claude/repository-recovery-suy093`, 2 commits) performed overlapping recovery at the same time; it was discovered by the new SessionStart check and **merged** into this branch so the user gets one PR. Its inventory TSVs, equipment research recovered from `checkpoint/*` branches, Dec farming register supplement, frozen forecasts, tools and Windows setup are kept; its CLAUDE.md was merged into this one; two compiled `.pyc` files it committed were untracked (build artifacts) and a root `.gitignore` added for build artifacts only.

## 2. Tests executed (Linux cloud, Python 3.13.18, Node 22; unittest loader)
- 39 suites / 289 tests. 37 suites pass. `Scanner Nov 20/test_entrance_marker.py`: needs tkinter (GUI) — environmental. `Scanner Nov 20/test_shop_inventory.py::test_sold_and_duplicate`: **genuine stale assertion** — expects `[(0,'SOLD'),(5,'SOLD')]`, runtime returns `[]` ("Multiple sold matches · no highlight") since v24.62.0 commit `32d6cce` (intentional duplicate suppression); the updater does not run this file, so it was unnoticed. Not changed here (scanner code/test change belongs in its own reviewed fix with a failure record).
- Process failure caught and corrected during this session: running test files directly (`python test_x.py`) silently executes zero tests where a file has no `unittest.main()`; an initial "pass" count was therefore wrong and was redone through `python -m unittest`. `.claude/hooks/run_tests.sh` now always uses the loader.
- Also executed: `market-data/models/2026-11-27-frozen-prospective-replay.cjs` on export 141325 (reproduces the archived 288-record holdout); `scrolling-ev/scrolling_ev_engine.js` loads; new hook tests (4) and summarizer test (1) pass.
- Not executed: any Windows PowerShell (no Windows here; an unvetted pip "powershell" package was refused by the session's safety layer and not used), live game, Brave extension.

## 3. Incomplete research, outdated information, missing records (audit)
Full lists with file references: `PROJECT_INDEX.md` → "Open items" and "Outdated / conflicting records". Highlights:
- `checkpoints/LATEST.md` has no entries after 2026-11-30 (Dec 1–5 exist only as dated files) — this checkpoint appends a pointer section.
- `cash-overlay-v1/NEXT_CHAT_HANDOFF.md` ends at v2.6; v2.7 lives only in the Dec 1 checkpoint. `HANDOFF_MANIFEST*.json` pin v1.5/v1.7. `README.md` omits v2.5 and v2.7.
- `Scanner Nov 20/READ_ME_FIRST.txt` says v24.63.4 / ext 24.56.0; source is v24.63.6 / 24.56.1; unmerged priority-research builds v24.63.7/.8 are not in AGENTS.md.
- HeneFM distinct-items/day quota recorded as 300 and as 1,000; Tania 100% coverage claim withdrawn; catalyst price 70k vs 96–115k; palette/NX rate superseded; `scrolling-ev/README.md` still calls Nov 25 current.
- Missing records: Python/Numba DP code behind Nov 25–27 scrolling results (results only); HeneFM history (needs approved key); original logistic weights/travel simulator for positioning; 11% vs 12% crit discrepancy; notification-capture and wallet-OCR root causes.
- Privacy flags for the user's decision (nothing deleted): DD373/Barotem files contain third-party IGNs and listing IDs; raw HeneFM exports contain seller names (previously authorized). No credentials in any file or in history.

## 4–14. System delivered (this PR)
`CLAUDE.md`; `PROJECT_INDEX.md`; `.claude/settings.json`, `.claude/hooks/{session_start.sh,guard_bash.py,archive_transcript.py,run_tests.sh,test_hooks.py}`; 13 skills in `.claude/skills/`; 5 agents in `.claude/agents/`; `docs/claude/{README,AUTOMATION,NEW_CONVERSATION,PROJECT_INSTRUCTIONS,IPHONE,CONNECTORS,CAPABILITIES}.md`; `market-data/daily/{README.md,Collect-DailyMarket.ps1,summarize_daily.py,test_summarize_daily.py,watchlist.example.json}`; this checkpoint; appended sections in `checkpoints/LATEST.md` and `AGENTS.md`; verbatim session transcript in `checkpoints/transcripts/claude/`.

## Needs the user (permissions / Windows PC)
1. Approve the pull request (hooks and skills take effect for sessions started from main afterwards).
2. Allow the 11 research hosts for cloud sessions (environment network setting) — Claude can propose the exact change for one-tap approval.
3. Optional connectors: Google Drive (private evidence library), Google Sheets.
4. HeneFM approved `hfm_app_` history key (apply at henefm.com/developers) — unblocks exact backtests.
5. Windows PC: run the daily collector install block once (after deciding it fits HeneFM terms); optionally `setup/WINDOWS_SETUP.ps1` + Remote Control; report which FM Rush priority-research builds are installed; v2.7 launcher validation.
6. Decide on the privacy flags above.

## Next action
After merge: start a new Claude Code session with the prompt in `docs/claude/NEW_CONVERSATION.md`; highest-priority open item is the NX crate gap fill (PROJECT_INDEX open item 2) unless the user chooses otherwise.
