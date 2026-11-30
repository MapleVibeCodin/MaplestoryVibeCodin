# Echopus cycle and route model — 2026-12-01

User (verbatim): great. now run the meowdb farming zone and route or do our own, best place for each cycle.

Pre-write main independently verified commit and git ref a1ac9d3075674ea7566dc013dd813c85a13e07bf. Public MeowDB map pages for all 7 Echopus maps and static minimaps directly retrieved. Interactive Mobbing spots and Training loop controls require client-side interaction; browser attempt did not start (connected service insufficient credit). No interactive loop results, species-specific spawn coordinates or live gameplay were obtained. No false claim of exact optimum. Static terrain hypotheses only.

Map | solo cap | Echopus points / total | default Echopus kills/cycle setting | default total EXP/hr at 40% uptime
Perilous Descent I | 13 | 13/23 | 4 | 111812
Primeval Forest II | 13 | 9/19 | 3 | 115240
Perilous Descent II | 16 | 11/29 | 3 | 158863
Lingering Regret | 17 | 16/42 | 3 | 193315
Perilous Descent III | 13 | 5/14 | 2 | 142091
Faded Canopy | 17 | 12/35 | 3 | 156577
Primeval Forest I | 10 | 6/23 | 1 | 88949

Proportional occupancy heuristic cap*Echopus points/total: 7.35,6.16,6.07,6.48,4.64,5.83,2.61 respectively. Not actual measured simultaneous mobs, local supply or probability. PD I best target concentration; Primeval II stronger historical community evidence; PD III upper platform isolated candidate based on prior community lead. PD II and Lingering prior personal results lower. PD I other monsters Zombie Mushroom and Jr Boogie2, weaker than Duskmander/Myewood but not necessarily all one cast.

MeowDB global tick 7.56 sec, wave cooldown 5 sec, also proximity/occupancy limit. 476.190 ticks/hr. Current level49 LUK239 DEX40, Avarice36 WA, glove6, Mokbi19, +20 AP mastery; Turkey adds30 AP. Lucky Seven 0.60s per cast with Booster at speed4. Previous discrete kill model P<=2 buffed=.9505264, unbuffed=.72663937, one cast impossible and three sufficient conditional on hits. Expected casts 3-P2=2.04947 / 2.27336, animation times 1.229684 / 1.364016 sec per kill before movement, flight/reacquisition and other delays. Echopus stagger .6s, knockback threshold225; minimum noncritical lines exceed threshold. No guarantee of no damage. Lucky Seven range400px, near search starts65px, max vertical 124px up/68px down; walls block and platforms block downward. Avoid exact-frame/macro claims; manual gameplay only.

Actual mean Echopus kills/tick (already includes downtime) -> kills/hr, EXP/hr, illustrative wallet/hr at 50 per kill, combined/hr at 70 per kill:
1 -> 476,50952,23810,33333
1.5 -> 714,76429,35714,50000
2 -> 952,101905,47619,66667
2.5 -> 1190,127381,59524,83333
3 -> 1429,152857,71429,100000
4 -> 1905,203810,95238,133333
5 -> 2381,254762,119048,166667
Wallet and combined per-kill numbers are sensitivity assumptions not confirmed rates; no pot costs. At 3 kills/tick buffed attack time3.689s, unbuffed4.092s, spare3.871/3.468; 4 kills/tick 4.919/5.456s, spare2.641/2.104. No second uptime multiplier for observed average. To beat 103943 combined benchmark at 70/kill requires 3.118 kills/tick; 143973 EXP/hr at 107 per kill requires 2.826 kills/tick. Actual target availability may be much lower. Compare stationary spot, then one adjacent same-floor position; only expand if extra kills outweigh travel. Test PD I bottom broad floor midpoint (geometry hypothesis; species not confirmed), PD III upper platform (community lead, exact side unknown), Primeval II lower broad floor or tier with actual Echopus markers, Faded Canopy one long interior shelf, Primeval I bottom long floor from guide. Raw minimaps show terrain only; do not mark spawn coordinates as verified.

Sources https://meowdb.com/msclassic/maps/010006090 ; /010006020 ; /010006100 ; /010006110 ; /010006072 ; /010006010 ; /010006150 under same maps URL; https://meowdb.com/msclassic/skills/thief/lucky-seven ; https://meowdb.com/msclassic/monsters/58 ; https://meowdb.com/msclassic/guides/spawn-engine-respawn-and-map-capacity ; https://meowdb.com/msclassic/formulas/spawns ; https://metacw.com/db/map/10006090. No historical records modified. Current assistant response summarized here, not verbatim; final response not yet generated. No runtime tests, no new personal farming session. Prior coverage ledger remains incomplete.
