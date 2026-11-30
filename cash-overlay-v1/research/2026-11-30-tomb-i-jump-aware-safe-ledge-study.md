# Tomb I jump-aware safe ledge study — 2026-11-30

User (verbatim): DO A DEEP dive specifically for remains tomb 1. find all the secret platforms, all the spawns, spawn cycle, where to stand so i can hit as many and not get hit at all. take into account the mummy jumps

Assistant opening: I’ll focus on Tomb I’s actual layout, spawn coordinates, Mummydog jumping behavior and Lucky Seven’s attack geometry. I’ll separate genuinely protected standing spots from positions that only look safe on a minimap.

Sources: https://meowdb.com/msclassic/es/maps/010004134 (English map retrieval failed), https://meowdb.com/msclassic/monsters/65 , https://meowdb.com/msclassic/monsters/66 , https://meowdb.com/msclassic/skills/thief/lucky-seven , https://metacw.com/db/map/10004134 , https://metacw.com/static/gd/map/10004134.webp (actual full-size image visually inspected), https://maplestory-classic.com/maps/remains-tomb-i (second full map art visually inspected), https://github.com/ohmi69/osms_datamine_dashboard/blob/main/data/current/maps.json (blob 0eaa0297f044d66d83d8aac6b0072c86350c6968, map ID 10004134). No verified foothold collision lines or measured mob jump physics. No live gameplay. Current starting main 5bb0ac66c08011836ed37fd1c953ea7bb6a06207 verified twice. Visual estimates align datamine coordinates to 1000px displayed image approximately image x=.5*x-70, y=.5*y-30. Not an exact collision map.

23 spawn points: upper band 8 (6 S,2 M), middle 2 M, lower 13 (10 S,3 M). All coordinates, sorted in each band:
upper S(812,798), S(962,745), S(1084,745), S(1222,745), S(1375,751), S(1584,705), M(693,794), M(1720,774).
middle M(573,972), M(704,931).
lower S(298,1034), S(456,1092), S(593,1092), M(808,1092), S(999,1092), S(1154,1092), S(1297,1092), S(1429,1092), S(1556,1092), S(1739,1092), M(1850,1092), M(1962,1018), S(2080,1032).
Map capacity 10 modeled, 7.56 sec tick, 1.1 mobRate, two exits, 2 ladders and 6 ropes (MetaCW). Both monsters jump across floors. No per-point special timer indicated. Spawn refill shared, not 23 guaranteed mobs. 476.19 ticks/hr. MeowDB default 102853 EXP/hr, 952 kills/hr. S Lv44 HP2134 EXP102 accuracy89 at level44; M Lv47 HP2513 EXP117 accuracy95 at level47. Both PDEF15, KB threshold337, stagger .6s, standing touch 68x57, moving width78, hit pose64 above feet; jump pose S41/M43 above moving feet, not actual jump height. NPC historical bones44/bandage47. Lucky Seven 400 horizontal, search starts65, slope1:4, origin28 above feet, upward through one-way platforms, downward blocked. Ground/air casts. Prior inferred damage ~1146 before defenses, actual weapon speed unknown. User accuracy107 at level48 likely sufficient for both.

Visual ledge candidates (not verified walkable): crane walkway left (730,470), hanging center rock (1365,500), high right tent plateau (1800,550), left portal shelf (430,880), central pedestal orange ledge (1180,918), alternate stone cap (1180,826) may be decoration, right shelf (1950,800). Upper bridge (1192,745) and ground (1689,1092) are spawn-bearing, not safe. No hidden portal shown beyond two exits. Cannot certify all hidden collision-only platforms.

Executed sensitivity model: for each point at fixed x, candidate center distance d=abs(q.x-x), require 65<=d<=400; target body swept from feet y to y-57-J; search vertical [y-28-d/4,y-28+d/4]. Intersection if q.y>=top and q.y-57-J<=bottom. J=0,40,80,120 hypothetical upward displacement, not measured jump height; no lateral drift, body width, actual flight time, wall/platform occlusion, landing or collision validation. Counts upper-bound geometry, may include blocked downward attacks, not guaranteed targets.
name,approx x,y,counts J0/J40/J80/J120
central pedestal,1180,918,1/1/3/6
left portal shelf,430,880,3/4/4/6
crane,730,470,0/0/0/0
hanging rock,1365,500,0/0/0/0
tent plateau,1800,550,0/0/1/1
right shelf,1950,800,2/2/2/2
upper bridge,1192,745,5/5/5/5
lower right,1689,1092,6/6/6/6
left staircase,762,798,3/3/3/4
left mid ledge,630,930,2/2/3/5
alternate pedestal cap,1180,826,3/3/3/3
Central pedestal closest ground spawn (1154,1092), 174 px below; M jump body43 px means straight-under contact requires hypothetical feet rise at least131 px, S41 ->133; knockback body64 ->110 if that pose could occur at that elevation. Different paths, horizontal motion and drops from bridge defeat simplistic clearance. Left portal shelf nearest M(573,972),92px below and143 horizontally offset; jump contact if dog moves beneath shelf and feet rise49px; no guaranteed safety. Do not interpret 140ms jump sprite animation as airborne duration. Central cap is worth a manual walkability check: upward shots against bridge possible, risk of dogs dropping from above. Recommended order for zero-contact compromise: verify cap, then orange pedestal, then left portal shelf; high crane and hanging rock likely rest spots rather than farming. Ground x1689 and bridge x1192 benchmark dense but exposed. Party other players clear inaccessible floors; zero hits and loot availability separate. Prior personal Tomb I solo 128353 EXP/hr,65373 wallet/hr,80621 known NPC combined/hr; party 109613,61092,75286. 5-min solo benchmark 10696 EXP,5448 wallet,6718.4 combined. Community 144551 EXP/hr, mesos unknown. Test manually first 60–90s for contact and valid targets, then five minutes with same party/gear, track HP hit events even with automatic potions, loot and EXP. No guarantee of damage-free farming. No runtime changes. 

Assistant progress (verbatim): The full map render reveals two high structures, a central hanging rock, the central pedestal, and a left portal shelf. The key tradeoff is clear: the highest ledges are outside most Lucky Seven firing range, while lower ledges may be reachable by jumping dogs. I’ve calculated coverage under several hypothetical jump heights rather than treating the dogs as stationary.

Archive scope: research and user request preserved, not full assistant transcript; prior final replies and current final answer pending. No existing files overwritten. No fresh full history recovery.
