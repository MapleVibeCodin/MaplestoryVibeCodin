# NPC loot recovery exchange — 2026-11-29 Taipei

## User (verbatim)

Whats the point if you cant capture npc loot? Go back to each and deep dive. Its there

## Assistant progress messages (verbatim)

> I’ll reopen the runs with missing NPC totals and check three sources in each: the pickup journal, the saved ETC inventory images, and the retained notification crops. The summary alone can miss loot that’s visible in the recording.

> The Tomb I loot was there. Both runs have Skeledog Bones and Dirty Bandages in the pickup journal, even though the notification summary showed zero accepted rows. I also found early Hot Sand inventory images with readable shell and claw counts.

> I recovered more loot from the Primeval and Perilous runs by matching pickup timestamps to map frames. The post-reset Perilous run has no logged ETC pickups, but its inventory stacks visibly grew. I’m checking those item icons so I can price the changes.

> I matched the Perilous inventory icons to the game assets. The post-reset run gained 13 Jr. Boogie Horns and 12 Charms of the Undead, plus ores and event drops. I also recovered two Forgotten Entrance I pickups by reading the original notification images that the scanner marked unreadable.

## Assistant final reply (verbatim)

| Test | EXP/hr | Wallet mesos/hr | Mesos/hr including known NPC loot |
|---|---:|---:|---:|
| **Hot Sand** | **131,948** | **64,605** | **88,580** |
| **Tomb I solo** | **128,353** | **65,373** | **80,621** |
| **Tomb I party** | **109,613** | **61,092** | **75,286** |

Potion costs excluded. I recovered or corrected NPC loot values in **12 tests**. The earlier report missed loot that was visible in the original evidence.

- **Hot Sand** gained **121 Tortie Shells and 83 Clang Claws**, worth **9,633 mesos**. The opening inventory already had 2 shells and 4 claws. Subtracting those from the ending screenshot corrects the earlier 89,297/hr estimate to **88,580/hr**. genui{"citation":{"refs":["turn634606961search0","turn689927010search2"]}}
- **Tomb I solo** yielded **34 Skeledog’s Bones and 28 Dirty Bandages**, worth **2,812 mesos**. **Party** yielded **117 bones and 57 bandages**, worth **7,827 mesos**. For the party run I used the inventory change where both stacks were visible, and the pickup journal for the rest of the wallet window. The solo total comes from the pickup journal. The solo test ran **17.1% higher EXP/hr** and **7.1% higher combined mesos/hr** than the party test. The secondary notification report accepted **zero rows in both tests**. genui{"citation":{"refs":["turn634606961search1","turn634606961search2"]}}

### Other runs with recovered loot

| Test | EXP/hr | Wallet mesos/hr | Mesos/hr including known NPC loot | Recovered ETC and NPC subtotal |
|---|---:|---:|---:|---|
| Primeval Forest III · 14:52 | 101,781 | 55,470 | **60,704** | 18 Aqumander Tails · 774 |
| Primeval Forest III · 15:26 | 96,240 | 53,162 | **64,897** | 56 Aqumander Tails · 2,408 |
| Primeval Forest III · 16:06 | 128,074 | 64,482 | **71,739** | 22 Aqumander Tails · 946 |
| Primeval Forest I · 16:44 | 103,856 | 57,620 | **71,003** | 13 Aqumander Tails, 3 Echopus Legs · 691 |
| Perilous Descent II · 17:36 | 73,716 | 58,902 | **69,439** | 53 Echopus Legs · 2,332 |
| Perilous Descent II · 18:24 | 94,071 | 61,549 | **70,156** | 51 Echopus Legs · 2,244 |
| Perilous Descent II · 19:13 | 94,191 | 57,525 | **67,344** | 163 Echopus Legs · 7,172 |
| Perilous Descent II · 22:31, post-reset | 99,143 | 46,613 | **49,992** | 13 Jr. Boogie Horns, 12 Charms of the Undead, 3 ores, 38 event items · 941 |
| Forgotten Entrance I · 23:07 | 89,979 | 47,859 | **48,090** | 1 Aqumander Tail, 1 Pumpkin Piece · 44 |

The **22:31 Perilous** figures came from matching the before-and-after inventory icons and stack counts. The **23:07 Forgotten Entrance I** figures came from two readable pickup images. That run has no closing ETC image, so **48,090/hr is a minimum**. At **Faded Canopy**, I recovered **6 Echopus Legs worth 264 mesos** before the only readable wallet interval, which lasted 33 seconds. A combined rate for either Canopy block remains unverified. genui{"citation":{"refs":["turn211155808search2","turn168919906search0","turn168919906search1","turn135309998view0"]}}

The full table, item prices, timestamps, and coverage gaps are in the [verified GitHub report](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/7209e30a4a2aa705ca6c7e9df675bf2c10579611/cash-overlay-v1/research/2026-11-29-retrospective-npc-loot-recovery.md). This was a replay of the farming evidence. I made no scanner changes, and the repository-wide recovery is still incomplete.
