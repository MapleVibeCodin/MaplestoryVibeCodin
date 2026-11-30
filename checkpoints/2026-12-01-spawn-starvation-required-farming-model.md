# Spawn starvation — mandatory farming-model correction, 2026-12-01

User (verbatim): always account for spawn pattern. look up how it works. and how spawns can get stuck (things wont spawn if you only kill that platform)

Pre-write main independently verified commit/main and git/ref/heads/main b2263c58534a2f0203bbcf7753680e84c5758030. Append only; previous model preserved but its sustainable local kills assumption is superseded.

## Source-supported rules
MeowDB spawn engine guide (updated 2026-11-20) and formulas: global 7.56-second refill tick; normal wave cooldown 5 seconds; effective eligibility first global tick at or after death + cooldown, subject to shared map vacancy and local obstruction; an existing monster within 100 pixels can block a point. A point can generate additional mobs after earlier mobs move away. Shared capacity across all floors and species; timed spawns consume capacity. Capacity M=clamp(floor(max(xmax-xmin-40,800)*max(ymax-ymin-120,600)*MobRate/128000),1,40); active players 1–6 no capacity bonus; 7+ bonus floor(.75*max(players-5,0)); ready point constraint per MeowDB. Kill before tick+2.56 seconds to be cooldown-eligible at the following tick (if tick phase is known); otherwise wait additional tick. Eligibility does not guarantee spawn. Under random death phase without blockers or cap competition, cooldown+tick rounding yields 5–12.56s, mean 8.78s; not an observed effective interval. No confirmed server selection priority, proximity metric geometry, or exact patch-specific server code. Recent Reddit report of 60+ second gaps on bubbling platforms is anecdote, not controlled evidence.

Sources:
https://meowdb.com/msclassic/guides/spawn-engine-respawn-and-map-capacity
https://meowdb.com/msclassic/formulas/spawns
https://www.reddit.com/r/MSClassicWorld/comments/1xzw3pb/they_absolutely_gutted_the_fk_outta_ant_tunnel/
https://meowdb.com/msclassic/maps/010006090
https://meowdb.com/msclassic/maps/010006020
https://meowdb.com/msclassic/maps/010006110
https://meowdb.com/msclassic/maps/010006072
https://meowdb.com/msclassic/maps/010006100
https://meowdb.com/msclassic/maps/010006010
https://meowdb.com/msclassic/maps/010006150

## Illustrative structural starvation model, not server reproduction
One live mob maximum per spawn point, all points wave/eligible after kills, uniformly random refill of vacancies without replacement, no movement or local blocking. If S total points, C cap, P covered points, untouched outside capacity S-P; complete outside absorption possible if S-P>=C. To make full starvation by outside occupancy alone impossible in this toy model, cover >=S-C+1 points. This is NOT a real-game safe threshold; points may generate multiple mobs, proximity blocking changes eligibility, species movement differs, and exact server selection unknown.
Map, S, C, toy minimum P:
Perilous III,14,13,2
Primeval II,19,13,7
Perilous I,23,13,11
Perilous II,29,16,14
Primeval I,23,10,14
Faded Canopy,35,17,19
Lingering Regret,42,17,26
Counts carried from prior map research; all seven caps refreshed today from MeowDB. In Perilous III high cap/point ratio may reduce outside absorption in toy model but does not prove upper platform sustainable; Duskmander can accumulate and occupy capacity. Primeval II remains candidate for more compact route. No exact floor spawn coordinates obtained.

Executed exact discrete Markov calculation in JS (not observed gameplay): Perilous I S=23,C=13, P=6 hypothetical covered points. Initially random full occupancy K ~ Hypergeom(S,P,C). Clear all K each cycle, refill K from P covered empty and S-P-C+K outside empty. Transition probability Pr(J=j|K=k)=choose(P,j)*choose(S-P-C+k,k-j)/choose(S-C+k,k). All other points untouched. Cycle, expected local kills, probability local empty:
1,3.391304,0.0020803
2,1.490337,0.1233996
3,0.746932,0.3996171
5,0.211443,0.7962852
10,0.010103,0.9899013
20,0.00002355,0.99997645
This demonstrates the possible collapse mechanism, not a prediction of live server probabilities or specific platform. No kill speed limitation, cooldown misses, point clustering or mob movement modeled.

## Permanent requirements
Every farming-zone analysis must account for global tick phase, cooldown eligibility, actual shared alive count, local blocking, all species, movement between floors, monsters remaining outside reachable area, refill destination, other players and elapsed time. Never multiply starting mobs by 476 ticks/hr and present as sustainable. Separate opening wave from long-run rate; record actual kills/refills/empty ticks per zone, stuck durations and recovery after clearing neglected areas. Compare stationary, two-zone and broader manual patrol with equal time and comparable gear/buff/party, include movement, loot, damage, long-run starvation. 15+ minute tests with five-minute subwindows; compare sustained EXP/hr, wallet/hr, wallet+known NPC/hr, no potion costs. Track local zero-spawn intervals and map-wide occupancy where visible; unknown fields remain unknown. Clear neglected species when needed to free shared cap. Never infer exact server spawn ordering from toy simulation. No new runtime code, live tests, complete transcript recovery or historical overwrites. Current assistant answer summarized, not full verbatim; final response not yet generated.