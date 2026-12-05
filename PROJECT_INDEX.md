# Master project index — MapleStory research repository

Living cross-project map (allowed to be edited; history lives in git and the dated records it links).
Built 2026-12-05 during the ChatGPT → Claude migration from a full inventory of main `6df82f598111599b0d8cb95e287fa0cc7cddcbdd` (785 tracked files, 1,099 commits on main back to 2026-11-16, 36 remote branches).
Rules: [CLAUDE.md](CLAUDE.md) → [AGENTS.md](AGENTS.md). Resume: skill `maple-resume`. Save: skill `maple-checkpoint`.

> `checkpoints/LATEST.md` has no entries after 2026-11-30. Everything from Dec 1–5 is indexed here and in the dated files. Always list `checkpoints/` by date.

## Projects

| # | Project | Entry files (read first) | Latest record | Current state | Skill |
|---|---|---|---|---|---|
| 1 | **NX crate EV & pull rates** | `checkpoints/2026-12-05-strict-100-percent-crate-coverage-audit.md`, `…-november-crate-bundle-ev-backtest.md`, `…-crate-ev-daily-gap-recovery.md`, `…-nx-crate-ev-continuation.md`, `2026-12-02-nx-crate-release-catalog.csv` | 2026-12-05 | Complete (100% coverage): Teddy Nov 5–18, Black Friday Nov 29–Dec 2, Pink Angel Dec 2–4 (Dec 4 partial; ROI +13.5% / −5.2% / −11.9%). Incomplete: Grand Launch (7 items), Halloween (2), Black Friday Nov 25–28 (Frog rings), Tania (87–96%; earlier 100% claim withdrawn), Founder (residual only), Aurora (stamp-priced, excluded). | `nx-crate-ev` |
| 2 | **NX cosmetics, history, long-hold ranking, Cash Shop rotations** | `checkpoints/2026-12-03-MASTER-TRANSITION.md` §3–10, `…-nx-item-report-standard-and-research-index.md`, `…-permanent-nx-fundamental-analysis-policy.md`, `…-slime-stick-fundamental-analysis.md`, `2026-12-04-nx-patch-initialization-and-market-delta.md` | 2026-12-04 | All 50 Black Friday items reported; 14–30 day hold policy; Black Friday forecast graded Dec 13–15 vs Nov 29–Dec 1 (not yet gradable); Dec 9 patch logged; Dec 16 seasonal rotation unverified. | `nx-item-report` |
| 3 | **NX ↔ meso exchange (5-slot coupon)** | `checkpoints/2026-12-03-nx-coupon-normalized-aurora-history.md`, `…-nx-daily-coupon-normalized-series.csv`, `…-nx-stock-flow-consumption-palette-model.md` | 2026-12-05 | NX-equiv = P×5000/C. Coupon 145.7k (Dec 3), 158k (Dec 4); 31.24 mesos/NX (Dec 5). Palette 320–347.5k. | `nx-item-report` |
| 4 | **HeneFM API, pricing source, market research** | `market-data/README.md`, `checkpoints/2026-12-03-henefm-primary-pricing-source.md`, `…-henefm-chart-history-method.md`, `…-henefm-indexed-history-recovery-supplement.md`, `market-data/daily/README.md` | 2026-12-05 | Personal key works on Windows (DPAPI). Personal scope: /me, /market, /items/{id}/price. History blocked (needs approved `hfm_app_` key). Terms: no bulk storage/republication/deal-finding. Daily watchlist collector added (opt-in). | `henefm-lookup`, `daily-market-collection` |
| 5 | **HeneFM positioning / scanner-count research** | `market-data/2026-11-27-scanner-research-LATEST.md`, `…-prediction-upgrade-complete.md`, `…-frozen-prospective-protocol.md`, `…-dense-feed-new-chat-handoff.md`, `market-data/raw/2026-11-27/README.md` | 2026-11-27 | Decision: keep reactive switching; v2 models frozen; scanner count unidentified (≈7 worker-equivalents). Needs new prospective exports. Replay verified runnable in cloud 2026-12-05. | `hene-positioning-replay` |
| 6 | **FM Rush desktop scanner + browser extension** | `AGENTS.md` (dated FM Rush logs), `Scanner Nov 20/` source, `UPDATE_FM_RUSH.ps1`, `priority-research/2026-12-03-*` | 2026-12-03 | Source: desktop v24.63.6, extension v24.56.1. Unmerged opt-in builds: manual-selection, prehighlight, auto-shop v24.63.7, pointer-repair v24.63.8 (install status on PC unrecorded). Live Windows validation outstanding. | `scanner-release` |
| 7 | **Maple Research Scanner / Cash Overlay (EXP & meso scanner)** | `cash-overlay-v1/NEXT_CHAT_HANDOFF.md` (last section), `checkpoints/2026-12-01-v27-installed-launcher-new-chat-handoff.md`, `cash-overlay-v1/fixes/`, `RESEARCH_OBJECTIVES.md` | 2026-12-02 | Live v2.6 `f15375f…`; v2.7 additive launcher `8b3f9ef…` (core ZIP + JSON). Open: notification capture failure, wallet OCR failure, inventory fallback restricted to ETC tab, steps 1–5 of v2.7 architecture design-only. | `scanner-release`, `farming-session-report` |
| 8 | **Farming sessions & map benchmarks** | `cash-overlay-v1/research/personal-farming-session-register.tsv` (56 rows, Oct–Nov), Dec session notes in `cash-overlay-v1/research/2026-12-01-*`, `checkpoints/2026-12-01-spawn-starvation-required-farming-model.md` | 2026-12-02 | Best measured: Monkey Forest II 122,381 EXP/hr / 92,217 wallet/hr / 103,943 combined. Dec: Monkey Swamp II 115,651/29,659/49,857; Golem's Temple III 99,263/37,669/40,067; Perilous Descent II 93,162 EXP/hr. Dec sessions appended as `cash-overlay-v1/research/2026-12-05-personal-farming-session-register-supplement-01.tsv` (10 rows; read both TSVs). | `farming-session-report` |
| 9 | **Assassin leveling, quests, damage, Echopus** | `checkpoints/2026-12-01-*lucky-seven*`, `…-mcwo-*-cast-targets.md`, `2026-12-03-own-*`, `…-MASTER-TRANSITION-QUEST-PARTY-AND-NX.md`, Echopus files, `research/2026-11-28-*` | 2026-12-03 | Level 50 Assassin; next: Jane Alchemist + excavation shared quest, optional Ronnie; Echopus live test pending (Faded Canopy, Primeval II, Perilous I). Crit 11% vs 12% unresolved. | `assassin-training-and-quests` |
| 10 | **Equipment & scroll profitability (Steel Slains, claws, stars, catalysts)** | `level-50-equipment-upgrades/LATEST.md`, `README.md`, `scrolling-ev/README.md`, `RESEARCH_HANDOFF.md`, `CATALYST_RESEARCH.md`, Dec 1–3 files in `scrolling-ev/` | 2026-12-03 | Avarice 40-ATT series; Slain not craftable (WC cap 9), break-even clean P≈212k/326k/364k; catalyst now 96–115k (older 70k stale); arbitrage gates unmet; no alerts created. | `scroll-ev` |
| 11 | **Crafting** | `checkpoints/2026-12-01-crafting-latest-handoff.md`, `…-weaponcrafting-8-to-9-hoof-screws.md` | 2026-12-01 | Weaponcrafting 8→9 materials plan. | `scroll-ev` |
| 12 | **CozyFM / alerts** | `checkpoints/2026-12-02-2302-nx-cozyfm-master-handoff.md`, `level-50-equipment-upgrades/transcripts/2026-11-30-functional-alerts-exchange.md` | 2026-12-02 | 144 alert commands prepared, none installed; user wants genuinely new functions, not repeats. | — |
| 13 | **Account market research (DD373, 8591, Barotem)** | `checkpoints/2026-12-04-account-market-recovery-audit.md`, `…-barotem-live-inventory-correction.md`, `2026-12-04-dd373-*` | 2026-12-04 | Price samples and visible listings; all-market scan incomplete. ⚠ see Privacy below. | — |
| 14 | **G HUB macros & movement** | `macros/logitech-ghub/`, `research/2026-11-25-fm1-movement-handoff.md` | 2026-11-25 | Untested placeholder macro scripts; FM1 movement V5 untested. | `windows-powershell-delivery` |
| 15 | **Recognition/scanner source research** | `research/upstream-scanners/2026-11-26/`, `research/tracker-source-collection-2026-11-28/`, `cash-overlay-v1/SPATIAL_RESEARCH_SOURCE_CATALOG.md` | 2026-11-28 | Pinned third-party sources (MIT/Apache; GPL bundle noted). | — |
| 16 | **Recovery protocol & coverage ledgers** | `checkpoints/2026-12-05-claude-cloud-master-recovery-6df82f5.md`, `…-claude-cloud-recovery-inventory-main.tsv` / `-branches.tsv`, `checkpoints/2026-11-29-full-repository-resume.md`, `…-full-recovery-coverage-0e902e74.tsv`, `2026-12-01-fresh-full-recovery-a15c39e-coverage.tsv`, this index | 2026-12-05 | Line-by-line coverage ledger remains incomplete (last ledger: 660 paths, 25 fully read). This migration added a full **structural** inventory (all files, branches, history) — not a line-by-line read of every file. | `maple-resume` |
| 17 | **Claude tooling & architecture** | `CLAUDE.md`, `docs/claude/`, `.claude/`, `tools/`, `setup/WINDOWS_SETUP.ps1`, `checkpoints/2026-12-05-claude-hybrid-architecture.md`, `checkpoints/2026-12-05-software-status-and-windows-validation.md` | 2026-12-05 | Migration complete pending PR approval; see docs/claude/README.md. | `maple-resume` |
| — | Unrelated personal (kept separate) | `checkpoints/2026-12-03-surfshark-separate-chat-verbatim-and-nx-transition.md` | 2026-12-03 | Not a MapleStory project; future unrelated conversations are not archived here. | — |

## Open items (prioritized; update as they close)
1. ~~Append Dec farming sessions to the register~~ — done 2026-12-05 (supplement-01 TSV, parallel recovery session).
2. **NX crate gaps**: Grand Launch 7 items, Halloween 2, Black Friday Frog rings Nov 25–28, Orange Hooded Zip-Up Dec 1, Tania to 100%, Dec 5+ daily series; grade Black Friday forecast Dec 13–15 with `tools/grade_frozen_forecasts.py` against `nx-economics/frozen-forecasts/2026-12-05-black-friday-frozen-forecasts.json`.
3. **HeneFM history access**: request an approved `hfm_app_` history key (user action at henefm.com/developers) — unblocks exact backtests.
4. **Cash scanner**: install/validate v2.7 launcher; notification capture failure; wallet OCR failure; inventory fallback limited to ETC tab; species/map tables lack Golem/Monkey Swamp/Tunnel; `HANDOFF_MANIFEST*.json` stale.
5. **FM Rush**: record which priority-research builds are installed; live validation; FM8 calibration; native glyph engine; 116-image historical replay; fix stale `test_shop_inventory.py::test_sold_and_duplicate` (expects SOLD pair, runtime intentionally suppresses duplicates since v24.62.0 `32d6cce`) and add it to the updater's test list.
6. **Scrolling/equipment**: refresh catalyst price assumption (70k stale); read the 5m claw/boots/hat/glove research recovered from `checkpoint/*` branches in `scrolling-ev/recovered-checkpoint-branches/` (previously listed as not recovered) and reconcile with Dec records; commit the Python DP code that produced Nov 25–27 results (only results exist); resolve crit 11% vs 12%.
7. **HeneFM positioning**: needs new prospective exports to test frozen models.
8. **Quests/Echopus**: live 15+ min Echopus tests; friend's current level/stages.
9. **Line-by-line recovery ledger**: continue from the newest coverage TSV if the user requests exhaustive reading.
10. **ChatGPT bridge audit findings** (`checkpoints/chatgpt-reports/2026-12-05-bridge-initial-audit.md`, proposed, not implemented): harden `tools/crate_ev.py` input validation (explicit units, finite non-negative values, unique IDs, separate unpriced vs missing mass); `tools/grade_frozen_forecasts.py` must require the full expected universe before ranking; `setup/WINDOWS_SETUP.ps1` should check native exit codes, PATH refresh and the intended ref; the PR workflow warns but does not enforce append-only; farming supplement could gain the omitted recoverable fields via an additive correction supplement. Finding 5 (rolling-pointer exception, report cursor) is addressed in this PR's CLAUDE.md, `maple-checkpoint` and SessionStart hook. Two `tools/__pycache__/*.pyc` stay tracked (removal needs approval); `.gitignore` prevents new ones.

## Outdated / conflicting records (use the newer value)
| Topic | Older | Newer / authoritative |
|---|---|---|
| Cross-project pointer | `checkpoints/LATEST.md` (ends 2026-11-30) | this index + dated Dec files |
| Cash scanner handoff | `NEXT_CHAT_HANDOFF.md` (ends v2.6) | `checkpoints/2026-12-01-v27-installed-launcher-new-chat-handoff.md` |
| FM Rush version in docs | `READ_ME_FIRST.txt` v24.63.4/ext 24.56.0; LATEST.md v24.55.0 | source v24.63.6 / ext 24.56.1 |
| HeneFM distinct items/day | 300 (2026-11-25) | 1,000 (2026-12-03) — unverified which is current; collector caps at 50 |
| Catalyst price | 70k (Nov) | 96–115k (Dec 1–2) |
| Tania coverage | 100% Nov 29–30 (gap recovery) | withdrawn; 87–96% (strict audit) |
| Palette / NX rate | 220k, 1:20 (Nov 25) | 320–347.5k, 31.24 mesos/NX (Dec 3–5) |
| Pricing policy | representative mean for acquisitions | acquisitions at HeneFM 24h avg sold (Dec 3) |
| Market sources for scrolling | HeneFM only (RESEARCH_HANDOFF) | Dec 1–2 also Cozy/mesos.watch/maplestory-classic/MetaCW at user request — label as secondary |
| `scrolling-ev/README.md` checkpoint | 2026-11-25 "current" | Dec 1–3 files in `scrolling-ev/` |
| Market-data audit counts | 15 models/26 results | 32 models/73 results |

## Branches with work not on main (preserved; do not delete)
`performance-lab/step-2…11` (FM Rush perf lab; step-11 = latest, 50 ms target, Step 13 shadow benchmark handoff), `fm-sprint/hybrid` (282-test Windows historical regression), `fm-sprint/dual-engine`, `qa/beast-exact-full-regression-20261127` (190 pinned checks), `backup/beast-*` (4), `MetaScanner` (RuneScape colour-vision sources), `checkpoint/*` (9 equipment optimization snapshots, Nov 25–26), `release/v24.63.2-fixed-geometry`, `fm-rush-v24.54.1`, `fm-rush-clean`, `pre-optimized`, `improve-name-locator` (open PR #1), `claude/repository-recovery-suy093` (PR #2 merged 2026-12-05 as `6ac87a5`; one later commit not on main), `archive/historical-screenshots`.
341 historical paths (FM Rush v24.7 tree, Nov 14–17 screenshots/videos) were removed from main earlier but remain in git history.

## Privacy review flags (public repository — for the user's decision; nothing deleted)
- `checkpoints/2026-12-04-dd373-*` and `…-barotem-*` list third-party character names (IGNs) and listing IDs from real-money account marketplaces.
- `market-data/raw/2026-11-27/*` contain seller names (committed with the user's authorization).
- No credentials or API keys found in any file or in history (scanned 2026-12-05).
- Removing anything from a public repo does not remove it from history or forks; only the user can decide on that.

## Tests (cloud-executed 2026-12-05, Linux, Python 3.13, unittest loader)
39 suites / 289 tests: 37 suites pass; `test_entrance_marker.py` needs tkinter (GUI, environmental); `test_shop_inventory.py` 1 stale assertion (see open item 5). Run: `bash .claude/hooks/run_tests.sh`.

## Claude system
[docs/claude/README.md](docs/claude/README.md) — skills, agents, hooks, automatic archive, daily collection, new-conversation prompt, iPhone operation, connectors, capabilities, verification.
