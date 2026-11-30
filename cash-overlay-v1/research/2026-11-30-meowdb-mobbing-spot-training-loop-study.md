# MeowDB mobbing spot and training loop study — 2026-11-30

## User (verbatim)
[https://meowdb.com/msclassic/maps/010004115](https://meowdb.com/msclassic/maps/010004115) 
Learn to use the mobbing spot and t raining loop. or figure out how he vibe coded the thing

## Assistant opening update
I’ll inspect MeowDB’s actual map interface, look for its mobbing-spot and training-loop logic, and separate what I can verify from what I infer about the implementation.

## Assistant visible partial answer
The feature you're pointing at is more useful for our farming research than the ordinary EXP/hr calculator. **It evaluates where to stand and how to move through a map, rather than just counting monsters.**

## 1. What MeowDB currently provides

Your linked map, [The Burnt Land V](https://meowdb.com/msclassic/maps/010004115), has the following verified data:

| Property | Value |
|---|---:|
| Total spawn points | 48 |
| Simultaneous monster capacity | 17 |
| Respawn tick | 7.56 seconds |
| Dark Axe Stump points | 10 |
| Fire Boar points | 26 |
| Lupin points | 12 |
| Default estimated EXP/hr | 102,085 |
| Default estimated mobs/hr | 1,714 |

Dark Axe Stumps remain on their floors, while Fire Boars and Lupins can jump between floors. That's an important distinction for your low-movement farming strategy.

The website now has two separate features:

- **Mobbing spots:** useful for identifying concentrated attack positions.
- **Training loop:** generates a route through spawn points based on a character's build, with estimated EXP efficiency. MeowDB's own class guides explicitly describe this functionality.

## Assistant progress update
I found the underlying map-coordinate data and Lucky Seven’s targeting geometry. I’ve run an independent coverage calculation against all 48 spawn points; the strongest candidate clusters each cover seven points. I couldn’t open MeowDB’s interactive tabs because the browser connector is out of credit, so these are independent estimates, not MeowDB’s own generated results.

## Sources and actual calculation (research record)
- https://meowdb.com/msclassic/maps/010004115 : map summary, movement categories, capacity, 7.56-second spawn tick, toggles for map scene/minimap, floor lines, portals, path, mobbing spots and training loop. Default 40% uptime, 9 kills per cycle, ~1714 mobs/h; model not measured.
- https://meowdb.com/msclassic/guides/thief-class-guide : training loop tab shows route of spawn points for build and EXP/hr; no real mobbing attack until third job.
- https://meowdb.com/msclassic/skills/thief/lucky-seven : max Keen Eyes 400 px forward, target search starts 65 px away in 20 px steps, slope 1:4, origin 28px above feet, outer vertical reach 124 above and 68 below; wall blocks, one-way platform blocks downward; one target, two hits. Boosted cast 570/600/660ms for speed grades 3/4/5 respectively. Actual weapon speed unknown.
- https://github.com/ohmi69/osms_datamine_dashboard/blob/main/data/current/maps.json : GitHub blob 0eaa0297f044d66d83d8aac6b0072c86350c6968; retrieved actual JSON and selected id 10004115. 48 coordinate records; IDs 20 Dark Axe Stump, 30 Fire Boar, 35 Lupin. This is a separate source and not verified to be MeowDB's actual backend. No footholds in selected record.
- Live browser connector failed before execution, insufficient credit. Training Advisor static page only loading setup. Actual Mobbing spots and Training loop tab outputs/source code unavailable; no assertion of author AI tool or actual algorithm. No game execution, no scanner change.

Executed original screening JavaScript:
for(const anchor of p){for(let x=anchor.x-60;x<=anchor.x+60;x+=10){let y=anchor.y;const hits=p.filter(q=>{let d=Math.abs(q.x-x);return d>=65&&d<=400&&Math.abs(q.y-y+8)<=d/4});let L=hits.filter(q=>q.x<x),R=hits.filter(q=>q.x>x);rows.push({x,y,n:hits.length,L:L.length,R:R.length,ids:hits.reduce((a,q)=>(a[q.id]=(a[q.id]||0)+1,a),{})})}}
rows.sort((a,b)=>b.n-a.n||Math.min(b.L,b.R)-Math.min(a.L,a.R));let top=[];for(const s of rows){if(top.every(t=>Math.abs(t.x-s.x)>350||Math.abs(t.y-s.y)>180))top.push(s);if(top.length===6)break}

Assumptions: anchor y from spawn, sample x +/-60 in 10px steps; target center 20px above spawn y, caster origin 28px above feet; 65–400px horizontal, vertical 1:4 continuous wedge proxy, no terrain collision/foot placement validation, separately counted left/right facings; static potential reach, not number of live monsters or simultaneous kills. Nonmaximum suppression 350 horizontal /180 vertical. Results:
x,y,points,left,right,stump,boar,lupin
632,1516,7,4,3,2,2,3
1062,1516,7,4,3,1,4,2
1819,793,7,3,4,1,4,2
1745,1456,6,3,3,1,3,2
2316,1396,6,3,3,1,3,2
441,1042,6,3,3,1,4,1
Bottom x1062 and upper x1819 promising test positions for different bands; actual walkability and target reach need checking. Seven points with uniform shared occupancy approximation 7*17/48=2.48 expected present, not independently validated. No 7 simultaneous kills (Lucky Seven single target). Baseline community Burnt Land V 111500 EXP/hr and 60925 reported mesos/hr, 10 players 20h, Lv47–53; exact pasted snapshot research/community-benchmarks/2026-11-30-lv50-night-lord-solo-user-paste-exact.txt. Mesos definition not verified.

Original proposed planner: foothold/rope graph, directed movement edges and travel times, skill hitbox/terrain checks, damage distributions and expected cast count, discrete spawn refill cap/cooldowns, loot and travel times, then optimize expected EXP or gross mesos per unit time with restricted-movement variants. Use independent implementation and empirical calibration; no claim of exact MeowDB internal algorithm. Future scanner passive post-session analysis only. Need map floor geometry, actual weapon speed, mob collision/body extents, server spawn distribution, pickup probability and NPC prices. No code copied from MeowDB. This file preserves visible text with UI citations normalized; final response not yet available. Earlier final reply gaps still pending. No overwrite; full repository history recovery not repeated.
