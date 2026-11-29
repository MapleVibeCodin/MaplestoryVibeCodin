# Retrospective NPC loot recovery — 2026-11-29 Taipei

## User (verbatim)

Whats the point if you cant capture npc loot? Go back to each and deep dive. Its there

## Updated personal benchmark

This report supersedes missing or tentative NPC entries in [the consolidated personal benchmark](2026-11-29-consolidated-personal-farming-tests.md). This is recovered known NPC sell-back value in the wallet interval, not a complete estimate of all loot, actual vendor transactions or personal kills. Wallet changes, inventory net gains and loot events are distinct observations. Potion costs excluded. EXP retains the previously validated map-specific denominator.

| Run | EXP/hr | Wallet mesos/hr | Mesos/hr with known NPC loot | NPC subtotal | Recovered inventory or pickups | Wallet window (seconds) |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| Hot Sand | 131948 | 64605 | 88580 | 9633 | 121 Tortie Shells, 83 Clang Claws | 1446.461 |
| Remains <Tomb> I party | 109613 | 61092 | 75286 | 7827 | 117 Skeledog's Bones, 57 Dirty Bandages | 1985.157 |
| Remains <Tomb> I solo | 128353 | 65373 | 80621 | 2812 | 34 Skeledog's Bones, 28 Dirty Bandages | 663.904 |
| Primeval Forest III 14:52 | 101781 | 55470 | 60704 | 774 | 18 Aqumander Tails | 532.435 |
| Primeval Forest III 15:26 | 96240 | 53162 | 64897 | 2408 | 56 Aqumander Tails | 738.730 |
| Primeval Forest III 16:06 | 128074 | 64482 | 71739 | 946 | 22 Aqumander Tails | 469.303 |
| Primeval Forest I 16:44 | 103856 | 57620 | 71003 | 691 | 13 Aqumander Tails, 3 Echopus Legs | 185.874 |
| Perilous Descent II 17:36 | 73716 | 58902 | 69439 | 2332 | 53 Echopus Legs | 796.736 |
| Perilous Descent II 18:24 | 94071 | 61549 | 70156 | 2244 | 51 Echopus Legs | 938.645 |
| Perilous Descent II 19:13 | 94191 | 57525 | 67344 | 7172 | 163 Echopus Legs | 2629.714 |
| Perilous Descent II 22:31 post-reset | 99143 | 46613 | 49992 | 941 | 13 Jr. Boogie Horns, 12 Charms of the Undead, 1 Iron Ore, 1 Gold Ore, 1 Emerald Ore, 15 Pumpkin Pieces, 12 Pie Flour, 11 Milk Jugs | 1002.398 |
| Forgotten Entrance I 23:07 | 89979 | 47859 | 48090 | 44 | 1 Aqumander Tail, 1 Pumpkin Piece | 683.988 |

Faded Canopy 17:08 early: 73099 EXP/hr and six Echopus Legs worth 264 mesos, four directly scoped and two same-map-neighbor matches. All six are at monotonic t=2362.931–2423.838, before the later window. Later Faded Canopy: 103938 EXP/hr, no priced ETC in its wallet interval. The only clean wallet pair covers 33.277 seconds (53119/hr during that brief interval). No representative combined rate for either Canopy block.

Previously priced benchmarks were checked against the existing consolidation and carry forward on their original bases.

| Run | EXP/hr | Wallet mesos/hr | Mesos/hr with known NPC loot |
| --- | ---: | ---: | ---: |
| Decayed Tunnel II | 124502 | 62927 | 77070 |
| Lingering Regret | 92078 | 40450 | 49404 |
| Precipice of Darkness | 76069 | 33880 | 38468 |
| Valley of Death | 98133 | 41321 | 49868 |
| Forgotten Entrance I extended | 119444 | 57727 | 68572 |
| Forgotten Entrance II extended | 130720 | 77371 | 85786 |
| Forgotten Entrance III | 112390 | 64988 | 72570 |
| Dangerous Croko I | 88889 | 51498 | 70294 |
| Monkey Forest II | 122381 | 92217 | 103943 |
| Another Path | 72696 | 46463 | 54778 |

Monkey Forest II wallet window 3m15s. Forgotten Entrance II extended wallet window 51m03s. Duplicate re-exports, mixed-map diagnostics and sessions without a valid wallet pair remain handled as in the consolidation.

## Evidence ledger

- 060850 Hot Sand: First ETC inventory crop contains 2 Shells and 4 Claws. Later same-archive crop 14 has 28 Shells and 18 Claws, directly verifying an early increase of 26/14. The user-supplied ending ETC page shows 123/87 and matches the archive's ending wallet. Full paired increase 121/83 is worth 9633. This is a lower-bound contribution within the 1446.461-second wallet period. Do not add the accepted Claw popup in that interval. The prior 89297 conditional rate treated pre-existing stacks as current-run loot and is superseded.
- 110554 Tomb I party: Secondary notification export accepted 0 of 2604 rows. Primary pickup journal contains scoped pickups. Two ETC inventory crops (indices 6 and 31, t=40997.9208324 and 41963.628739) show 5 Bones and 7 Bandages rising to 78/47. The 73/40 increase replaces all pickups in that interval for those two species. Journal outside this interval, within wallet window: before the first crop 2 Bones (both matched via neighboring map frames), and after the second crop 42 Bones and 17 Bandages, including 5 and 4 records rescued by timestamp-to-map matching. Scoped journal and inventory alone give 110 Bones/53 Bandages (7331 NPC). One out-of-catalog Echopus Leg excluded. No opening stock assumed as pickup.
- 112216 Tomb I solo: Secondary notification export accepted 0 of 659 rows. Within 663.904 seconds of wallet evidence the primary has 28 scoped Bones, 24 scoped Bandages, plus 6/4 unassigned records with same-map frames on either side. 217 Bones and 134 Bandages shown near end are carried inventory totals. None of the retained opening crops show those stacks, so a full inventory delta cannot be established. Scoped-only basis yields 2360 NPC, 78170 combined per hour.
- 145242, 152626, 160659 Primeval III: 0+18, 6+50 and 12+10 scoped-plus-neighbor Aqumander Tails, respectively, with primary event times inside each wallet interval. 153105 is a duplicate of 152626. 164423 Primeval I: 11+2 Aqumander Tails and 3 scoped Echopus Legs. Neighbor attribution is a retrospective map match to labeled frames immediately before and after (both no farther than 2.5 seconds), for expected species on the map. It does not make unassigned records originally scoped.
- 173622, 182424, 191307 Perilous Descent II: 46+7, 42+9 and 145+18 scoped-plus-neighbor Echopus Legs. Five Aqumander Tail OCR labels excluded from the first row because Aqumander is absent from that map's verified monster list. For 182424 the wallet rating is 61549 on the broader same-map fresh wallet pair (938.645 seconds), versus the earlier 61558 narrower pair. 191307 main wallet/hr rounds independently to 57525.
- 223140 post-reset Perilous Descent II: 13 retained ETC crops, no journal ETC inside the target window. Crops 2 and 11 at t=21666.7130952 and 22344.012277 show Boogie Horn 21→34, Charm 14→26, Iron Ore 13→14, Gold Ore 24→25, Emerald Ore 19→20, Pumpkin Piece 277→292, Pie Flour 314→326, Milk Jug 278→289. Re-opened at 3× nearest-neighbor zoom to verify quantities. Match species and ore icons to [game data item graphics](https://github.com/ohmi69/osms_datamine_dashboard/tree/main/data/current/images/items), in particular 04000029, 04000020, 04010001, 04010006 and 04020003. Other icons may appear in unrelated scrolled crops without starting/ending pairs. The NPC subtotal adds 743 common monster loot, 160 ores, 38 event materials. Earlier combat before the first ETC image and unpaired items are unquantified. Secondary map rows at t=21615 are attendance-related or unreadable.
- 230711 short Forgotten Entrance I: retested all 13 retained notification strips. Lines 7 and 8 inside the wallet window visually read “Aqumander Tail x1 earned. (Etc)” and “Pumpkin Piece x1 earned. (Etc)”, respectively. Both secondary entries were marked unreadable. No ending ETC page. The subtotal of 44 is only two verified popups. Aqumander is actually on this map.
- Source pricing: MeowDB [Aqumander Tail](https://meowdb.com/msclassic/item-db/401) 43, [Echopus Leg](https://meowdb.com/msclassic/item-db/402) 44, [Tortie Shell](https://meowdb.com/msclassic/item-db/384) 46, [Clang Claw](https://meowdb.com/msclassic/item-db/387) 49, [Skeledog Bone](https://meowdb.com/msclassic/item-db/5453) 44, [Dirty Bandage](https://meowdb.com/msclassic/item-db/5454) 47, [Horn](https://meowdb.com/msclassic/item-db/376) 35, [Charm](https://meowdb.com/msclassic/item-db/367) 24, [Iron](https://meowdb.com/msclassic/item-db/414) 20, [Gold](https://meowdb.com/msclassic/item-db/419) 60, [Emerald](https://meowdb.com/msclassic/item-db/323) 80, [Pumpkin](https://meowdb.com/msclassic/item-db/5667), [Flour](https://meowdb.com/msclassic/item-db/5668) and [Milk](https://meowdb.com/msclassic/item-db/5669) 1 each. [Perilous Descent II spawn list](https://meowdb.com/msclassic/maps/010006100), [Forgotten Entrance I spawn list](https://meowdb.com/msclassic/maps/010006040).
- Reproduction: use the original retained archive names by timecode, primary evidence_journal.jsonl scoped and unassigned messages, fresh wallet sidecar observations from the same recording_epoch, inventory_etc crops enumerated by first occurrence, and notification evidence hashes to resolve images. Never sum overlapping journals or inventory deltas. Observed failure: zero secondary accepted rows coexisted with directly readable inventory changes and journal items. Recovery verified on the cited archives and arithmetic independently recomputed. Why the secondary capture failed to retain or accept specific live messages remains unresolved. No runtime change or new runtime regression run in this research-only commit. Historical files retained. Private images, balances and raw captures omitted.

## Coverage and current exchange

This review covers the personal benchmark gaps and source cases above. Earlier missing historical footage and other conversations remain unavailable in the current exchange. The repository-wide tree, histories and ten continuity checks were not exhausted by this task.

Assistant progress messages (verbatim):

> I’ll reopen the runs with missing NPC totals and check three sources in each: the pickup journal, the saved ETC inventory images, and the retained notification crops. The summary alone can miss loot that’s visible in the recording.

> The Tomb I loot was there. Both runs have Skeledog Bones and Dirty Bandages in the pickup journal, even though the notification summary showed zero accepted rows. I also found early Hot Sand inventory images with readable shell and claw counts.

> I recovered more loot from the Primeval and Perilous runs by matching pickup timestamps to map frames. The post-reset Perilous run has no logged ETC pickups, but its inventory stacks visibly grew. I’m checking those item icons so I can price the changes.

> I matched the Perilous inventory icons to the game assets. The post-reset run gained 13 Jr. Boogie Horns and 12 Charms of the Undead, plus ores and event drops. I also recovered two Forgotten Entrance I pickups by reading the original notification images that the scanner marked unreadable.
