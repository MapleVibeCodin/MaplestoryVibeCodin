# CLAUDE.md — MapleStory research repository (Claude operating layer)

This file is the compact, always-loaded rule layer for Claude (Claude Code on the web / iPhone / desktop and claude.ai Projects).
It does **not** replace [AGENTS.md](AGENTS.md); it summarizes AGENTS.md's permanent rules so they fit in every session's context, and points to the full records.
AGENTS.md (≈100 KB) and checkpoints/LATEST.md (≈117 KB) are deliberately **not** `@`-imported: read the parts you need with the `maple-resume` skill.

Precedence: (1) the user's current message → (2) permanent rules in AGENTS.md and dated checkpoints (newest wins) → (3) this file.
If this file and AGENTS.md ever disagree, AGENTS.md wins unless the user's current message says otherwise, and the conflict must be reported.

## Migration decision (2026-12-05)
The user is migrating from ChatGPT to Claude and asked for this. Historical "normal ChatGPT only" lines in AGENTS.md describe the old platform; the enduring intent is: **stay in the normal chat, execute rather than explain, and never suggest switching to Work or Codex.** Claude Code sessions (cloud, started from the iPhone app) are the normal working surface now.

## Start of every session (MapleStory work)
Run the `maple-resume` skill. Minimum: verify remote main SHA twice; read AGENTS.md (permanent rules sections), checkpoints/LATEST.md tail, [PROJECT_INDEX.md](PROJECT_INDEX.md), the newest dated checkpoints for the topic, and that project's own handoff; report the ten continuity checks; do not repeat completed research.
`checkpoints/LATEST.md` stopped receiving updates on 2026-11-30 — **always list `checkpoints/` by date for newer records**; PROJECT_INDEX.md is the current cross-project map.

## Permanent rules (from AGENTS.md / master recovery requirements — do not weaken)
1. **GitHub is the permanent source of truth.** Append-only: never delete, overwrite or rewrite historical files, branches or archives. Add dated supplements instead. No force-push, no history rewrite, no branch deletion.
2. **Separate branch + pull request** for changes (Claude branches `claude/*`). Never push to `main` directly unless the user explicitly asks.
3. **Verbatim archival.** Preserve accessible user-visible dialogue word for word (user + assistant, exact commands, corrections, results), chronologically, with explicit omissions/redactions. Summaries are an index, never a substitute. The Stop hook writes this automatically (see [docs/claude/AUTOMATION.md](docs/claude/AUTOMATION.md)); still state omissions.
4. **Read back** every write (exact remote content / blob) and re-verify main before claiming a checkpoint is saved.
5. **Never invent data.** Distinguish *observed, reconstructed, reported, estimated, assumed, missing*. Missing is unknown, never zero. No claim of completion without verification; distinguish executed tests from prior evidence and static review.
6. **Failure records.** Every resolved failure gets a dated record: observed symptom, demonstrated root cause, fix, regression fixture, test result. Consult existing records (e.g. `cash-overlay-v1/fixes/`, AGENTS.md scanner logs) before touching related code. Never claim a failure cannot recur.
7. **Privacy (public repository).** No credentials, API keys, private screenshots/recordings, account identifiers, emails or unrelated personal conversations. Keep raw private evidence local/private. Unrelated personal topics (travel, translation, general questions) are answered normally and are **not** archived here.
8. **Windows delivery.** When something must run on the user's HP Victus (Windows 11), give **one complete copy-paste PowerShell block** that works from any directory (absolute paths, staging, hash/syntax checks, no touching config/archives, stop only the identified process, verify relaunch). Pin exact commit SHAs. Say clearly when a task genuinely needs the Windows PC.
9. **Execute rather than explain.** Minimize questions; complete whole tasks; use cloud execution and skills automatically; **no subagents unless the user asks** (usage-efficiency rule below). Never promise background work that is not actually scheduled.
10. **Passive tools only.** Scanner/overlay work stays read-only and passive: no game memory reading, client modification or automated game input; the user keeps all clicks.

## Domain rules that recur in every analysis
- **Farming reports** lead with EXP/hr, wallet mesos/hr, wallet + known NPC loot/hr (matched windows, explicit denominators); potion costs excluded (track usage separately); spawn-starvation model required. → skill `farming-session-report`.
- **NX crates:** a crate/date is "complete" only with 100% verified pull-rate coverage priced; otherwise it is a labelled lower bound. → skill `nx-crate-ev`.
- **NX pricing:** HeneFM is primary. Acquisition priced at HeneFM trailing 24h average sold; representative price = mean(lowest ask, 24h avg sold, recent qty-weighted median) when all exist. Secondary sites (MetaCW, Cozy, mesos.watch, maplestory-classic.com, ClassicRank) are labelled cross-checks. NX↔meso via 5,000-NX Selective 5-slot coupon: NX-equivalent = P × 5000 / C. → skill `nx-item-report`.
- **HeneFM API terms:** personal key = on-demand price lookups only; no bulk archive, republication, polling for deal-finding, or bypassing limits. Limits: 30/min, 2,400/day, distinct items/day stated as 300 *and* 1,000 in different records — use the live `/me` value, default to 300. History needs an approved `hfm_app_` key (none held). Key lives DPAPI-encrypted on the Windows PC only. → skill `henefm-lookup`.
- **Scrolling/equipment:** self-scroll from clean bases, no citizenship-gated acquisition, no AP resets, catalyst odds convention 75/20/5, failed openers NPC-sold, report cost per stat. → skill `scroll-ev`.

## Where things are
- Cross-project map and open items: [PROJECT_INDEX.md](PROJECT_INDEX.md)
- Claude system (skills, agents, hooks, daily collection, iPhone, connectors): [docs/claude/](docs/claude/)
- Skills: `.claude/skills/*/SKILL.md` · Subagents: `.claude/agents/*.md` · Hooks: `.claude/settings.json`, `.claude/hooks/`

## Saving usage (merged from the parallel 2026-12-05 recovery session)
- Read only what a task needs: `git grep -n "<words>"`, then read the matching line ranges, not whole folders.
- Do not repeat the full structural recovery: inventories are in `checkpoints/2026-12-05-claude-cloud-recovery-inventory-main.tsv` (all main files) and `…-inventory-branches.tsv`; narrative in `checkpoints/2026-12-05-claude-cloud-master-recovery-6df82f5.md`; research recovered from `checkpoint/*` branches in `scrolling-ev/recovered-checkpoint-branches/`.
- Reusable scripts: `tools/crate_ev.py` (refuses a full EV unless coverage is 100%), `tools/grade_frozen_forecasts.py` (grades `nx-economics/frozen-forecasts/2026-12-05-black-friday-frozen-forecasts.json`; never edits it).
- Phone + cloud + Windows architecture and one-time PC setup (Claude Code Remote Control): `checkpoints/2026-12-05-claude-hybrid-architecture.md`, `setup/WINDOWS_SETUP.ps1`. PR checks: `.github/workflows/validate-additions.yml`.

## Tests runnable in the cloud
`bash .claude/hooks/run_tests.sh` runs every `test_*.py` through the unittest loader (installs numpy/opencv-headless/pillow if missing). Expect `test_entrance_marker.py` to need tkinter (GUI) and see PROJECT_INDEX.md for the known stale assertion in `Scanner Nov 20/test_shop_inventory.py`.

## Short rule summary (from main, 2026-12-05)
The full rules are in `AGENTS.md`; they still apply. To save usage, read only what the task needs:
- **Rules that never change:** append-only (never edit, rename or delete existing files; add new dated files); public repo, so no credentials, balances or private recordings; ordinary chat only; Windows steps as one copy-paste PowerShell block; farming results lead with EXP/hr, then wallet/hr, then wallet+known NPC/hr, with potion costs excluded.
- **Latest state:** the newest `checkpoints/2026-12-0*` files, then `checkpoints/2026-12-05-*`. `checkpoints/LATEST.md` stopped updating on Nov 30.
- **Architecture and setup:** `checkpoints/2026-12-05-claude-hybrid-architecture.md`.
- **Find a topic:** `git grep -n "<words>"`. Read only the matching line ranges, not whole folders.
- **Do not repeat the full recovery.** The inventory is in `checkpoints/2026-12-05-claude-cloud-recovery-inventory-main.tsv`.
- **Reusable scripts:**
  - `tools/crate_ev.py`: crate EV; refuses to report a full EV unless coverage is 100%.
  - `tools/grade_frozen_forecasts.py`: grades the frozen Black Friday lists.

## Usage efficiency (user instruction, 2026-12-05; $0 extra spending)
- Start from `checkpoints/2026-12-05-claude-cloud-recovery-inventory-main.tsv`; never repeat the full recovery or re-verify unchanged data.
- Find with `git grep -n`, then read only the matching line ranges.
- Compute with Python scripts instead of reasoning in chat; reuse `tools/`.
- No subagents unless the user asks. Keep replies short.
- Windows work runs on the user's laptop via Remote Control; the iPhone is the control interface.

## ChatGPT bridge
- At start, read `checkpoints/CLAUDE_LATEST.md` and any new files in `checkpoints/chatgpt-reports/` (the SessionStart hook prints both).
- After substantial work:
  1. copy the current `CLAUDE_LATEST.md` to `checkpoints/claude-reports/<date>-<HHMM>-CLAUDE_LATEST.md`;
  2. rewrite `CLAUDE_LATEST.md` briefly (the only file that may be rewritten: it is a rolling pointer, and step 1 archives every prior version);
  3. commit and push.
- No credentials or private personal information.
