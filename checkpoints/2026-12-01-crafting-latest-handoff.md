# Latest additive handoff — December 1 crafting research

Pre-archive verified main: c7a3cb19df35e9856c6524ddf9a88721195390fa. Conversation archive commit: 4a5605d72bfe03d17e1ea2697240b7e8524bb2d0.
This dated checkpoint is an additive supplement to checkpoints/LATEST.md and the earlier full-recovery ledgers. Do not overwrite existing history or mistake this scoped checkpoint for complete recovery.

## Required reads for the next crafting conversation
- checkpoints/2026-12-01-crafting-conversation-transcript.md
- checkpoints/2026-12-01-weaponcrafting-8-to-9-hoof-screws.md
- scrolling-ev/2026-12-01-catalyst-refresh-speed-crit-luk.md
- scrolling-ev/2026-12-01-catalyst-all-average-prices.md
- scrolling-ev/2026-12-01-avarice-crafting-costs.md
- scrolling-ev/2026-12-01-avarice-failed-opener-prices-and-12-speed-crafts.md
- scrolling-ev/CATALYST_RESEARCH.md and RESEARCH_HANDOFF.md: use consecutive ranges; earlier combined retrieval truncated.

All five research records above were reread in full at pre-archive main, with blob IDs respectively 0be5264602c3f6fd5b66ecb3247fbcdf464e4a25, 63928f72453879737fa55a060cb7d70bc6ed2b4a, dc1c66fffd6eb0ca4bd7a28c99697108bd4ef8c1, f2007edf74b811e9f38247397c7d75bf9b351a81, 9bdf315441e1e67c16ca8c6a589a3c4960c14319. The new transcript was exact-readback verified (18,125 characters, blob 10deadef8b0e04774c2e8250a1ec17a43a0b0dd3). User messages reproduced, assistant visible prose/tables transcribed; interactive controls represented by formulas, source references by linked research records, no raw uploads or collapsed commentary. Not a byte-for-byte export of all chats.

## Standing fixed inputs and newest observations
- Scroll catalyst model: Intermediate 75%, Greater 20%, Chaos 5%, Lesser 0%; user-selected model, not measured official rates. Exclude Shoes Jump from resale comparisons. HeneFM exclusively for market values; usual representative value = mean of lowest listing, 24h average sold, and available median (label actual median window and whether weighted). User-requested all-average scenario explicitly uses 24h average sold for both inputs and outputs. Do not conflate the two.
- Selling fee 3% assumed; account for full costs, liquidity, settlement, no guaranteed prices.
- Latest all-average snapshot (not synchronized live quote): catalyst 96200 (lowest 97900); Speed material+fee 15662, Gloves Crit 52257, Earring LUK 36762. I/G/C sales averages Speed 172000/10100/49600, Crit 212000/47400/81400, LUK 141900/57400/364000. Net expected profits per craft at catalyst96200: 17633, 18916.5, -940.15. 12-craft investments 1342344/1781484/1595544; expected profits 211596/226998/-11281.8; modeled loss 15.694989%/15.694989%/57.270759%. Speed preferred for ROI/turnover, Crit for profit per catalyst; not a full 20-family rescreen. At 70000 catalyst using latest average inputs, profit 43833/45116.5/25259.85. Do not treat older 70k catalyst price as current.
- User batch: 12 Shoes Speed catalyst crafts, best reconstructed result 9 Intermediate, 3 Greater, 0 Chaos, 0 Lesser, overlapping screenshot logs (not uniquely numbered). Observed recipe 1 catalyst,3 amethyst,10 fragments,1 parchment,10000 fee,+60 mastery per craft; 12/36/120/12,120000 fees,+720 mastery. Net valuation 1530951 after 3% fee at prior I172000/G10100. Profit estimate 503007 at catalyst70000 or 188607 at96200. Actual purchases and sale receipts missing. Keep separate from prior community sample, no automatic alteration of 75/20/5. P(no Chaos in 12)=54.036%. 
- Fixed six-slot average-ATT Avarice gross resale values from user: Dark44000, Blood15000, Adamantium30000; net42680/14550/29100 assuming 3%. These are failed opener recovery values, not NPC prices, clean seven-slot prices, or successful +4 ATT values. Retain earlier mandatory NPC rule for failed Pansy earrings, not claws.
- Weaponcrafting 8->9: requires2214 mastery from zero at lv8, character45. Screw recipe10 hooves->3 screws,15 mastery, zero fee; 148 crafts,1480 hooves,444 screws. Test one craft for mastery before bulk buy; no in-game test yet. At hoof45, cost66600; screw169 net profit6184.92.
- Steel Avarice craft raw-material cost52392 (4 bronze,4 iron,60 processed leather,24 screws,11500 fee). Alternative clean 28 ATT 7-slot Steel purchase23500. Upgrade recipes 5 garnet/adamantium/black crystal and 40000/40000/45000 fee; full raw craft costs Blood93547, Adam93977, Dark121892. Bought Steel upgrade costs64655/65085/93000. Recent clean average resale30700/67200/81300. Do not use all-stat headline Steel average as clean price. Weapon catalyst roll odds unknown; do not use scroll catalyst distribution.

## Supplemental calculation: updated expected cost per successful Greater opener
Using the user's new six-slot failure resale prices (3% fee) and historical Greater101600, success probability .10, no destruction, eventual full resale of failures:
E[net cost per success]=(base+101600-.9*net_failed)/.10.
| Claw | Raw-material crafting | Upgrade bought Steel | Buy clean at recent average |
|---|---:|---:|---:|
| Blood | 1820520 | 1531600 | 1192050 |
| Adamantium | 1693870 | 1404950 | 1426100 |
| Dark | 1850800 | 1561880 | 1444880 |
All successful outputs 33 ATT, six slots assuming standard clean 29 ATT. Adamantium is cheapest self-made among three under these assumptions, Blood cheapest if buying clean. Values exclude timing/opportunity cost, unsuccessful sale risk and above-average rolls. These are production costs, not verified profitable sales. Actual success market price not yet recovered. This supersedes NPC-only opener estimates for the user-selected FM resale scenario; old data retained for comparison. Formula verified arithmetically; no game execution.

## Next work and gaps
1. Refresh current HeneFM snapshot and collect 33 ATT six-slot sale evidence for all three Avarices; compare expected net profit, not just expected successful production cost. Preserve stats/slots/actual sold versus asking and sample dates.
2. Capture actual 12-craft input paid prices and completed scroll sales if supplied; verify per-craft chronology if logs become available. Record every new batch independently. No raw screenshot upload to public repo.
3. Revisit full 20-family catalyst recipe profitability and weighted median sourcing, avoiding stale prices, verify fee assumptions. No new live web lookup in this checkpoint turn.
4. Full repository recovery still incomplete; resume existing path/blob/range ledger checkpoints/2026-12-01-fresh-full-recovery-a15c39e-coverage.tsv: AGENTS.md line51 and checkpoints/LATEST.md line51 remain first fresh partial ranges; historical ledger separate. No claim of full recovery, new scanner runtime, test runs, or installer changes. Preserve previous runtime and farming handoff.
5. Do not overwrite existing LATEST.md or earlier records. New dated checkpoint is the latest crafting supplement; follow it together with prior handoffs.
