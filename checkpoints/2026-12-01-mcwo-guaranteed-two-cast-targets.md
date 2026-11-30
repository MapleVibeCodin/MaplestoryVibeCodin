# MCWO verified level 49 solo Assassin two-cast farming shortlist
User: ok those all suck. now do gaurenteed 2 hit
Build: level49, STR4 DEX40 LUK239, accuracy108, Avarice36 glove6 Mokbi19, mastery20 AP + Turkey Leg30 AP. Lucky Seven 2 lines 140% each, fixed mastery .5, multiplier3. Raw minimum 1.4*61*(.8+(1.5*239+40+4)/100+50/50)=497.455. Guaranteed two-cast damage = 4*floor(rawMin*100/(100+PDEF)), for targets no higher level than player, neutral. Accuracy from MeowDB hit check. No critical required. Model conditional on build and maintained buff.
Mob,HP,EXP,PDEF,min two-cast
Golden Stirge,1278,93,15,1728
Zombie Lupin,1774,89,5,1892
Glowshroom,1377,82,15,1728
Lorang,1714,78,10,1808
Lupin,1336,75,5,1892
Jr Wraith,982,66,30,1528
Curse Eye,1001,63,20,1656
Raffle,1722,85,20,1656 (fails)
Cold Eye,1894,85,10,1808 (fails)
Echopus,2163,107,10,1808 (fails)
Aqumander,2069,98,20,1656 (fails)
Skeledog,2134,102,15,1728 (fails)
Jr Boogie,1395,69,50,1324 (fails)
MCWO actual endpoint https://mcwo.app/api/stats?class=Thief&path=Night%20Lord&level=49&party=solo . Night Lord is correct path ID, not Assassin. Data successfully retrieved 2026-12-01. Typical community EXP/hr,mesos/hr,players,runs:
Monkey Forest I,129976,67920,17,116
Monkey Forest II,126845,66581,14,97
Lorang Lorang,126579,64405,19,63
Monkey Swamp I,106202,60331,16,42
The Burnt Land V,103827,60925,15,105
West Rocky Mountain IV,103009,71116,3,17
Monkey Swamp II,100900,68211,5,14
A Look-Out Shed Around the Beach,106186,59023,4,10 (widened levels44-54)
Forgotten Entrance II,129893,missing,5,18 (widened44-54; Raffle fails guaranteed 2)
Another Path,102366,48124,8,25 (Cold Eye fails)
The Cave of Evil Eye III,102080,94598,3,18 (widened44-54, Evil Eye one cast; timed Jr Boogie fails 2)
The Cave of Evil Eye I,100200,95529,2,5 (early data; timed Jr Boogie fails 2)
All other listed shortlist rows level46-52. MCWO wallet only, not NPC-inclusive. Map sources: https://meowdb.com/msclassic/maps/010002021 , /010002023 , /010007020 , /010003095 , /010003096 , /010004115 , /010004023 , /010007010 , /010006050 , /010005073 ; https://meowdb.com/msclassic/monsters ; https://meowdb.com/msclassic/guides/explaining-the-damage-formula ; https://meowdb.com/msclassic/skills/thief/lucky-seven .
Minimum claw WA at level49 for Raffle and Cold Eye both 39 (same other stats); at level50 with +5 LUK Raffle38 and Cold Eye39. Prices carried forward, not refreshed. No complete repo recovery or verbatim transcript.