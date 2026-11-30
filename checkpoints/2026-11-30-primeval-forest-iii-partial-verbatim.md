# Primeval Forest III — partial verbatim archive

Coverage limitation: selected exact user messages and assistant numerical results below; not a complete transcript. Earlier commands, screenshots, rich UI and raw recordings are not included. Prior assistant claims about archive processing are reported, not independently verified here.

## User — initial test (verbatim)

5 min prim forest 3 top playform. 
Party of 3, 55 fp, 43 sin, 47 sin (me)

Start
64.23%
2053k
181 blue aquamander tail 
103 raffle petal

5 min afk top  forest 3
End
66.45
2059k
215 blue
114?petal 

## User — macro requirements (verbatim)

Made me a logitec macro that first taps 6, then holds dhift for 50 seconds. Stops and immediately (after attack cooldown so movement registers)  moves a tiny bit right then a tiny bit left so i end up on same pixel. Then immediately hold shift again for another 50 sevonds. Thrm movement. Then another 50. Thats it. Make it do i just need to copy paste

No lua script

Give me fucking powers command.

No. For creating the goddamn logitec macro

Change to move right fitst for 200 ms

No always full command

What is the spawn timer/ cycle of this map

Make this match the spawn cycle. Update macro to 300ms delay after pressing 6. Then 700 ms delay after letting go of shift. Then d first for 200ms, then a for 200ms. Make sure character is back in spot holding shift 500 ms before next spawn cycle

i just recorded a session but its not showing up. i think it crashed, how to pull up

file too big

## Recording evidence

Maple_Recovered_20261130_022431.zip.part001 through part031 submitted. Raw private recording not uploaded to GitHub.

## Assistant — corrected session results (verbatim excerpt)

| Metric | Starting | Ending |
|---|---:|---:|
| Level | 47 | 47 |
| Raw EXP | 287,159 | 429,174 |
| EXP percentage | 51.68% | 77.23% |
| Wallet | 2,019,024 | 2,086,328 |

The EXP measurement covers 59 minutes 11 seconds. The reliable wallet measurement covers 58 minutes 13 seconds because the initial balance was not reliably recognized.

| Period | EXP gained | EXP/hour |
|---|---:|---:|
| 0–10 min | 25,565 | 153,390 |
| 10–20 min | 25,610 | 153,660 |
| 20–30 min | 23,092 | 138,552 |
| 30–40 min | 23,069 | 138,414 |
| 40–50 min | 23,163 | 138,978 |
| Final 9m 11s | 21,516 | ~140,200 |

| Item | Recognized quantity |
|---|---:|
| Aqumander Tail | 175 |
| Raffle Petal | 66 |
| Mithril Ore | 7 |
| Amethyst Ore | 2 |
| Adamantium Ore | 1 |
| White Potion | 7 |
| Blue Potion | 2 |
| Pumpkin Piece | 68 |
| Pie Flour | 43 |
| Milk Jug | 26 |
| Possible additional Raffle Petal | 7 |
| Possible additional Milk Jug | 1 |
| Possible additional Pie Flour | 1 |
| Possible Bamboo Sword | 1 |

| Income | Hourly value |
|---|---:|
| Wallet mesos | 69,367 |
| Recognized Aqumander Tail pickups | 7,624 |
| Recognized Raffle Petal pickups | 2,676 |
| **Combined identified income** | **79,667** |

This excludes ores, equipment, event ingredients and potions. The ETC portion is likely undercounted.

## Assistant — final macro timing (verbatim excerpt)

With your new **600 ms cooldown**, change only the two Shift holds.

| Setting | Correct duration |
|---|---:|
| First Shift | **52,134 ms** |
| Second Shift | **51,767 ms** |
| Everything else | Unchanged |

### Timing calculation

- Buff and pet food: 367 ms
- Attack cooldown: 600 ms
- Movement sequence: 186 ms
- Total movement reset: 786 ms
- Spawn cycle: 7,560 ms

**First attack interval:** 52,134 + 786 = 52,920 ms.

**Second attack interval:** 51,767 + 786 + 367 = 52,920 ms.

**Total macro duration: 105,840 ms — exactly 14 spawn cycles.**

Start the first Shift hold 500 ms before a spawn wave. Both attack windows will then nominally resume 500 ms before subsequent spawn waves, assuming no G HUB playback or server timing drift.

## Assistant — map comparison (verbatim excerpt)

| Map | Raw mesos/hr | With NPC loot/hr | EXP/hr |
|---|---:|---:|---:|
| Primeval III — 5 min | 72,000 | **94,824** | 148,033 |
| Forest Up North VIII | **90,000** | Unknown | 135,000 |
| Hot Sand | 64,605 | 88,580 | 131,948 |
| Tomb I solo | 65,373 | 80,621 | 128,353 |
| Primeval III — full hour | 69,367 | 79,667* | 143,973 |
| Ant Tunnel IV | 78,000 | Unknown | 78,000 |
| Primeval Forest I | 57,620 | 71,003 | 103,856 |
| Forgotten Entrance I | 57,727 | 68,572 | 119,444 |

*Incomplete ETC recognition. All figures exclude potion costs.

## User — archival request (verbatim)

ok now make sure all of this is recorded to github verbatum. copy paste everything including ur commends, my comments,, and data. word for word. tell me whre it is.

Ok do that for fucks sake

SO SAVE IT

## Unresolved

Complete verbatim transcript and original command blocks still need archiving. No runtime change or regression test performed. Numerical results are prior assistant reports, not independently reprocessed in this archival turn.
