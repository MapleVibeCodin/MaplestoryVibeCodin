# Accessible project dialogue — 2026-11-29, part 1

Scope: subsequent visible dialogue following the earlier recovery checkpoint. User and assistant text transcribed from the available conversation, in order. Rendered images, private attachments, internal tool traffic and interactive component implementation are omitted; visible prose/table content is retained where accessible. Citation handles are historical, not independently reusable. This is not a platform-native full export. Prior statements are preserved as historical claims, not certified facts. Account-specific screenshots and identifiers are not published.

## User
what level are red drakes and golems? im level 46 when can i hit them

## Assistant
In **MapleStory Classic World**, Stone Golems are level 56, Dark Stone Golems are level 58, and Red Drakes are level 60. You can hit all three at level 46 if you have enough accuracy.

## Accuracy required at level 46

| Monster | Level | Minimum to hit | 50% hit | 90% hit | 100% hit |
|---|---:|---:|---:|---:|---:|
| Stone Golem | 56 | 84 | 107 | 130 | 136 |
| Dark Stone Golem | 58 | 92 | 117 | 142 | 149 |
| Red Drake | 60 | 108 | 139 | 168 | 176 |

## Accuracy needed as you level up

These are the estimated requirements to **never miss**, calculated using the current Classic World hit formula.

| Your level | Stone Golem | Dark Stone Golem | Red Drake |
|---:|---:|---:|---:|
| **46** | 136 | 149 | 176 |
| 48 | 129 | 141 | 167 |
| 50 | 121 | 133 | 158 |
| 52 | 113 | 125 | 149 |
| 54 | 106 | 117 | 141 |
| 56 | 98 | 109 | 132 |
| 58 | 98 | 101 | 123 |
| 60 | 98 | 101 | 114 |

## Your hit rate calculator

[Interactive calculator: character level 46–65, total accuracy 50–200; original calculation preserved below as source expression, not a validated formula.]

const mobs=[["Stone Golem",56,30],["Dark Stone Golem",58,31],["Red Drake",60,35]]
const hit=(a,l,m,v)=>{if(a<=0)return 0;const b=a*100/((Math.max(0,m-l)*2+51)*5);const s=.15+.2/(1+Math.exp((b-v)/12));return Math.max(0,Math.min(1,(1+s-v/b)/(2*s)))*100}

100 ACC is an illustrative starting value, not your measured accuracy.

For efficient farming, I'd aim for at least **90% hit rate**, especially given the additional damage penalty against higher-level monsters.

Tell me your current **ACC from your stat window**, and I can calculate exactly which level you should transition to each monster, accounting for your natural Assassin accuracy growth.

## User
where to kill stone golem

## Assistant
**Golem's Temple III** has the most Stone Golem spawn points, but I'd try **Golem's Temple IV** first for your level 46 Assassin because of its higher golem concentration and smaller monster pool.

| Map | Golem spawns | Golem concentration |
|---|---:|---:|
| [Golem's Temple IV](https://meowdb.com/msclassic/maps/010001106) | 8 | **50%** |
| [Golem's Temple III](https://meowdb.com/msclassic/maps/010001105) | 10 | 43% |
| [Golem's Temple II](https://meowdb.com/msclassic/maps/010001104) | 7 | 47% |
| [Golem's Temple I](https://meowdb.com/msclassic/maps/010001103) | 9 | 45% |
| [Temple Entrance](https://meowdb.com/msclassic/maps/010001102) | 9 | 38% |

## How to get there

Henesys → The Road to the Dungeon → Henesys Dungeon Entrance → The Breathing Rock → The Entrance of Golem's Temple → Temple IV.

## Stone Golem stats

- Level: **56**
- HP: 5,134
- EXP: 175
- Respawn tick: approximately 7.56 seconds
- Slow movement; stays on its floor.

I'd test Temple IV first for stationary ranged farming. Its actual EXP and mesos per hour for your Assassin are still unverified.

## User
find me all good drops at forgotten hollow. high value henefm

## Assistant progress
I’ll cross-check Forgotten Hollow monster drop tables against HeneFM prices, and separate confirmed market values from unpriced drops.

Cromi is still valuable, but Sai and Lion’s Fang have fallen substantially. I’m checking the scroll prices separately because they may be better farming targets than ordinary weapon drops.

## Assistant
# Forgotten Hollow — high-value drops

For your level 46 Assassin, **Rafflesia, Raffle and Golden Stirge are particularly interesting money targets.** Duskmander becomes attractive once you can kill it efficiently.

I used HeneFM exclusively for market valuations. Several level 50 weapons have fallen significantly in price since Forgotten Hollow launched.

## 1. Most valuable drops

HeneFM price snapshots retrieved November 29, 2026, ranked by reported 24-hour average sale price where available.

| Item | Monster (Lv.) | Lowest listed | Avg. sold |
|---|---|---:|---:|
| [Cromi](https://henefm.com/items/1372007) | Myewood (54) | 1.59M | **1.50M** |
| [Gloves ATT Lesser](https://henefm.com/items/2040800) | Rotten Mushroom (56) | 725k | **696.8k** |
| [Steel Slain](https://henefm.com/items/1472018) | Myewood (54) | 600k | **609.2k**¹ |
| [Overall DEX Intermediate](https://henefm.com/items/2040509) | Rafflesia (47) | 400k | **467.3k** |
| [Overall INT Intermediate](https://henefm.com/items/2040513) | Duskmander (50) | 460k | **462.6k** |
| [Cape LUK Intermediate](https://henefm.com/items/2041021) | Golden Stirge (42) | 390k | **399k** |
| [Overall STR Intermediate](https://henefm.com/items/2040505) | Duskmander (50) | 400k | **384.9k** |
| [Sai](https://henefm.com/items/1332016) | Duskmander (50) | 253k | **304.9k** |
| [Gloves M.ATT Intermediate](https://henefm.com/items/2040805) | Raffle (40) | 290k | **303.5k**¹ |
| [Lion's Fang](https://henefm.com/items/1402008) | Sporewood (59) | 300k | **267.5k** |
| [Gloves M.ATT Lesser](https://henefm.com/items/2040804) | Rotten Mushroom (56) | 200k | **206.8k** |
| [Olympus](https://henefm.com/items/1452007) | Echopus (45) | 140k | **155.1k** |
| [Earring LUK Intermediate](https://henefm.com/items/2040313) | Rafflesia (47) | 123.6k | **130.7k** |
| [Shield DEF Intermediate](https://henefm.com/items/2040901) | Sporewood (59) | 110k | **116.8k** |
| [Blue Calas](https://henefm.com/items/1050029) | Echopus (45) | 72k | — |

¹ Older HeneFM snapshot. Equipment prices vary substantially by clean stats.

Drop associations are based on community-reported Classic World drops, not old MapleStory drop tables.

## 2. Other drops worth checking

| Drop | Monster | HeneFM value |
|---|---|---:|
| Cape DEX Intermediate | Sporewood | 401.3k |
| Earring DEX Intermediate | Glowshroom | 102k |
| Earring STR Intermediate | Myewood | 102.1k |
| Bamboo Spear | Rafflesia | 17–125k, depending on stats |
| Blood Avarice | Raffle | 30–100k, depending on stats |
| Rower | Sporewood | ~42.5k¹ |
| Golden Mole | Golden Stirge | 30.7k |
| Jeweled Katar | Rafflesia | 26.9k¹ |

Rotten Mushmom also reportedly drops Blue Napoleon, Overall INT Intermediate, Gloves Crit Rate Intermediate and crafting catalysts. I couldn't verify every current price.

## 3. Best monsters for your level

**1. Rafflesia — Lv. 47**

467.3k DEX scroll / 130.7k LUK scroll

2,285 HP · 117 EXP

Best maps: Hanging Gardens of Rot, Forbidden Entrance.

**2. Raffle — Lv. 40**

303.5k M.ATT scroll

1,722 HP · 85 EXP

Best maps: Forgotten Entrance II and III.

**3. Golden Stirge — Lv. 42**

399k Cape LUK scroll

1,278 HP · 93 EXP

Best maps: Forgotten Entrance I, Primeval Forest II. Limited spawns.

**4. Duskmander — Lv. 50**

Three drops worth 300–465k each

2,682 HP · 133 EXP

Best maps: Forbidden Entrance, Perilous Descent II.

**5. Echopus — Lv. 45**

155.1k Olympus

2,163 HP · 107 EXP

Best maps: Perilous Descent I, Primeval Forest II.

## 4. Maps to prioritize

| Map | Valuable monster spawn points | Recommended priority |
|---|---|---|
| Forgotten Entrance II | 14 Raffle | Very high |
| Forgotten Entrance III | 14 Raffle | Very high |
| Forbidden Entrance | 13 Rafflesia, 12 Duskmander | Very high if accuracy permits |
| Forgotten Entrance I | 6 Golden Stirge | High |
| Primeval Forest II | 9 Echopus, 6 Golden Stirge | High |
| Perilous Descent II | 11 Echopus, 11 Duskmander | High |
| Hanging Gardens of Rot | 19 Rafflesia | High |
| Lingering Regret | 21 Myewood, 16 Echopus | Later |
| Another Sanctuary | 15 Rotten Mushroom, 7 Sporewood | Later |

**My pick at level 46: Forgotten Entrance II for easier farming, or Forbidden Entrance for greater rare-drop potential.**

Actual drop probabilities remain unknown, so these are farming priorities, not verified rankings of expected mesos/hr. The community drop tables are also incomplete; I wouldn't claim this is an exhaustive list of every possible valuable drop.

## User
find me every spawn with duskmander. that isn't super insanely populated by everyone.

## Assistant
There are **exactly six maps containing Duskmanders** in Forgotten Hollow, with 58 total spawn points across them, according to MeowDB.

I'd prioritize **Precipice of Darkness and Decayed Tunnel I** if you're trying to avoid the crowded training parties.

| Map | Duskmander spawns | Concentration | Crowd outlook |
|---|---:|---:|---|
| Precipice of Darkness | 9 | 24% | Promising |
| Decayed Tunnel I | 11 | 55% | Worth checking |
| The End of Fleeting Light | 6 | 24% | Worth checking |
| Perilous Descent II | 11 | 38% | Mixed |
| Forbidden Entrance | 12 | 38% | Likely crowded |
| Perilous Descent III | 9 | 64% | Heavily contested |

The spawn counts are database-confirmed. Crowd outlook is based on community reports and map characteristics, not live channel occupancy.

## Best alternatives to crowded maps

**1. [Decayed Tunnel I](https://meowdb.com/msclassic/maps/010006120)**

- 11 Duskmander, 9 Evil Eye spawn points.
- Solo monster cap: 15.
- Easier secondary monsters for your level.
- Estimated 8.25 Duskmanders alive across the map, assuming proportional spawning.

Best alternative for targeted Duskmander farming.

**2. [Precipice of Darkness](https://meowdb.com/msclassic/maps/010006160)**

- 9 Duskmander, 15 Rotten Mushroom, 7 Zombie Lupin, 6 Zombie Mushroom spawn points.
- Solo monster cap: 14.
- Specifically reported as an underpopulated map on Reddit.
- Additional valuable Gloves ATT scroll drops from Rotten Mushrooms.

Best candidate for avoiding competition.

**3. [Perilous Descent II](https://meowdb.com/msclassic/maps/010006100)**

- 11 Duskmander, 11 Echopus, 5 Zombie Mushroom, 2 Jr. Boogie spawn points.
- Solo monster cap: 16.
- Good combination of valuable drops and manageable monsters.

## Maps I'd avoid

- [Perilous Descent III](https://meowdb.com/msclassic/maps/010006110) — reported guild-controlled spots and long queues.
- [The End of Fleeting Light](https://meowdb.com/msclassic/maps/010006070) — further research uncovered reports of constant player rotations and people selling spots.
- [Forbidden Entrance](https://meowdb.com/msclassic/maps/010006080) — widely recommended training map, with relatively low solo spawn capacity.

**Go to Decayed Tunnel I first.** It has nearly the same estimated active Duskmander population as Perilous Descent III, without the latter's documented competition. If that's occupied, continue deeper to Precipice of Darkness.

## User
what was my top 3 maps for meso

## Assistant
Based on your previously recorded farming sessions, **Monkey Forest II was your highest recorded meso earner**, followed by Forgotten Entrance II and Hot Sand when NPC loot is included.

| Map | Raw mesos/hr | Including NPC loot/hr | EXP/hr |
|---|---:|---:|---:|
| 🥇 Monkey Forest II | 92,217 | **103,943** | 122,381 |
| 🥈 Hot Sand | 64,605 | **88,580** | 131,948 |
| 🥉 Forgotten Entrance II | 77,371 | **85,786** | 130,720 |

## Reliability of results

| Map | Mesos measurement duration |
|---|---:|
| Monkey Forest II | 3m 15s |
| Hot Sand | 24m 06s |
| Forgotten Entrance II | 51m 03s |

**Forgotten Entrance II has your most reliable high-meso result** because of the longer measurement period. Monkey Forest II has the highest potential but needs a longer test.

All figures exclude potion costs and rare-drop FM profits.

## User
how about entereance i

## Assistant
**Forgotten Entrance I** recorded the following during your extended test:

| Metric | Per hour |
|---|---:|
| EXP | 119,444 |
| Raw mesos | 57,727 |
| NPC loot | 10,845 |
| **Total mesos** | **68,572** |

### Comparison

| Map | Total mesos/hr |
|---|---:|
| Monkey Forest II | 103,943 |
| Hot Sand | 88,580 |
| Forgotten Entrance II | 85,786 |
| Forgotten Entrance III | 72,570 |
| Forgotten Entrance I | 68,572 |

Entrance II generated approximately **25.1% more mesos** than Entrance I.

However, Entrance I has Golden Stirges that drop Cape LUK Intermediate scrolls worth approximately 399k. Rare-drop profits are not included in these farming results.

## User
[Private screenshot omitted.]
jesus find me a map with structure similar to forgotten enterance II spot im at right now 
I can hit mobs left and right and theres a good amount of spawns and theyre restricted within a certain area

## Assistant progress
I’ll look for a stationary farming pocket with the same layout: a central firing position, short platforms on both sides, and mobs confined within throwing range.

## Assistant
You're looking for a **stationary farming pocket**, not simply a high-spawn map.

Your current position is particularly good because the small central ledge separates you from the mobs, while the adjacent platforms keep them relatively close on both sides. You can turn around and attack without running the entire map.

I compared actual MeowDB minimap layouts, rather than ranking maps by total spawn count alone.

## Closest alternatives

**1. [The Faded Canopy](https://meowdb.com/msclassic/maps/010006072)**

35 spawn points · 17 active solo

**Position:** Middle of the third broad platform from the top. The relatively narrow map and bounded platforms are promising for attacking in both directions.

Glowshroom, Raffle, Echopus — levels 39–45.

**2. [Decayed Tunnel II](https://meowdb.com/msclassic/maps/010006130)**

24 spawn points · 14 active solo

**Position:** Middle of the lower platform in the left chamber. The cave walls restrict horizontal mob movement.

Particularly attractive for Rafflesia and Golden Stirge rare drops.

**3. [Primeval Forest III](https://meowdb.com/msclassic/maps/010006030)**

11 spawn points · 9 active solo

**Position:** Center of the long middle platform.

Small map with a high active-monster-to-spawn-point ratio of 82%. Raffle and Aqumander.

**4. [Decayed Tunnel I](https://meowdb.com/msclassic/maps/010006120)**

20 spawn points · 15 active solo

**Position:** Center of either chamber's lower platform.

11 Duskmander spawn points. Duskmanders stay on their floor, which is especially useful for restricting movement.

**5. [Forgotten Entrance III](https://meowdb.com/msclassic/maps/010006060)**

44 spawn points · 26 active solo

**Position:** Central section of the lowest platform.

Highest total spawn-point count among these alternatives, although it may also be crowded.

## Comparison with your previous tests

| Map | EXP/hr | Total mesos/hr |
|---|---:|---:|
| Entrance II | 130,720 | 85,786 |
| Primeval Forest III | 128,074 | 71,739 |
| Decayed Tunnel II | 124,502 | 77,070 |
| Entrance III | 112,390 | 72,570 |

**Try The Faded Canopy first, then Decayed Tunnel II.**

The proposed standing positions are based on inspected map geometry, not verified local spawn coordinates or live gameplay. I couldn't retrieve our archived coordinate analysis from GitHub this time, and live channel occupancy remains unknown.

## User
not forgotten

## Assistant
**Outside Forgotten Hollow entirely.** I inspected eight MeowDB minimaps. These four are the most promising for your level 47 Assassin and stationary left/right attacking.

**1. [Remains — Tomb I](https://meowdb.com/msclassic/maps/010004134)**

Lv. 44–47 · 23 spawn points

Try the central ruins between the two raised sides. The map is compact, reducing the distance mobs can wander.

Your previous solo result: **80,621 mesos/hr** and 128,353 EXP/hr.

**2. [Monkey Swamp II](https://meowdb.com/msclassic/maps/010003096)**

Lv. 21–41 · 26 spawn points

18 active monsters solo. Multiple short, curved platforms with restricted horizontal movement. Try the central portion of the middle platform.

**Best new candidate to test.**

**3. [Monkey Forest II](https://meowdb.com/msclassic/maps/010002023)**

Lv. 37–41 · 35 spawn points

Try the center of the lower-middle horizontal platform.

Your previous result: **103,943 mesos/hr**, although it was a short test.

**4. [Dangerous Valley](https://meowdb.com/msclassic/maps/010004101)**

Lv. 32–45 · 34 spawn points

16 active monsters solo. Short rock platforms and Copper Drakes that cannot jump between floors. Try the central rocky shelves.

Only two maps away from Perion.

## My testing priority

| Map | Previously measured mesos/hr | Potential |
|---|---:|---|
| Monkey Swamp II | Untested | Very high |
| Monkey Forest II | 103,943 | Very high |
| Remains Tomb I | 80,621 | High |
| Dangerous Valley | Untested | High |

**Go to Monkey Swamp II first.** Its compact, segmented platform structure is particularly interesting for your farming method.

I verified the minimaps and overall spawn counts, but not the exact number of monsters within throwing range of each proposed standing position or current channel occupancy.
