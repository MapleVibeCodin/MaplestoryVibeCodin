# All 42 MCWO community map entries — independent Lucky Seven spot and route analysis

User verbatim: great. now use that for all of the maps that mcwo reccomended, use every single map and double check on meowdb the database and then for each of those maps. do a detailed analysis of route, 5 best spots on each specific map.

Source: exact user-pasted 490-line community snapshot (blob 31ce9dc4bc6ab48b403398b1791b0358fc254e87), level 50 solo Night Lord path, 19 core, 15 wider, 8 early entries. Map coordinates from public OSMS Data Explorer maps.json (blob 0eaa0297f044d66d83d8aac6b0072c86350c6968); monster stats monsters.json (blob 14dbdfdd188a9c5b6b53129a0ba41c5e0593d889). MeowDB map pages for 41 resolved IDs opened; Tomb I and III English retrieval failed, Spanish pages accessed, older capacity rules noted. Unsuffixed Burnt Land does not resolve: MeowDB A-Z lists I–V only; 41 unique maps, all five numbered Burnt Land maps individually analyzed. No guess for unsuffixed entry. Map pages linked per row; coordinate positions from independent source, not extracted from MeowDB's interactive loop. Actual page counts checked on a subset, page identity checked across all 41; not every count/cap independently verified. Older models differ: Another Path raw data cap24 >23 points; MeowDB cap23; Forest Evil I raw19 vs MeowDB 12.8. Use raw dataset cap (clamped to spawn count) solely as illustrative occupancy proxy, not server measurement. Tomb III Spanish older 75% model disagrees with raw cap10; don't assume live rate. No browser access to tab outputs, no foothold/rope graph. All rankings provisional geometry only.

## Method
Build: Lv48 Assassin, LUK238, DEX40, STR4, acc107, speed128%, jump107%, Lucky Seven20 and Keen Eyes15; previous raw damage estimate ~1146/cast. Candidate centers sampled at every spawn y and x offsets -60 to +60 by 10, unique coordinate, 65–400px horizontal range and abs(target.y - anchor.y +8) <= abs(dx)/4. Geometry excludes wall/platform collision, actual actor heights and movement. Count unique spawn indices, separate left/right; Lucky Seven one target per cast. Rank by total, then min(left,right), then crude tie-break sum EXP / ceil(HP/1146) (ignores defense/accuracy, not forecast), deterministic coordinates. Select nonoverlapping spatial zones with >350px x or >180px y; if fewer than five, relax separation to >120 x or >65 y and require distinct coverage sets. Never fabricate a fifth if unavailable. Upper/middle/lower are relative map spawn y thirds (not platform numbers). For each candidate estimated occupied points = coverage × min(raw cap, spawn count)/spawn count under hypothetical uniform occupancy; not observed. Short patrol picks a pair 100–650px apart horizontally, <=45px vertical difference, with incremental coverage, maximizes union/(1+dx/400+dy/100). Not necessarily same walkable platform. Full loop tests permutations of selected spots starting at spot1, minimizes sum(abs(dx)+3 abs(dy)) including return; this is a distance penalty proxy, not real travel distance or time. Route requires terrain/rope verification; not a claim of walkability. Five spots ranked by geometry only, not actual meso/EXP. No new runtime or game tests; no prediction of personal rates. Community mesos definition not verified as NPC-inclusive, early rows sparse. All map records analyzed in order, no omission. Total positive distinct candidate positions screened 20390.

## 1. Remains Tomb III
Community: 170,947EXP/hr; mesos/hr not known; Lv 47–53; 4 players · 2.5 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010004136) · 21 datamined points; dataset cap 10 (occupancy proxy cap 10). Species: Skeledog ×4, Mummydog ×15, Skeleton Soldier ×2.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1363, 807) | upper | 3 | 3 | 6 | 2.86 | Skeledog ×3, Mummydog ×3 |
| 2 | (897, 810) | upper | 2 | 3 | 5 | 2.38 | Skeledog ×2, Mummydog ×2, Skeleton Soldier ×1 |
| 3 | (525, 808) | upper | 2 | 2 | 4 | 1.90 | Skeledog ×1, Mummydog ×3 |
| 4 | (824, 1099) | lower | 2 | 2 | 4 | 1.90 | Mummydog ×3, Skeleton Soldier ×1 |
| 5 | (1241, 1099) | lower | 2 | 2 | 4 | 1.90 | Mummydog ×4 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1135, 765) ↔ (1031, 768), 104px horizontal / 3px vertical, 9 unique points (Skeledog ×3, Mummydog ×6). Verify ground continuity first.

Wide circuit: 1 → 2 → 3 → 4 → 5 → 1; union 19/21 (90.5%) static spawn points; weighted travel proxy 3440. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Mummydog: Lv47, HP 2513, EXP 117, PDEF 15; Skeleton Soldier: Lv57, HP 3872, EXP 183, PDEF 15; Skeledog: Lv44, HP 2134, EXP 102, PDEF 15. Higher-level monsters: validate accuracy and time to kill before ranking. High HP targets may require several casts; density alone overstates performance. 

## 2. The Forest of Evil II
Community: 148,859EXP/hr; 65,325 mesos/hr; Lv 47–53; 5 players · 3 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010002026) · 39 datamined points; dataset cap 21 (occupancy proxy cap 21). Species: Zombie Lupin ×16, Malady ×23.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (852, 2144) | lower | 3 | 2 | 5 | 2.69 | Zombie Lupin ×3, Malady ×2 |
| 2 | (1386, 824) | upper | 2 | 2 | 4 | 2.15 | Zombie Lupin ×1, Malady ×3 |
| 3 | (570, 1844) | lower | 2 | 2 | 4 | 2.15 | Zombie Lupin ×2, Malady ×2 |
| 4 | (1316, 2144) | lower | 2 | 2 | 4 | 2.15 | Zombie Lupin ×2, Malady ×2 |
| 5 | (668, 944) | upper | 2 | 1 | 3 | 1.62 | Zombie Lupin ×1, Malady ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (852, 2144) ↔ (690, 2144), 162px horizontal / 0px vertical, 7 unique points (Zombie Lupin ×4, Malady ×3). Verify ground continuity first.

Wide circuit: 1 → 3 → 5 → 2 → 4 → 1; union 18/39 (46.2%) static spawn points; weighted travel proxy 9552. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Malady: Lv55, HP 2998, EXP 167, PDEF 5; Zombie Lupin: Lv41, HP 1774, EXP 89, PDEF 5. Higher-level monsters: validate accuracy and time to kill before ranking. High HP targets may require several casts; density alone overstates performance. 

## 3. Remains Tomb I
Community: 144,551EXP/hr; mesos/hr not known; Lv 47–53; 6 players · 11 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010004134) · 23 datamined points; dataset cap 10 (occupancy proxy cap 10). Species: Skeledog ×16, Mummydog ×7.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1689, 1092) | lower | 3 | 3 | 6 | 2.61 | Skeledog ×4, Mummydog ×2 |
| 2 | (1192, 745) | upper | 3 | 2 | 5 | 2.17 | Skeledog ×5 |
| 3 | (1164, 1092) | lower | 2 | 3 | 5 | 2.17 | Skeledog ×4, Mummydog ×1 |
| 4 | (758, 1092) | lower | 2 | 2 | 4 | 1.74 | Skeledog ×4 |
| 5 | (762, 798) | upper | 1 | 2 | 3 | 1.30 | Skeledog ×2, Mummydog ×1 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1689, 1092) ↔ (1546, 1092), 143px horizontal / 0px vertical, 8 unique points (Skeledog ×6, Mummydog ×2). Verify ground continuity first.

Wide circuit: 1 → 2 → 5 → 4 → 3 → 1; union 17/23 (73.9%) static spawn points; weighted travel proxy 3944. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Skeledog: Lv44, HP 2134, EXP 102, PDEF 15; Mummydog: Lv47, HP 2513, EXP 117, PDEF 15. High HP targets may require several casts; density alone overstates performance. 

## 4. Monkey Forest I
Community: 138,696EXP/hr; 64,859 mesos/hr; Lv 47–53 includes 1 new player; 13 players · 27 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010002021) · 23 datamined points; dataset cap 21 (occupancy proxy cap 21). Species: Green Mushroom ×9, Lupin ×14.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1278, 2289) | lower | 2 | 3 | 5 | 4.57 | Lupin ×5 |
| 2 | (399, 2289) | lower | 2 | 2 | 4 | 3.65 | Lupin ×4 |
| 3 | (758, 2289) | lower | 2 | 2 | 4 | 3.65 | Green Mushroom ×1, Lupin ×3 |
| 4 | (455, 1869) | middle | 2 | 1 | 3 | 2.74 | Lupin ×3 |
| 5 | (1633, 2289) | lower | 3 | 0 | 3 | 2.74 | Green Mushroom ×1, Lupin ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1278, 2289) ↔ (1139, 2289), 139px horizontal / 0px vertical, 7 unique points (Green Mushroom ×1, Lupin ×6). Verify ground continuity first.

Wide circuit: 1 → 2 → 4 → 3 → 5 → 1; union 14/23 (60.9%) static spawn points; weighted travel proxy 4988. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Lupin: Lv37, HP 1336, EXP 75, PDEF 5; Green Mushroom: Lv14, HP 233, EXP 26, PDEF 0. 

## 5. Monkey Forest II
Community: 130,041EXP/hr; 68,340 mesos/hr; Lv 47–53; 11 players · 20 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010002023) · 35 datamined points; dataset cap 17 (occupancy proxy cap 17). Species: Lupin ×10, Zombie Lupin ×25.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1196, 1794) | lower | 3 | 3 | 6 | 2.91 | Lupin ×1, Zombie Lupin ×5 |
| 2 | (1014, 834) | upper | 2 | 3 | 5 | 2.43 | Lupin ×1, Zombie Lupin ×4 |
| 3 | (1373, 894) | upper | 3 | 2 | 5 | 2.43 | Lupin ×1, Zombie Lupin ×4 |
| 4 | (1054, 2154) | lower | 2 | 3 | 5 | 2.43 | Lupin ×2, Zombie Lupin ×3 |
| 5 | (427, 2154) | lower | 2 | 2 | 4 | 1.94 | Zombie Lupin ×4 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1226, 1794) ↔ (1333, 1794), 107px horizontal / 0px vertical, 8 unique points (Lupin ×3, Zombie Lupin ×5). Verify ground continuity first.

Wide circuit: 1 → 3 → 2 → 5 → 4 → 1; union 21/35 (60.0%) static spawn points; weighted travel proxy 9812. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Zombie Lupin: Lv41, HP 1774, EXP 89, PDEF 5; Lupin: Lv37, HP 1336, EXP 75, PDEF 5. 

## 6. Drake Hunting Ground
Community: 129,762EXP/hr; 59,316 mesos/hr; Lv 47–53; 6 players · 3.5 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010005075) · 22 datamined points; dataset cap 15 (occupancy proxy cap 15). Species: Horny Mushroom ×2, Jr. Boogie 2 ×2, Drake ×18.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1153, 1331) | lower | 2 | 2 | 4 | 2.73 | Drake ×4 |
| 2 | (1401, 1529) | lower | 2 | 2 | 4 | 2.73 | Drake ×4 |
| 3 | (1067, 1064) | middle | 1 | 2 | 3 | 2.05 | Drake ×3 |
| 4 | (934, 1539) | lower | 1 | 2 | 3 | 2.05 | Drake ×3 |
| 5 | (1511, 1317) | lower | 2 | 0 | 2 | 1.36 | Drake ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1162, 1540) ↔ (1353, 1536), 191px horizontal / 4px vertical, 7 unique points (Jr. Boogie 2 ×1, Drake ×6). Verify ground continuity first.

Wide circuit: 1 → 3 → 4 → 2 → 5 → 1; union 13/22 (59.1%) static spawn points; weighted travel proxy 4088. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Drake: Lv50, HP 2950, EXP 133, PDEF 15; Horny Mushroom: Lv22, HP 403, EXP 41, PDEF 10; Jr. Boogie 2: Lv35, HP 1395, EXP 69, PDEF 50. Higher-level monsters: validate accuracy and time to kill before ranking. High HP targets may require several casts; density alone overstates performance. 

## 7. Lorang Lorang
Community: 128,654EXP/hr; 64,921 mesos/hr; Lv 47–53 includes 1 new player; 15 players · 14 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010007020) · 40 datamined points; dataset cap 36 (occupancy proxy cap 36). Species: Lupin ×5, Lorang ×35.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (3023, 2126) | lower | 2 | 2 | 4 | 3.60 | Lupin ×2, Lorang ×2 |
| 2 | (2060, 697) | upper | 1 | 2 | 3 | 2.70 | Lorang ×3 |
| 3 | (1971, 1057) | upper | 2 | 1 | 3 | 2.70 | Lorang ×3 |
| 4 | (2334, 1057) | upper | 1 | 2 | 3 | 2.70 | Lorang ×3 |
| 5 | (1457, 1657) | middle | 2 | 1 | 3 | 2.70 | Lorang ×3 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (3023, 2126) ↔ (2892, 2108), 131px horizontal / 18px vertical, 6 unique points (Lupin ×3, Lorang ×3). Verify ground continuity first.

Wide circuit: 1 → 4 → 2 → 3 → 5 → 1; union 16/40 (40.0%) static spawn points; weighted travel proxy 11706. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Lorang: Lv38, HP 1714, EXP 78, PDEF 10; Lupin: Lv37, HP 1336, EXP 75, PDEF 5. 

## 8. Line 2 Area 3
Community: 123,924EXP/hr; 58,927 mesos/hr; Lv 47–53 includes 1 new player; 7 players · 4.3 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010003068) · 68 datamined points; dataset cap 17 (occupancy proxy cap 17). Species: Wraith ×68.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1214, 700) | upper | 2 | 3 | 5 | 1.25 | Wraith ×5 |
| 2 | (1575, 700) | upper | 3 | 2 | 5 | 1.25 | Wraith ×5 |
| 3 | (1878, 940) | middle | 2 | 3 | 5 | 1.25 | Wraith ×5 |
| 4 | (817, 700) | upper | 2 | 2 | 4 | 1.00 | Wraith ×4 |
| 5 | (1927, 700) | upper | 2 | 2 | 4 | 1.00 | Wraith ×4 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (2505, 880) ↔ (2607, 880), 102px horizontal / 0px vertical, 7 unique points (Wraith ×7). Verify ground continuity first.

Wide circuit: 1 → 2 → 3 → 5 → 4 → 1; union 17/68 (25.0%) static spawn points; weighted travel proxy 3660. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Wraith: Lv48, HP 2350, EXP 122, PDEF 30. 

## 9. Line 1 Area 4
Community: 121,752EXP/hr; 52,244 mesos/hr; Lv 47–53 includes 1 new player; 9 players · 7 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010003065) · 59 datamined points; dataset cap 18 (occupancy proxy cap 18). Species: Wraith ×59.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (2825, 940) | middle | 2 | 3 | 5 | 1.53 | Wraith ×5 |
| 2 | (2286, 850) | upper | 2 | 2 | 4 | 1.22 | Wraith ×4 |
| 3 | (1919, 1190) | lower | 2 | 2 | 4 | 1.22 | Wraith ×4 |
| 4 | (2414, 1190) | lower | 2 | 2 | 4 | 1.22 | Wraith ×4 |
| 5 | (2770, 1190) | lower | 2 | 2 | 4 | 1.22 | Wraith ×4 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (2825, 940) ↔ (2716, 940), 109px horizontal / 0px vertical, 7 unique points (Wraith ×7). Verify ground continuity first.

Wide circuit: 1 → 2 → 3 → 4 → 5 → 1; union 16/59 (27.1%) static spawn points; weighted travel proxy 3852. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Wraith: Lv48, HP 2350, EXP 122, PDEF 30. 

## 10. Dangerous Valley
Community: 119,020EXP/hr; 62,351 mesos/hr; Lv 47–53; 5 players · 9 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010004101) · 34 datamined points; dataset cap 16 (occupancy proxy cap 16). Species: Fire Boar ×21, Copper Drake ×13.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1438, 1695) | lower | 3 | 3 | 6 | 2.82 | Fire Boar ×3, Copper Drake ×3 |
| 2 | (1010, 1237) | middle | 2 | 3 | 5 | 2.35 | Fire Boar ×3, Copper Drake ×2 |
| 3 | (888, 642) | upper | 2 | 2 | 4 | 1.88 | Fire Boar ×3, Copper Drake ×1 |
| 4 | (659, 1250) | middle | 2 | 2 | 4 | 1.88 | Fire Boar ×2, Copper Drake ×2 |
| 5 | (949, 1695) | lower | 1 | 3 | 4 | 1.88 | Fire Boar ×2, Copper Drake ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1438, 1695) ↔ (1337, 1695), 101px horizontal / 0px vertical, 8 unique points (Fire Boar ×3, Copper Drake ×5). Verify ground continuity first.

Wide circuit: 1 → 2 → 3 → 4 → 5 → 1; union 19/34 (55.9%) static spawn points; weighted travel proxy 7876. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Copper Drake: Lv45, HP 2379, EXP 107, PDEF 15; Fire Boar: Lv32, HP 842, EXP 60, PDEF 10. 

## 11. Monkey Swamp I
Community: 118,255EXP/hr; 60,575 mesos/hr; Lv 47–53; 12 players · 8.5 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010003095) · 31 datamined points; dataset cap 22 (occupancy proxy cap 22). Species: Jr. Necki ×3, Lupin ×28.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1474, 623) | upper | 1 | 2 | 3 | 2.13 | Lupin ×3 |
| 2 | (930, 678) | upper | 2 | 1 | 3 | 2.13 | Lupin ×3 |
| 3 | (1122, 940) | upper | 1 | 2 | 3 | 2.13 | Lupin ×3 |
| 4 | (755, 1316) | middle | 2 | 1 | 3 | 2.13 | Lupin ×3 |
| 5 | (1737, 1373) | lower | 2 | 1 | 3 | 2.13 | Lupin ×3 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1474, 623) ↔ (1335, 649), 139px horizontal / 26px vertical, 5 unique points (Lupin ×5). Verify ground continuity first.

Wide circuit: 1 → 2 → 3 → 4 → 5 → 1; union 14/31 (45.2%) static spawn points; weighted travel proxy 6848. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Lupin: Lv37, HP 1336, EXP 75, PDEF 5; Jr. Necki: Lv21, HP 272, EXP 39, PDEF 15. 

## 12. The Burnt Land II
Community: 112,682EXP/hr; 71,116 mesos/hr; Lv 47–53; 3 players · 4.5 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010004112) · 31 datamined points; dataset cap 15 (occupancy proxy cap 15). Species: Dark Axe Stump ×12, Fire Boar ×19.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1768, 794) | upper | 3 | 3 | 6 | 2.90 | Dark Axe Stump ×1, Fire Boar ×5 |
| 2 | (2248, 1396) | lower | 3 | 3 | 6 | 2.90 | Dark Axe Stump ×2, Fire Boar ×4 |
| 3 | (551, 1516) | lower | 3 | 3 | 6 | 2.90 | Dark Axe Stump ×2, Fire Boar ×4 |
| 4 | (907, 1516) | lower | 3 | 2 | 5 | 2.42 | Dark Axe Stump ×1, Fire Boar ×4 |
| 5 | (1757, 1396) | lower | 2 | 3 | 5 | 2.42 | Dark Axe Stump ×2, Fire Boar ×3 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (2248, 1396) ↔ (2148, 1396), 100px horizontal / 0px vertical, 8 unique points (Dark Axe Stump ×3, Fire Boar ×5). Verify ground continuity first.

Wide circuit: 1 → 2 → 3 → 4 → 5 → 1; union 23/31 (74.2%) static spawn points; weighted travel proxy 7726. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Fire Boar: Lv32, HP 842, EXP 60, PDEF 10; Dark Axe Stump: Lv23, HP 547, EXP 43, PDEF 30. 

## 13. The Burnt Land V
Community: 111,500EXP/hr; 60,925 mesos/hr; Lv 47–53; 10 players · 20 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010004115) · 48 datamined points; dataset cap 17 (occupancy proxy cap 17). Species: Dark Axe Stump ×10, Fire Boar ×26, Lupin ×12.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1924, 794) | middle | 3 | 4 | 7 | 2.48 | Dark Axe Stump ×2, Fire Boar ×5 |
| 2 | (1230, 1516) | lower | 3 | 4 | 7 | 2.48 | Dark Axe Stump ×2, Fire Boar ×5 |
| 3 | (806, 1516) | lower | 3 | 4 | 7 | 2.48 | Dark Axe Stump ×1, Fire Boar ×4, Lupin ×2 |
| 4 | (441, 1042) | middle | 3 | 3 | 6 | 2.13 | Dark Axe Stump ×1, Fire Boar ×4, Lupin ×1 |
| 5 | (2120, 1396) | lower | 3 | 3 | 6 | 2.13 | Dark Axe Stump ×1, Fire Boar ×3, Lupin ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1230, 1516) ↔ (1072, 1516), 158px horizontal / 0px vertical, 10 unique points (Dark Axe Stump ×2, Fire Boar ×6, Lupin ×2). Verify ground continuity first.

Wide circuit: 1 → 4 → 3 → 2 → 5 → 1; union 30/48 (62.5%) static spawn points; weighted travel proxy 7690. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Fire Boar: Lv32, HP 842, EXP 60, PDEF 10; Dark Axe Stump: Lv23, HP 547, EXP 43, PDEF 30; Lupin: Lv37, HP 1336, EXP 75, PDEF 5. 

## 14. Line 2 Area 2
Community: 110,146EXP/hr; 53,539 mesos/hr; Lv 47–53; 3 players · 1.5 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010003067) · 107 datamined points; dataset cap 17 (occupancy proxy cap 17). Species: Jr. Necki ×18, Jr. Wraith ×32, Wraith ×57.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (2462, 1065) | lower | 4 | 4 | 8 | 1.27 | Jr. Necki ×2, Jr. Wraith ×3, Wraith ×3 |
| 2 | (1976, 1065) | lower | 4 | 4 | 8 | 1.27 | Jr. Necki ×3, Jr. Wraith ×3, Wraith ×2 |
| 3 | (3045, 1190) | lower | 3 | 4 | 7 | 1.11 | Jr. Wraith ×5, Wraith ×2 |
| 4 | (1021, 1065) | lower | 4 | 3 | 7 | 1.11 | Jr. Necki ×2, Jr. Wraith ×3, Wraith ×2 |
| 5 | (1560, 1065) | lower | 4 | 3 | 7 | 1.11 | Jr. Necki ×2, Jr. Wraith ×3, Wraith ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1924, 1065) ↔ (1781, 1065), 143px horizontal / 0px vertical, 11 unique points (Jr. Necki ×3, Jr. Wraith ×4, Wraith ×4). Verify ground continuity first.

Wide circuit: 1 → 2 → 4 → 5 → 3 → 1; union 27/107 (25.2%) static spawn points; weighted travel proxy 4798. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Wraith: Lv48, HP 2350, EXP 122, PDEF 30; Jr. Wraith: Lv34, HP 982, EXP 66, PDEF 30; Jr. Necki: Lv21, HP 272, EXP 39, PDEF 15. 

## 15. Golem's Temple I
Community: 107,852EXP/hr; mesos/hr not known; Lv 47–53; 3 players · 1.8 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010001103) · 20 datamined points; dataset cap 9 (occupancy proxy cap 9). Species: Blue Mushroom ×7, Fairy 4 ×1, Lupin ×3, Stone Golem ×9.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1196, 943) | lower | 3 | 2 | 5 | 2.25 | Blue Mushroom ×1, Lupin ×2, Stone Golem ×2 |
| 2 | (1198, 688) | middle | 4 | 1 | 5 | 2.25 | Blue Mushroom ×2, Fairy 4 ×1, Lupin ×1, Stone Golem ×1 |
| 3 | (844, 943) | lower | 1 | 2 | 3 | 1.35 | Blue Mushroom ×2, Stone Golem ×1 |
| 4 | (435, 943) | lower | 0 | 3 | 3 | 1.35 | Blue Mushroom ×1, Lupin ×1, Stone Golem ×1 |
| 5 | (1575, 943) | lower | 3 | 0 | 3 | 1.35 | Blue Mushroom ×1, Lupin ×1, Stone Golem ×1 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1196, 943) ↔ (1328, 943), 132px horizontal / 0px vertical, 7 unique points (Blue Mushroom ×1, Lupin ×2, Stone Golem ×4). Verify ground continuity first.

Wide circuit: 1 → 2 → 5 → 3 → 4 → 1; union 13/20 (65.0%) static spawn points; weighted travel proxy 3810. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Stone Golem: Lv56, HP 5134, EXP 175, PDEF 25; Blue Mushroom: Lv19, HP 342, EXP 35, PDEF 10; Lupin: Lv37, HP 1336, EXP 75, PDEF 5; Fairy 4: Lv29, HP 593, EXP 54, PDEF 0. Higher-level monsters: validate accuracy and time to kill before ranking. High HP targets may require several casts; density alone overstates performance. 

## 16. Monkey Swamp II
Community: 100,900EXP/hr; 68,211 mesos/hr; Lv 47–53 includes 1 new player; 5 players · 3.8 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010003096) · 26 datamined points; dataset cap 18 (occupancy proxy cap 18). Species: Jr. Necki ×3, Lupin ×10, Zombie Lupin ×13.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (506, 646) | upper | 2 | 2 | 4 | 2.77 | Lupin ×2, Zombie Lupin ×2 |
| 2 | (1046, 685) | upper | 2 | 2 | 4 | 2.77 | Lupin ×2, Zombie Lupin ×2 |
| 3 | (735, 996) | upper | 2 | 2 | 4 | 2.77 | Lupin ×2, Zombie Lupin ×2 |
| 4 | (1102, 1296) | middle | 1 | 2 | 3 | 2.08 | Zombie Lupin ×3 |
| 5 | (1095, 971) | upper | 1 | 2 | 3 | 2.08 | Lupin ×1, Zombie Lupin ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (516, 646) ↔ (703, 644), 187px horizontal / 2px vertical, 6 unique points (Lupin ×2, Zombie Lupin ×4). Verify ground continuity first.

Wide circuit: 1 → 2 → 5 → 4 → 3 → 1; union 16/26 (61.5%) static spawn points; weighted travel proxy 5092. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Lupin: Lv37, HP 1336, EXP 75, PDEF 5; Zombie Lupin: Lv41, HP 1774, EXP 89, PDEF 5; Jr. Necki: Lv21, HP 272, EXP 39, PDEF 15. 

## 17. Another Path
Community: 100,520EXP/hr; 50,901 mesos/hr; Lv 47–53; 7 players · 5.5 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010005100) · 23 datamined points; dataset cap 24 (occupancy proxy cap 23). Species: Cold Eye ×23.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (691, 1592) | middle | 2 | 2 | 4 | 4.00 | Cold Eye ×4 |
| 2 | (800, 1057) | upper | 1 | 2 | 3 | 3.00 | Cold Eye ×3 |
| 3 | (1160, 1109) | upper | 2 | 1 | 3 | 3.00 | Cold Eye ×3 |
| 4 | (965, 579) | upper | 1 | 1 | 2 | 2.00 | Cold Eye ×2 |
| 5 | (256, 1536) | middle | 0 | 2 | 2 | 2.00 | Cold Eye ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (691, 1592) ↔ (792, 1600), 101px horizontal / 8px vertical, 5 unique points (Cold Eye ×5). Verify ground continuity first.

Wide circuit: 1 → 2 → 4 → 3 → 5 → 1; union 12/23 (52.2%) static spawn points; weighted travel proxy 7886. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Cold Eye: Lv40, HP 1894, EXP 85, PDEF 10. 

## 18. The Entrance of Golem's Temple
Community: 96,407EXP/hr; 49,570 mesos/hr; Lv 47–53; 3 players · 5 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010001102) · 24 datamined points; dataset cap 10 (occupancy proxy cap 10). Species: Blue Mushroom ×12, Fairy 4 ×3, Stone Golem ×9.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (988, 1012) | lower | 3 | 3 | 6 | 2.50 | Blue Mushroom ×2, Fairy 4 ×1, Stone Golem ×3 |
| 2 | (937, 824) | middle | 3 | 2 | 5 | 2.08 | Blue Mushroom ×2, Fairy 4 ×1, Stone Golem ×2 |
| 3 | (528, 1102) | lower | 2 | 2 | 4 | 1.67 | Blue Mushroom ×1, Fairy 4 ×1, Stone Golem ×2 |
| 4 | (536, 731) | upper | 0 | 2 | 2 | 0.83 | Blue Mushroom ×1, Stone Golem ×1 |
| 5 | (1344, 1012) | lower | 2 | 0 | 2 | 0.83 | Blue Mushroom ×1, Stone Golem ×1 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (988, 1012) ↔ (881, 1012), 107px horizontal / 0px vertical, 8 unique points (Blue Mushroom ×4, Fairy 4 ×1, Stone Golem ×3). Verify ground continuity first.

Wide circuit: 1 → 2 → 4 → 3 → 5 → 1; union 17/24 (70.8%) static spawn points; weighted travel proxy 3858. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Stone Golem: Lv56, HP 5134, EXP 175, PDEF 25; Blue Mushroom: Lv19, HP 342, EXP 35, PDEF 10; Fairy 4: Lv29, HP 593, EXP 54, PDEF 0. Higher-level monsters: validate accuracy and time to kill before ranking. High HP targets may require several casts; density alone overstates performance. 

## 19. The Cave of Evil Eye II
Community: 95,355EXP/hr; 71,172 mesos/hr; Lv 47–53; 3 players · 8.3 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010005072) · 38 datamined points; dataset cap 11 (occupancy proxy cap 11). Species: Evil Eye ×36, Jr. Boogie 2 ×2.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (818, 1346) | middle | 2 | 3 | 5 | 1.45 | Evil Eye ×5 |
| 2 | (822, 1680) | middle | 2 | 3 | 5 | 1.45 | Evil Eye ×5 |
| 3 | (841, 2005) | lower | 2 | 3 | 5 | 1.45 | Evil Eye ×5 |
| 4 | (767, 2317) | lower | 2 | 3 | 5 | 1.45 | Evil Eye ×5 |
| 5 | (1032, 1045) | upper | 4 | 1 | 5 | 1.45 | Evil Eye ×4, Jr. Boogie 2 ×1 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (822, 1680) ↔ (720, 1679), 102px horizontal / 1px vertical, 6 unique points (Evil Eye ×6). Verify ground continuity first.

Wide circuit: 1 → 2 → 4 → 3 → 5 → 1; union 25/38 (65.8%) static spawn points; weighted travel proxy 8170. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Evil Eye: Lv27, HP 606, EXP 50, PDEF 10; Jr. Boogie 2: Lv35, HP 1395, EXP 69, PDEF 50. 

## 20. The Forest of Evil
Community: 155,805EXP/hr; mesos/hr not known; Lv 45–55 wider range; 3 players · 1.5 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010002025) · 26 datamined points; dataset cap 19 (occupancy proxy cap 19). Species: Zombie Lupin ×11, Malady ×15.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (852, 2144) | lower | 3 | 2 | 5 | 3.65 | Zombie Lupin ×3, Malady ×2 |
| 2 | (1306, 2144) | lower | 3 | 2 | 5 | 3.65 | Zombie Lupin ×3, Malady ×2 |
| 3 | (753, 1424) | middle | 2 | 1 | 3 | 2.19 | Zombie Lupin ×1, Malady ×2 |
| 4 | (402, 2144) | lower | 1 | 2 | 3 | 2.19 | Zombie Lupin ×1, Malady ×2 |
| 5 | (1240, 824) | upper | 1 | 1 | 2 | 1.46 | Malady ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1263, 2144) ↔ (1112, 2144), 151px horizontal / 0px vertical, 7 unique points (Zombie Lupin ×4, Malady ×3). Verify ground continuity first.

Wide circuit: 1 → 2 → 5 → 3 → 4 → 1; union 14/26 (53.8%) static spawn points; weighted travel proxy 9728. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Malady: Lv55, HP 2998, EXP 167, PDEF 5; Zombie Lupin: Lv41, HP 1774, EXP 89, PDEF 5. Higher-level monsters: validate accuracy and time to kill before ranking. High HP targets may require several casts; density alone overstates performance. 

## 21. Golem's Temple II
Community: 132,820EXP/hr; 61,906 mesos/hr; Lv 45–55 wider range; 5 players · 3.5 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010001104) · 15 datamined points; dataset cap 9 (occupancy proxy cap 9). Species: Blue Mushroom ×4, Fairy 4 ×1, Lupin ×3, Stone Golem ×7.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1020, 968) | lower | 3 | 2 | 5 | 3.00 | Blue Mushroom ×1, Fairy 4 ×1, Lupin ×1, Stone Golem ×2 |
| 2 | (611, 968) | lower | 1 | 3 | 4 | 2.40 | Blue Mushroom ×1, Fairy 4 ×1, Lupin ×1, Stone Golem ×1 |
| 3 | (928, 591) | upper | 1 | 1 | 2 | 1.20 | Lupin ×1, Stone Golem ×1 |
| 4 | (857, 784) | middle | 1 | 1 | 2 | 1.20 | Stone Golem ×2 |
| 5 | (1377, 968) | lower | 1 | 0 | 1 | 0.60 | Blue Mushroom ×1 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (721, 968) ↔ (823, 968), 102px horizontal / 0px vertical, 6 unique points (Blue Mushroom ×2, Fairy 4 ×1, Lupin ×1, Stone Golem ×2). Verify ground continuity first.

Wide circuit: 1 → 2 → 4 → 3 → 5 → 1; union 11/15 (73.3%) static spawn points; weighted travel proxy 3794. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Stone Golem: Lv56, HP 5134, EXP 175, PDEF 25; Blue Mushroom: Lv19, HP 342, EXP 35, PDEF 10; Lupin: Lv37, HP 1336, EXP 75, PDEF 5; Fairy 4: Lv29, HP 593, EXP 54, PDEF 0. Higher-level monsters: validate accuracy and time to kill before ranking. High HP targets may require several casts; density alone overstates performance. 

## 22. A Look-Out Shed Around the Beach
Community: 111,458EXP/hr; 59,023 mesos/hr; Lv 45–55 wider range; 3 players · 2.3 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010007010) · 63 datamined points; dataset cap 24 (occupancy proxy cap 24). Species: Lupin ×27, Lorang ×36.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1608, 897) | middle | 3 | 3 | 6 | 2.29 | Lupin ×3, Lorang ×3 |
| 2 | (737, 1432) | lower | 3 | 3 | 6 | 2.29 | Lupin ×3, Lorang ×3 |
| 3 | (1991, 897) | middle | 3 | 2 | 5 | 1.90 | Lupin ×1, Lorang ×4 |
| 4 | (1036, 957) | middle | 3 | 2 | 5 | 1.90 | Lupin ×1, Lorang ×4 |
| 5 | (3175, 957) | middle | 2 | 2 | 4 | 1.52 | Lupin ×1, Lorang ×3 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (2041, 897) ↔ (2210, 897), 169px horizontal / 0px vertical, 8 unique points (Lupin ×3, Lorang ×5). Verify ground continuity first.

Wide circuit: 1 → 2 → 4 → 5 → 3 → 1; union 22/63 (34.9%) static spawn points; weighted travel proxy 8086. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Lupin: Lv37, HP 1336, EXP 75, PDEF 5; Lorang: Lv38, HP 1714, EXP 78, PDEF 10. 

## 23. The Burnt Land
Community: 109,701EXP/hr; 54,734 mesos/hr; Lv 45–55 wider range; 3 players · 2.3 hours of farming.
Unresolved unsuffixed label. No coordinate or route assignment; compare I–V entries separately, avoid duplicate attribution.

## 24. Golem's Temple III
Community: 108,132EXP/hr; 72,168 mesos/hr; Lv 45–55 wider range; 5 players · 3.3 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010001105) · 23 datamined points; dataset cap 10 (occupancy proxy cap 10). Species: Blue Mushroom ×5, Fairy 4 ×1, Lupin ×7, Stone Golem ×10.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1289, 862) | lower | 4 | 2 | 6 | 2.61 | Blue Mushroom ×1, Fairy 4 ×1, Lupin ×2, Stone Golem ×2 |
| 2 | (1690, 932) | lower | 4 | 0 | 4 | 1.74 | Blue Mushroom ×1, Lupin ×1, Stone Golem ×2 |
| 3 | (875, 862) | lower | 1 | 2 | 3 | 1.30 | Fairy 4 ×1, Lupin ×2 |
| 4 | (1261, 679) | middle | 1 | 2 | 3 | 1.30 | Lupin ×1, Stone Golem ×2 |
| 5 | (497, 952) | lower | 0 | 3 | 3 | 1.30 | Blue Mushroom ×1, Stone Golem ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1289, 862) ↔ (1181, 862), 108px horizontal / 0px vertical, 8 unique points (Blue Mushroom ×1, Fairy 4 ×1, Lupin ×2, Stone Golem ×4). Verify ground continuity first.

Wide circuit: 1 → 2 → 5 → 3 → 4 → 1; union 14/23 (60.9%) static spawn points; weighted travel proxy 4024. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Stone Golem: Lv56, HP 5134, EXP 175, PDEF 25; Blue Mushroom: Lv19, HP 342, EXP 35, PDEF 10; Lupin: Lv37, HP 1336, EXP 75, PDEF 5; Fairy 4: Lv29, HP 593, EXP 54, PDEF 0. Higher-level monsters: validate accuracy and time to kill before ranking. High HP targets may require several casts; density alone overstates performance. 

## 25. Line 1 Area 3
Community: 106,038EXP/hr; mesos/hr not known; Lv 45–55 wider range; 3 players · 2 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010003064) · 97 datamined points; dataset cap 18 (occupancy proxy cap 18). Species: Stirge ×18, Jr. Wraith ×31, Wraith ×48.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (2270, 1065) | lower | 4 | 4 | 8 | 1.48 | Stirge ×2, Jr. Wraith ×3, Wraith ×3 |
| 2 | (2798, 1065) | lower | 5 | 3 | 8 | 1.48 | Stirge ×3, Jr. Wraith ×3, Wraith ×2 |
| 3 | (1044, 1065) | lower | 4 | 3 | 7 | 1.30 | Stirge ×1, Jr. Wraith ×4, Wraith ×2 |
| 4 | (2972, 700) | upper | 4 | 3 | 7 | 1.30 | Jr. Wraith ×3, Wraith ×4 |
| 5 | (1585, 1065) | lower | 4 | 3 | 7 | 1.30 | Stirge ×2, Jr. Wraith ×3, Wraith ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (2593, 1065) ↔ (2693, 1065), 100px horizontal / 0px vertical, 10 unique points (Stirge ×3, Jr. Wraith ×3, Wraith ×4). Verify ground continuity first.

Wide circuit: 1 → 2 → 4 → 3 → 5 → 1; union 28/97 (28.9%) static spawn points; weighted travel proxy 6046. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Wraith: Lv48, HP 2350, EXP 122, PDEF 30; Jr. Wraith: Lv34, HP 982, EXP 66, PDEF 30; Stirge: Lv20, HP 296, EXP 37, PDEF 5. 

## 26. The Burnt Land I
Community: 104,724EXP/hr; 49,425 mesos/hr; Lv 45–55 wider range; 3 players · 4.8 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010004111) · 25 datamined points; dataset cap 18 (occupancy proxy cap 18). Species: Dark Axe Stump ×7, Fire Boar ×18.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (2039, 1516) | lower | 2 | 3 | 5 | 3.60 | Fire Boar ×5 |
| 2 | (1115, 1516) | lower | 3 | 2 | 5 | 3.60 | Dark Axe Stump ×1, Fire Boar ×4 |
| 3 | (1515, 1516) | lower | 2 | 2 | 4 | 2.88 | Dark Axe Stump ×1, Fire Boar ×3 |
| 4 | (947, 949) | middle | 1 | 2 | 3 | 2.16 | Dark Axe Stump ×2, Fire Boar ×1 |
| 5 | (2391, 1516) | lower | 3 | 0 | 3 | 2.16 | Dark Axe Stump ×1, Fire Boar ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (2039, 1516) ↔ (1907, 1516), 132px horizontal / 0px vertical, 7 unique points (Dark Axe Stump ×2, Fire Boar ×5). Verify ground continuity first.

Wide circuit: 1 → 2 → 4 → 3 → 5 → 1; union 15/25 (60.0%) static spawn points; weighted travel proxy 6290. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Fire Boar: Lv32, HP 842, EXP 60, PDEF 10; Dark Axe Stump: Lv23, HP 547, EXP 43, PDEF 30. 

## 27. West Rocky Mountain IV
Community: 103,009EXP/hr; 71,116 mesos/hr; Lv 45–55 wider range; 3 players · 4 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010004023) · 33 datamined points; dataset cap 18 (occupancy proxy cap 18). Species: Axe Stump ×1, Dark Axe Stump ×14, Wild Boar ×15, Lupin ×3.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (937, 655) | upper | 2 | 5 | 7 | 3.82 | Dark Axe Stump ×2, Wild Boar ×4, Lupin ×1 |
| 2 | (1293, 709) | upper | 3 | 3 | 6 | 3.27 | Dark Axe Stump ×3, Wild Boar ×3 |
| 3 | (722, 1283) | lower | 4 | 2 | 6 | 3.27 | Dark Axe Stump ×3, Wild Boar ×3 |
| 4 | (498, 610) | upper | 2 | 3 | 5 | 2.73 | Dark Axe Stump ×2, Wild Boar ×2, Lupin ×1 |
| 5 | (1078, 1286) | lower | 2 | 2 | 4 | 2.18 | Dark Axe Stump ×1, Wild Boar ×3 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (969, 662) ↔ (867, 655), 102px horizontal / 7px vertical, 9 unique points (Dark Axe Stump ×3, Wild Boar ×5, Lupin ×1). Verify ground continuity first.

Wide circuit: 1 → 2 → 5 → 3 → 4 → 1; union 22/33 (66.7%) static spawn points; weighted travel proxy 5646. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Wild Boar: Lv25, HP 510, EXP 46, PDEF 20; Dark Axe Stump: Lv23, HP 547, EXP 43, PDEF 30; Axe Stump: Lv17, HP 371, EXP 32, PDEF 30; Lupin: Lv37, HP 1336, EXP 75, PDEF 5. 

## 28. East Rocky Mountain VII
Community: 101,479EXP/hr; 49,225 mesos/hr; Lv 45–55 wider range; 4 players · 2 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010004056) · 57 datamined points; dataset cap 15 (occupancy proxy cap 15). Species: Dark Axe Stump ×15, Fire Boar ×20, Copper Drake ×22.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (611, 1136) | middle | 3 | 3 | 6 | 1.58 | Dark Axe Stump ×1, Fire Boar ×3, Copper Drake ×2 |
| 2 | (1448, 410) | upper | 3 | 3 | 6 | 1.58 | Dark Axe Stump ×2, Fire Boar ×2, Copper Drake ×2 |
| 3 | (661, 811) | upper | 3 | 3 | 6 | 1.58 | Dark Axe Stump ×2, Fire Boar ×2, Copper Drake ×2 |
| 4 | (1247, 1131) | middle | 3 | 3 | 6 | 1.58 | Dark Axe Stump ×2, Fire Boar ×2, Copper Drake ×2 |
| 5 | (1610, 1121) | middle | 3 | 3 | 6 | 1.58 | Dark Axe Stump ×1, Fire Boar ×2, Copper Drake ×3 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1469, 1136) ↔ (1366, 1136), 103px horizontal / 0px vertical, 8 unique points (Dark Axe Stump ×2, Fire Boar ×2, Copper Drake ×4). Verify ground continuity first.

Wide circuit: 1 → 3 → 2 → 5 → 4 → 1; union 26/57 (45.6%) static spawn points; weighted travel proxy 6354. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Fire Boar: Lv32, HP 842, EXP 60, PDEF 10; Copper Drake: Lv45, HP 2379, EXP 107, PDEF 15; Dark Axe Stump: Lv23, HP 547, EXP 43, PDEF 30. 

## 29. Land of Wild Boar
Community: 98,763EXP/hr; 57,068 mesos/hr; Lv 45–55 wider range; 4 players · 6.8 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010004041) · 35 datamined points; dataset cap 17 (occupancy proxy cap 17). Species: Dark Axe Stump ×7, Wild Boar ×22, Jr. Boogie 1 ×3, Jr. Boogie 2 ×3.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1580, 770) | upper | 3 | 4 | 7 | 3.40 | Dark Axe Stump ×2, Wild Boar ×3, Jr. Boogie 1 ×1, Jr. Boogie 2 ×1 |
| 2 | (953, 1280) | lower | 3 | 3 | 6 | 2.91 | Dark Axe Stump ×1, Wild Boar ×5 |
| 3 | (1415, 1130) | middle | 3 | 3 | 6 | 2.91 | Dark Axe Stump ×2, Wild Boar ×3, Jr. Boogie 2 ×1 |
| 4 | (1774, 1130) | middle | 3 | 3 | 6 | 2.91 | Dark Axe Stump ×1, Wild Boar ×3, Jr. Boogie 1 ×1, Jr. Boogie 2 ×1 |
| 5 | (1533, 1340) | lower | 3 | 2 | 5 | 2.43 | Dark Axe Stump ×2, Wild Boar ×3 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1580, 770) ↔ (1471, 770), 109px horizontal / 0px vertical, 9 unique points (Dark Axe Stump ×2, Wild Boar ×5, Jr. Boogie 1 ×1, Jr. Boogie 2 ×1). Verify ground continuity first.

Wide circuit: 1 → 3 → 2 → 5 → 4 → 1; union 26/35 (74.3%) static spawn points; weighted travel proxy 5062. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Wild Boar: Lv25, HP 510, EXP 46, PDEF 20; Dark Axe Stump: Lv23, HP 547, EXP 43, PDEF 30; Jr. Boogie 2: Lv35, HP 1395, EXP 69, PDEF 50; Jr. Boogie 1: Lv35, HP 1395, EXP 69, PDEF 50. 

## 30. East Rocky Mountain VI
Community: 94,865EXP/hr; 65,385 mesos/hr; Lv 45–55 wider range; 3 players · 3.5 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010004055) · 37 datamined points; dataset cap 13 (occupancy proxy cap 13). Species: Dark Stump ×4, Axe Stump ×3, Dark Axe Stump ×17, Fire Boar ×10, Lupin ×3.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1218, 495) | upper | 3 | 5 | 8 | 2.81 | Dark Stump ×1, Dark Axe Stump ×5, Fire Boar ×2 |
| 2 | (678, 494) | upper | 3 | 4 | 7 | 2.46 | Dark Axe Stump ×4, Fire Boar ×3 |
| 3 | (1573, 1115) | lower | 4 | 3 | 7 | 2.46 | Dark Axe Stump ×4, Fire Boar ×3 |
| 4 | (1029, 1106) | lower | 3 | 3 | 6 | 2.11 | Axe Stump ×1, Dark Axe Stump ×1, Fire Boar ×3, Lupin ×1 |
| 5 | (1569, 423) | upper | 3 | 3 | 6 | 2.11 | Dark Stump ×1, Dark Axe Stump ×4, Fire Boar ×1 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1218, 495) ↔ (1037, 495), 181px horizontal / 0px vertical, 12 unique points (Dark Stump ×1, Axe Stump ×1, Dark Axe Stump ×6, Fire Boar ×4). Verify ground continuity first.

Wide circuit: 1 → 2 → 4 → 3 → 5 → 1; union 26/37 (70.3%) static spawn points; weighted travel proxy 5948. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Fire Boar: Lv32, HP 842, EXP 60, PDEF 10; Dark Axe Stump: Lv23, HP 547, EXP 43, PDEF 30; Axe Stump: Lv17, HP 371, EXP 32, PDEF 30; Dark Stump: Lv11, HP 236, EXP 21, PDEF 30; Lupin: Lv37, HP 1336, EXP 75, PDEF 5. 

## 31. The Burnt Land IV
Community: 93,379EXP/hr; 65,754 mesos/hr; Lv 45–55 wider range; 7 players · 16 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010004114) · 45 datamined points; dataset cap 15 (occupancy proxy cap 15). Species: Dark Axe Stump ×10, Fire Boar ×21, Lupin ×14.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (508, 1516) | lower | 5 | 3 | 8 | 2.67 | Dark Axe Stump ×1, Fire Boar ×3, Lupin ×4 |
| 2 | (1743, 965) | middle | 4 | 3 | 7 | 2.33 | Dark Axe Stump ×2, Fire Boar ×4, Lupin ×1 |
| 3 | (1211, 966) | middle | 4 | 3 | 7 | 2.33 | Dark Axe Stump ×2, Fire Boar ×4, Lupin ×1 |
| 4 | (1998, 1516) | lower | 3 | 4 | 7 | 2.33 | Dark Axe Stump ×2, Fire Boar ×4, Lupin ×1 |
| 5 | (855, 957) | middle | 3 | 4 | 7 | 2.33 | Dark Axe Stump ×2, Fire Boar ×2, Lupin ×3 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1271, 966) ↔ (1124, 966), 147px horizontal / 0px vertical, 10 unique points (Dark Axe Stump ×3, Fire Boar ×5, Lupin ×2). Verify ground continuity first.

Wide circuit: 1 → 4 → 2 → 3 → 5 → 1; union 30/45 (66.7%) static spawn points; weighted travel proxy 6340. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Fire Boar: Lv32, HP 842, EXP 60, PDEF 10; Dark Axe Stump: Lv23, HP 547, EXP 43, PDEF 30; Lupin: Lv37, HP 1336, EXP 75, PDEF 5. 

## 32. The Burnt Land III
Community: 83,923EXP/hr; 43,576 mesos/hr; Lv 45–55 wider range; 3 players · 17 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010004113) · 37 datamined points; dataset cap 15 (occupancy proxy cap 15). Species: Dark Axe Stump ×13, Fire Boar ×24.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (823, 957) | middle | 3 | 3 | 6 | 2.43 | Dark Axe Stump ×2, Fire Boar ×4 |
| 2 | (525, 1516) | lower | 3 | 3 | 6 | 2.43 | Dark Axe Stump ×2, Fire Boar ×4 |
| 3 | (2000, 1516) | lower | 3 | 3 | 6 | 2.43 | Dark Axe Stump ×2, Fire Boar ×4 |
| 4 | (1954, 842) | upper | 2 | 3 | 5 | 2.03 | Dark Axe Stump ×1, Fire Boar ×4 |
| 5 | (1249, 911) | middle | 2 | 3 | 5 | 2.03 | Dark Axe Stump ×2, Fire Boar ×3 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (2000, 1516) ↔ (1897, 1516), 103px horizontal / 0px vertical, 8 unique points (Dark Axe Stump ×3, Fire Boar ×5). Verify ground continuity first.

Wide circuit: 1 → 2 → 3 → 4 → 5 → 1; union 26/37 (70.3%) static spawn points; weighted travel proxy 6994. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Fire Boar: Lv32, HP 842, EXP 60, PDEF 10; Dark Axe Stump: Lv23, HP 547, EXP 43, PDEF 30. 

## 33. Line 1 Area 2
Community: 72,315EXP/hr; 22,563 mesos/hr; Lv 45–55 wider range; 4 players · 5.3 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010003063) · 90 datamined points; dataset cap 18 (occupancy proxy cap 18). Species: Stirge ×21, Jr. Wraith ×69.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (2715, 700) | upper | 4 | 3 | 7 | 1.40 | Stirge ×1, Jr. Wraith ×6 |
| 2 | (3068, 700) | upper | 4 | 3 | 7 | 1.40 | Stirge ×2, Jr. Wraith ×5 |
| 3 | (2170, 760) | upper | 3 | 4 | 7 | 1.40 | Stirge ×2, Jr. Wraith ×5 |
| 4 | (1304, 880) | middle | 4 | 3 | 7 | 1.40 | Stirge ×2, Jr. Wraith ×5 |
| 5 | (3034, 1190) | lower | 3 | 3 | 6 | 1.20 | Jr. Wraith ×6 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1334, 880) ↔ (1194, 880), 140px horizontal / 0px vertical, 11 unique points (Stirge ×2, Jr. Wraith ×9). Verify ground continuity first.

Wide circuit: 1 → 2 → 5 → 4 → 3 → 1; union 28/90 (31.1%) static spawn points; weighted travel proxy 6468. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Jr. Wraith: Lv34, HP 982, EXP 66, PDEF 30; Stirge: Lv20, HP 296, EXP 37, PDEF 5. 

## 34. Downstairs at the Forest
Community: 60,207EXP/hr; 59,764 mesos/hr; Lv 45–55 wider range includes 1 new player; 3 players · 1.8 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010002027) · 39 datamined points; dataset cap 17 (occupancy proxy cap 17). Species: Slime ×7, Green Mushroom ×12, Horny Mushroom ×17, Lupin ×3.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (410, 1670) | lower | 3 | 3 | 6 | 2.62 | Slime ×1, Green Mushroom ×2, Horny Mushroom ×3 |
| 2 | (747, 2030) | lower | 3 | 3 | 6 | 2.62 | Slime ×1, Green Mushroom ×2, Horny Mushroom ×2, Lupin ×1 |
| 3 | (518, 1250) | upper | 3 | 3 | 6 | 2.62 | Slime ×1, Green Mushroom ×3, Horny Mushroom ×2 |
| 4 | (308, 2030) | lower | 2 | 3 | 5 | 2.18 | Slime ×1, Green Mushroom ×1, Horny Mushroom ×3 |
| 5 | (842, 890) | upper | 2 | 2 | 4 | 1.74 | Slime ×1, Horny Mushroom ×3 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (883, 2030) ↔ (990, 2030), 107px horizontal / 0px vertical, 8 unique points (Slime ×1, Green Mushroom ×3, Horny Mushroom ×3, Lupin ×1). Verify ground continuity first.

Wide circuit: 1 → 3 → 5 → 2 → 4 → 1; union 25/39 (64.1%) static spawn points; weighted travel proxy 7908. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Horny Mushroom: Lv22, HP 403, EXP 41, PDEF 10; Slime: Lv6, HP 115, EXP 12, PDEF 10; Green Mushroom: Lv14, HP 233, EXP 26, PDEF 0; Lupin: Lv37, HP 1336, EXP 75, PDEF 5. 

## 35. The Cave of Evil Eye III
Community: 111,646EXP/hr; 94,598 mesos/hr; Lv 45–55 wider range; 2 players · 4 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010005073) · 40 datamined points; dataset cap 10 (occupancy proxy cap 10). Species: Evil Eye ×38, Jr. Boogie 2 ×2.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (927, 2313) | lower | 4 | 2 | 6 | 1.50 | Evil Eye ×5, Jr. Boogie 2 ×1 |
| 2 | (760, 832) | upper | 2 | 3 | 5 | 1.25 | Evil Eye ×5 |
| 3 | (826, 1298) | upper | 3 | 2 | 5 | 1.25 | Evil Eye ×5 |
| 4 | (864, 1739) | middle | 3 | 2 | 5 | 1.25 | Evil Eye ×5 |
| 5 | (736, 1983) | lower | 2 | 3 | 5 | 1.25 | Evil Eye ×5 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (729, 2319) ↔ (623, 2319), 106px horizontal / 0px vertical, 7 unique points (Evil Eye ×6, Jr. Boogie 2 ×1). Verify ground continuity first.

Wide circuit: 1 → 4 → 3 → 2 → 5 → 1; union 26/40 (65.0%) static spawn points; weighted travel proxy 9268. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Evil Eye: Lv27, HP 606, EXP 50, PDEF 10; Jr. Boogie 2: Lv35, HP 1395, EXP 69, PDEF 50. 

## 36. Dangerous Steam
Community: 83,216EXP/hr; 56,447 mesos/hr; Lv 45–55 wider range; 2 players · 1.8 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010005065) · 49 datamined points; dataset cap 36 (occupancy proxy cap 36). Species: Stirge ×38, Horny Mushroom ×5, Zombie Mushroom ×6.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1935, 2789) | lower | 3 | 3 | 6 | 4.41 | Stirge ×4, Horny Mushroom ×1, Zombie Mushroom ×1 |
| 2 | (2686, 912) | upper | 2 | 3 | 5 | 3.67 | Stirge ×2, Horny Mushroom ×1, Zombie Mushroom ×2 |
| 3 | (1608, 939) | upper | 2 | 2 | 4 | 2.94 | Stirge ×4 |
| 4 | (1561, 2789) | lower | 1 | 3 | 4 | 2.94 | Stirge ×3, Zombie Mushroom ×1 |
| 5 | (951, 2386) | lower | 1 | 2 | 3 | 2.20 | Stirge ×1, Horny Mushroom ×1, Zombie Mushroom ×1 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1935, 2789) ↔ (2036, 2789), 101px horizontal / 0px vertical, 7 unique points (Stirge ×5, Horny Mushroom ×1, Zombie Mushroom ×1). Verify ground continuity first.

Wide circuit: 1 → 2 → 3 → 5 → 4 → 1; union 20/49 (40.8%) static spawn points; weighted travel proxy 14732. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Horny Mushroom: Lv22, HP 403, EXP 41, PDEF 10; Zombie Mushroom: Lv24, HP 436, EXP 45, PDEF 10; Stirge: Lv20, HP 296, EXP 37, PDEF 5. 

## 37. The Cave of Evil Eye I
Community: 100,200EXP/hr; 95,529 mesos/hr; Lv 45–55 wider range; 2 players · 1.3 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010005071) · 21 datamined points; dataset cap 12 (occupancy proxy cap 12). Species: Evil Eye ×19, Jr. Boogie 2 ×2.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (734, 998) | upper | 1 | 1 | 2 | 1.14 | Evil Eye ×2 |
| 2 | (732, 2210) | lower | 1 | 1 | 2 | 1.14 | Evil Eye ×2 |
| 3 | (780, 1391) | middle | 1 | 1 | 2 | 1.14 | Evil Eye ×1, Jr. Boogie 2 ×1 |
| 4 | (1086, 606) | upper | 1 | 0 | 1 | 0.57 | Evil Eye ×1 |
| 5 | (1086, 996) | upper | 1 | 0 | 1 | 0.57 | Evil Eye ×1 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (870, 1391) ↔ (975, 1391), 105px horizontal / 0px vertical, 3 unique points (Evil Eye ×2, Jr. Boogie 2 ×1). Verify ground continuity first.

Wide circuit: 1 → 2 → 3 → 4 → 5 → 1; union 8/21 (38.1%) static spawn points; weighted travel proxy 10332. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Evil Eye: Lv27, HP 606, EXP 50, PDEF 10; Jr. Boogie 2: Lv35, HP 1395, EXP 69, PDEF 50. 

## 38. Tree Dungeon, Forest Up North VII
Community: 86,806EXP/hr; 61,311 mesos/hr; Lv 45–55 wider range; 2 players · 48 min of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010002081) · 19 datamined points; dataset cap 12 (occupancy proxy cap 12). Species: Fairy 3 ×2, Curse Eye ×13, Cold Eye ×4.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (636, 1282) | upper | 2 | 1 | 3 | 1.89 | Curse Eye ×3 |
| 2 | (542, 716) | upper | 1 | 1 | 2 | 1.26 | Curse Eye ×2 |
| 3 | (500, 2294) | lower | 1 | 1 | 2 | 1.26 | Cold Eye ×2 |
| 4 | (487, 941) | upper | 0 | 1 | 1 | 0.63 | Curse Eye ×1 |
| 5 | (714, 1986) | lower | 1 | 0 | 1 | 0.63 | Curse Eye ×1 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (636, 1282) ↔ (533, 1284), 103px horizontal / 2px vertical, 4 unique points (Fairy 3 ×1, Curse Eye ×3). Verify ground continuity first.

Wide circuit: 1 → 2 → 4 → 3 → 5 → 1; union 9/19 (47.4%) static spawn points; weighted travel proxy 9922. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Cold Eye: Lv40, HP 1894, EXP 85, PDEF 10; Curse Eye: Lv33, HP 1001, EXP 63, PDEF 20; Fairy 3: Lv29, HP 593, EXP 54, PDEF 0. 

## 39. Golem's Temple IV
Community: 131,054EXP/hr; mesos/hr not known; Lv 45–55 wider range; 2 players · 30 min of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010001106) · 16 datamined points; dataset cap 9 (occupancy proxy cap 9). Species: Blue Mushroom ×7, Fairy 4 ×1, Stone Golem ×8.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (777, 825) | lower | 1 | 3 | 4 | 2.25 | Blue Mushroom ×1, Stone Golem ×3 |
| 2 | (1134, 825) | lower | 2 | 1 | 3 | 1.69 | Blue Mushroom ×1, Stone Golem ×2 |
| 3 | (812, 545) | upper | 1 | 1 | 2 | 1.13 | Stone Golem ×2 |
| 4 | (389, 825) | lower | 1 | 1 | 2 | 1.13 | Blue Mushroom ×2 |
| 5 | (701, 683) | middle | 1 | 2 | 3 | 1.69 | Blue Mushroom ×1, Fairy 4 ×1, Stone Golem ×1 |

Only 4 strongly separated zones; subsequent positions use relaxed separation and may overlap. Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (797, 825) ↔ (944, 825), 147px horizontal / 0px vertical, 6 unique points (Blue Mushroom ×2, Stone Golem ×4). Verify ground continuity first.

Wide circuit: 1 → 2 → 3 → 5 → 4 → 1; union 12/16 (75.0%) static spawn points; weighted travel proxy 3170. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Stone Golem: Lv56, HP 5134, EXP 175, PDEF 25; Blue Mushroom: Lv19, HP 342, EXP 35, PDEF 10; Fairy 4: Lv29, HP 593, EXP 54, PDEF 0. Higher-level monsters: validate accuracy and time to kill before ranking. High HP targets may require several casts; density alone overstates performance. 

## 40. Lorang and Clang
Community: 98,318EXP/hr; 58,873 mesos/hr; Lv 45–55 wider range; 2 players · 30 min of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010007030) · 47 datamined points; dataset cap 19 (occupancy proxy cap 19). Species: Lorang ×18, Clang ×29.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (933, 957) | middle | 2 | 2 | 4 | 1.62 | Lorang ×1, Clang ×3 |
| 2 | (1038, 1197) | lower | 2 | 2 | 4 | 1.62 | Lorang ×1, Clang ×3 |
| 3 | (2115, 1197) | lower | 2 | 2 | 4 | 1.62 | Lorang ×1, Clang ×3 |
| 4 | (2662, 1417) | lower | 2 | 2 | 4 | 1.62 | Lorang ×1, Clang ×3 |
| 5 | (639, 1426) | lower | 2 | 2 | 4 | 1.62 | Lorang ×2, Clang ×2 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (2662, 1417) ↔ (2555, 1427), 107px horizontal / 10px vertical, 6 unique points (Lorang ×3, Clang ×3). Verify ground continuity first.

Wide circuit: 1 → 2 → 3 → 4 → 5 → 1; union 20/47 (42.6%) static spawn points; weighted travel proxy 6860. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Lorang: Lv38, HP 1714, EXP 78, PDEF 10; Clang: Lv49, HP 2657, EXP 127, PDEF 10. Higher-level monsters: validate accuracy and time to kill before ranking. High HP targets may require several casts; density alone overstates performance. 

## 41. Hunting Ground in the Deep Forest II
Community: 81,428EXP/hr; 48,828 mesos/hr; Lv 45–55 wider range; 2 players · 30 min of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010005012) · 54 datamined points; dataset cap 15 (occupancy proxy cap 15). Species: Snail ×1, Slime ×2, Horny Mushroom ×16, Curse Eye ×20, Lupin ×15.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (827, 410) | upper | 3 | 3 | 6 | 1.67 | Horny Mushroom ×1, Curse Eye ×3, Lupin ×2 |
| 2 | (899, 890) | middle | 3 | 3 | 6 | 1.67 | Horny Mushroom ×1, Curse Eye ×3, Lupin ×2 |
| 3 | (1253, 1340) | middle | 3 | 3 | 6 | 1.67 | Horny Mushroom ×1, Curse Eye ×3, Lupin ×2 |
| 4 | (1005, 1130) | middle | 3 | 3 | 6 | 1.67 | Horny Mushroom ×2, Curse Eye ×2, Lupin ×2 |
| 5 | (487, 1790) | lower | 3 | 3 | 6 | 1.67 | Slime ×1, Horny Mushroom ×1, Curse Eye ×3, Lupin ×1 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (958, 1370) ↔ (836, 1370), 122px horizontal / 0px vertical, 9 unique points (Horny Mushroom ×5, Curse Eye ×2, Lupin ×2). Verify ground continuity first.

Wide circuit: 1 → 2 → 4 → 3 → 5 → 1; union 30/54 (55.6%) static spawn points; weighted travel proxy 9812. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Slime: Lv6, HP 115, EXP 12, PDEF 10; Snail: Lv1, HP 45, EXP 2, PDEF 0; Curse Eye: Lv33, HP 1001, EXP 63, PDEF 20; Horny Mushroom: Lv22, HP 403, EXP 41, PDEF 10; Lupin: Lv37, HP 1336, EXP 75, PDEF 5. 

## 42. Ant Tunnel IV
Community: 76,672EXP/hr; 51,688 mesos/hr; Lv 45–55 wider range; 1 player · 8 hours of farming.
[MeowDB map](https://meowdb.com/msclassic/maps/010005063) · 64 datamined points; dataset cap 33 (occupancy proxy cap 33). Species: Horny Mushroom ×41, Zombie Mushroom ×23.

| Spot | Coordinates | Band | Left | Right | Total | Uniform occupancy proxy | Species reached |
|---:|---|---|---:|---:|---:|---:|---|
| 1 | (1208, 989) | upper | 3 | 2 | 5 | 2.58 | Horny Mushroom ×2, Zombie Mushroom ×3 |
| 2 | (715, 345) | upper | 3 | 2 | 5 | 2.58 | Horny Mushroom ×3, Zombie Mushroom ×2 |
| 3 | (1312, 749) | upper | 2 | 3 | 5 | 2.58 | Horny Mushroom ×3, Zombie Mushroom ×2 |
| 4 | (2902, 2286) | lower | 2 | 3 | 5 | 2.58 | Horny Mushroom ×3, Zombie Mushroom ×2 |
| 5 | (328, 570) | upper | 2 | 3 | 5 | 2.58 | Horny Mushroom ×4, Zombie Mushroom ×1 |

Stationary: start with spot 1; compare side densities, avoid minimum-range dead zone. Short patrol: (1379, 744) ↔ (1483, 742), 104px horizontal / 2px vertical, 7 unique points (Horny Mushroom ×5, Zombie Mushroom ×2). Verify ground continuity first.

Wide circuit: 1 → 2 → 5 → 3 → 4 → 1; union 25/64 (39.1%) static spawn points; weighted travel proxy 16794. Verify every vertical connection and return path before testing. Do not equate geometric coverage to actual kills.

Monster stats (upstream): Horny Mushroom: Lv22, HP 403, EXP 41, PDEF 10; Zombie Mushroom: Lv24, HP 436, EXP 45, PDEF 10. 

## Archive scope
User wording preserved above; report is research, not a full transcript. Earlier visible assistant text and this final reply require separate transcript supplementation. No existing files overwritten, no private recordings. First unread earlier repository range remains unchanged. Source coordinate files remain upstream, not copied in full.
