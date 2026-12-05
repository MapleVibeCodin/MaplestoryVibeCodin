# Master recovery and project inventory — 2026-12-05 (Claude Code cloud session)

Append-only record. No existing file was modified. Written on branch `claude/repository-recovery-suy093`; not merged to main.

## 1. Verified baseline
- Remote main `6df82f598111599b0d8cb95e287fa0cc7cddcbdd`. It was confirmed through three independent endpoints: git protocol `ls-remote refs/heads/main`, REST `branches/main`, and REST `git/ref/heads/main`. It was rechecked repeatedly during the session and stayed unchanged.
- The full history was fetched because the clone was shallow:
  - 1,099 commits on main (2026-11-16 → 2026-12-04 UTC); 1,446 across all refs.
  - 35 branches; 0 tags.
  - `git fsck` clean.
- Main tree: 785 files, 23.4 MB, 429,113 lines. All are UTF-8 text; no binaries and no LFS.
- 341 paths existed historically and were deleted from main:
  - the FM_Rush_v24_7 package;
  - early scanner modules;
  - about 110 Nov 14–17 screenshots;
  - 4 MP4s;
  - pycache.
- Machine inventories (complete enumeration; not line-by-line reading):
  - `checkpoints/2026-12-05-claude-cloud-recovery-inventory-main.tsv` (every main file with project, kind, bytes, lines, date added, last commit);
  - `checkpoints/2026-12-05-claude-cloud-recovery-inventory-branches.tsv` (every branch with unique paths and commits not in main).

## 2. Reading coverage (honest)
- **Read in full:**
  - AGENTS.md;
  - checkpoints/LATEST.md (all 579 lines);
  - 2026-11-29-full-repository-resume;
  - 2026-11-30-START-GITHUB-MEMORY-APPEND-ONLY-v2;
  - all Dec 1–5 masters and handoffs: MASTER-TRANSITION lines 1–60 and 54–552, NX-50-LONG-HOLD lines 1–45, REUSE-FIRST, QUEST-PARTY, the CozyFM master, the v27 launcher, the crafting handoff;
  - every Dec 4–5 checkpoint;
  - the Dec 4 verbatim continuation;
  - the frozen BF forecast sections;
  - the 1.5M portfolio;
  - the fm-sprint/hybrid NEXT-CHAT (240 lines; headings plus last 15 checkpoints in full);
  - the Beast fix registry index;
  - the performance-lab NEXT-CHAT head;
  - the v27 README;
  - the Dec 3 prehighlight VERIFICATION.
- **Not read line by line:** the remaining roughly 700 files. They were enumerated, hashed, syntax-checked and indexed.
  - Complete line-by-line review of 429k lines is not claimed.
  - The prior ledger `2026-12-02-2309-recovery-966b56c-coverage.tsv` remains the range ledger of record.
- **Not accessible from this environment:**
  - ChatGPT conversation history;
  - the ChatGPT file Library;
  - private local recordings and ZIPs;
  - the user's Windows install.
- Library artifacts referenced but absent from GitHub:
  - maplestory_classic_quest_ev_levels_1_to_36.xlsx;
  - Maple_Classic_Level36_Top5_EV_2026-11-15.xlsx;
  - maplestory_classic_quest_ev_levels_36_to_46_mcwo.xlsx;
  - NX_30_day_with_crate_dates.xlsx;
  - MapleStory_Classic_New_Items_Nov_2026_Price_Audit.xlsx;
  - NX_FULL_MARKET_REFRESH_126_2026-11-19_1014_Taipei.xlsx;
  - Maple_Classic_Nov6_Premium_Crate_EV_Updated.xlsx;
  - Maple_Classic_Level_By_Level_1_to_60_DD373.xlsx;
  - MAPLESTORY_PROJECT_MEMORY.md;
  - DD373_EN_Setup.html.

## 3. Tests actually executed (Linux cloud, scratch copy of pinned sources; not Windows, not live game)
- **Syntax:** 96/96 Python files compile; 42/42 JS/CJS pass `node --check`.
- **Maple Research Scanner (cash overlay) v2.6:** all 17 suites pass, 97 tests (OpenCV installed in a scratch venv). This equals the 97 Windows passes claimed for the v2.6 release.
- **v2.7 replay preview:** 11 tests OK, 1 skipped (needs the private fixture). The SHA256 of all three files matches the installer pins.
- **FM Rush main (v24.63.6):** 17 suites OK. `test_shop_inventory.test_sold_and_duplicate` FAILS: it expects `[(0,'SOLD'),(5,'SOLD')]` and gets `[]`.
  - The suite is not in the UPDATE_FM_RUSH.ps1 gate.
  - Cause unverified; probably an outdated expectation after the Nov 26 seller-free/exact-price changes.
- **FM Rush v24.63.8 candidate:**
  - Composed exactly from INSTALL_POINTER_REPAIR.ps1; all 7 git blobs match the pins.
  - Gate suites: auto_lock 6, auto_shop 4, inventory_hover 48, pointer_latency 13, plus performance_recorder, prior_shop_placements, shop_screenshot, vision_geometry and vision_guard, all OK.
- **Beast (fm-sprint/hybrid):** the tests need the Windows QA harness (`BEAST_PINNED_SCANNER`, pinned checkout). On Linux they fail at import, so I did not rerun them.
  - Prior GitHub Actions Windows run 45969348478 independently confirmed via API: conclusion success (282/282 per the record).
  - Runs 45968901695/45968879831 failed, consistent with the record.
- **Runtime pins:** the cash runtime v2.6 `f15375f` and FM Rush v24.63.6 `0e64389` have zero modified or deleted runtime files on main.

## 4. Project inventory — status matrix
Status legend:
- COMPLETE = finished and recorded;
- INCOMPLETE = work in progress with a documented next step;
- MISSING = referenced but absent from GitHub;
- OUTDATED = superseded or stale index;
- AWAITING VERIFICATION = needs live, Windows or fresh data.

### A. NX economics / Cash Shop rotations (primary)
- COMPLETE:
  - 376-reward crate catalog (8 crates);
  - all-50 Black Friday fundamentals (8×1%, 6×1.5%, 21×2%, 8×2.5%, 7×3%);
  - rarity-adjusted demand for 48/50 items;
  - coupon-normalized historical returns for Founder, Grand Launch, Halloween, Teddy and Tania;
  - 7,141-row secondary daily sales extract and 6,348 normalized daily records;
  - predictor searches and held-crate validation;
  - Slime Stick approved report format;
  - long-hold policy v3 (14–30 day);
  - 1.5M hypothetical portfolio;
  - Nov crate bundle EV backtest;
  - CozyFM syntax and 144 commands.
- Three frozen BF forecast lists, the volume-baseline challenger and divergence picks: **AWAITING VERIFICATION.**
  - Grade on the Dec 13–15 median vs the Nov 29–Dec 1 entry, coupon-normalized, after the 3% fee.
  - Pink Angel needs a prospective freeze before its Dec 16 retirement.
- Strict 100%-coverage crate EV: INCOMPLETE.
  - The Tania Nov 29–30 claim has been withdrawn.
  - Grand Launch Nov 1–4: 7 names missing. Halloween: 2 missing. Frog rings: Nov 25–28 missing.
  - Pink Angel Dec 2–4 uses MetaCW medians, not HeneFM.
  - Exact HeneFM backtest blocked (needs a history-scope app key).
- BF post-discontinuation monitoring (residual openings through about Dec 9; supply, 24h sold, equips): INCOMPLETE; needs fresh data.
- Retail GMS release-history prediction: INCOMPLETE. Retail correlations are weak (n=12); collector sales and dated wear are MISSING.
- All-50 single long-hold ranking (the "next substantive task" of NX-50-LONG-HOLD): INCOMPLETE.
- Library NX workbooks: MISSING from GitHub.

### B. Upcoming patch (Dec 9 Hearth and Hollow)
- Recorded Dec 4 from secondary sources and the press release:
  - guilds (level 25; 500k requirement);
  - King Clang;
  - Road Home PQ (3+ members, level 41+);
  - Happyville Dec 9–Jan 5;
  - New Year Dec 31–Jan 1;
  - Winter Boxes Jan 6–19;
  - Manhole Cover, Iron Truncheon and Spiked Mace;
  - New Year shop items.
- Dec 5 web search: the date comes from the Fest roadmap and the preview; downtime, start time and official patch notes not found. AWAITING VERIFICATION (official notice).
- Prices and tradeability of event items, the PQ reward table and the boss drop table: MISSING.

### C. HeneFM research
- COMPLETE:
  - pricing policy: representative = mean(lowest ask, 24h avg sold, recent qty-weighted median); acquisition = trailing 24h sold;
  - API scope audit: personal key = /me, /market, /items/{id}/price; history and bulk need an approved app;
  - indexed-table retrieval method (Slime Stick, 16 intervals).
- market-data FM deal-prediction study (Nov 27):
  - COMPLETE for that dataset (12–14 originals, frozen models, the seven-scanner role reconstruction);
  - no deployable edge;
  - closed unless new data arrives.
- Historical history-scope key: MISSING (the permission was never granted).

### D. Scanner development
1. **FM Rush (main), desktop v24.63.6 / extension 24.56.1:**
   - v24.63.7 (auto shop placement) and v24.63.8 (shop hotkey repair) staged in `Scanner Nov 20/priority-research/2026-12-03-*` with pinned installers. Linux gate tests pass.
   - Windows install and live behavior AWAITING VERIFICATION.
   - Not documented in any handoff before this record (OUTDATED index).
   - Three new browser scripts (priority observer; 20k/20%/<4h fast-flip highlight; 15k/10% filter): AWAITING VERIFICATION.
   - FM8 calibration, cave alignment and native glyph engine: INCOMPLETE.
2. **The ultimate beast** (branch fm-sprint/hybrid, runtime 4c938a5 "Smooth Shortcuts Exact"):
   - 282/282 Windows offline regression COMPLETE.
   - Fix registry FIX-001–011: FIX-005 Missing-Highlight open, FIX-004 macro timing open, FIX-010 gate/live open; the others are "live pending".
   - Exact-item + exact-price hard rule.
   - Never merged or summarized on main: OUTDATED index.
3. **Performance lab** (branches step-2 … step-11, Step 13 shadow benchmark): research COMPLETE offline; the Windows 50 ms target AWAITING VERIFICATION; unmerged.
4. **MetaScanner v24.66.2, fm-sprint/dual-engine, improve-name-locator, fm-rush-clean:** historical, unmerged. Preserve them.
5. **Maple Research Scanner (cash overlay):** live v2.6 `f15375f`; v2.7 additive launcher `8b3f9ef`.
   - Install confirmation and a fresh v2.7 core export: AWAITING VERIFICATION.
   - Open failures: notification capture misses, wallet OCR failure (Lorang and Clang), exact kill attribution, native inventory OCR.
   - Spatial-combat step designs 1–5: design only (INCOMPLETE).

### E. Farming / Level-50 Assassin
- Personal farming register: 56 rows, ending Nov 30. OUTDATED: at least 10 later session records are not in the register:
  - Line 2 Wraith 212610;
  - Tomb I 231529;
  - Perilous Descent II 023325;
  - Monkey Swamp II 042646;
  - Golem's Temple I aeb1c0a8;
  - Golem's Temple III 053506;
  - Tunnel of Lost Light I 063142 and 064636;
  - Another Path 070559 and 071847.
- Map, spawn, drop and Lucky Seven threshold studies (Nov 30–Dec 2): COMPLETE as research.
- Gear crit 11% vs 12% discrepancy: AWAITING VERIFICATION.

### F. Scrolling / crafting / equipment
- Earring, overall, cape and glove DP research: COMPLETE (scrolling-ev).
- **Claw, boots, hat, claw-catalyst and shared 5m range research:** COMPLETE on the `checkpoint/*` branches (CLAW_RESEARCH, CLAW_CATALYST_RESEARCH, BOOTS_RESEARCH, HAT_RESEARCH, GLOVE_5M_COMPARISON, SHARED_5M_RANGE).
  - level-50-equipment-upgrades wrongly states "not recovered": OUTDATED.
  - Example: joint 5m, clean 32 Slain at 600k → +14 WATK, +16.71 effective stat, +137.7 max range, 4.955m expected spend.
- Dec 1 crafting handoff and Dec 3 Slain profitability: INCOMPLETE. Needs 33 ATT sale evidence and actual 12-craft sales.
- Non-scroll arbitrage (24 qualifying listings/day gate): INCOMPLETE; no candidate has passed.

### G. Other
- Quests: Cold Spring → A Patient Hunger next. Library workbooks MISSING.
- Account market (DD373/8591/Barotem): INCOMPLETE (full scan blocked).
- Level 1–36 training: only referenced; MISSING from GitHub; deprioritized by the user.
- MaplePE packet research, G HUB macros, movement V5 macro: historical; untested locally.

## 5. Established workflows (recovered)
- Append-only rule 23 (never edit existing files, including LATEST.md); verify remote main twice; ten continuity checks; path/blob/range ledger; verbatim dialogue archive with labeled omissions.
- Farming reports lead with EXP/hr, wallet/hr and wallet+known NPC/hr; potions excluded.
- HeneFM pricing policy and the API terms limits.
- Fixed catalyst convention 75/20/5.
- Earring constraints (Pansy 30k, mandatory NPC of failed openers, no Lesser).
- No citizenship.
- Single-paste PowerShell for Windows delivery; pinned-blob staged installers with rollback.
- Beast per-message checkpoint and fix-registry rule.

## 6. Cloud / iPhone continuation capability (tested)
- **Works from this cloud session:**
  - full git history and all branches;
  - GitHub REST API read, including Actions runs;
  - git push permission to the designated `claude/*` branch (dry run OK);
  - Python 3.13 and Node 22; pip installs (OpenCV installed);
  - running all Linux-compatible test suites;
  - web search (Dec 9 patch search succeeded);
  - writing reports and code;
  - prior evidence that GitHub Actions Windows runners execute the offline regression suites.
- **Blocked (environment network policy "limited", no allowed hosts):**
  - direct fetch of henefm.com, metacw.com, ms-classic.com, nexon.com, classicrank.com, meowdb.com, reddit.com, cozy.markets and mesos.watch (proxy 403 / DNS);
  - hence no fresh HeneFM prices, wear counts or official patch pages.
  - Fix: add those exact hosts to the environment allowlist (needs user approval).
  - The HeneFM API key would need to be saved as an environment network secret, not pasted in chat. The history scope still needs HeneFM approval.
- **Impossible in the cloud:**
  - running MapleStory, live Windows capture/OCR/overlay and G HUB;
  - installing on the user's PC;
  - reading ChatGPT history/Library or private recordings.
  - These need the user's PC: PowerShell commands delivered from here, or files uploaded to the session.

## 7. Next continuation point
1. Grade the three frozen BF forecasts once Dec 13–15 HeneFM data exists. Freeze Pink Angel picks before Dec 16.
2. Verify the official Dec 9 patch notice and maintenance window; then do patch market analysis.
3. Install or confirm FM Rush v24.63.8 and the v2.7 launcher on Windows; collect one session export.
4. Append the missing farming sessions to a new register supplement. Merge-index the checkpoint branch research and the Beast state into a main handoff (as new files).
