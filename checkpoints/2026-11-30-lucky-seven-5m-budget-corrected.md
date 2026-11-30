# Level 50 Lucky Seven: 5M budget, corrected calculation
User: ok this seems so out of reasch. what other mobs on the list we were working on for best spots come close? assume im willing to dish out max 5m

Conditional model: level 50, Avarice 248 LUK/40 DEX, Slain 238 LUK/50 DEX, STR 4, Tobi 23 WA, glove 6 WA, Turkey Leg 30 Attack Power, max Claw Mastery +20 Attack Power. Fixed Lucky Seven mastery 0.5, 140% per line, two lines. Raw = 1.4*(clawWA+29)*(B+(3*Q+STR+DEX)/100+50/50); B uniform(.8,1), Q uniform(LUK/2,LUK). Defended damage = trunc(raw*100/(100+WDEF)*levelScale). At 1–9 levels above player, levelScale=1/(1+.005*gap^2). All probability results condition on hits landing, no crit, independent draws, no other modifiers. Numerical convolution of discrete damage distribution: CDF of sum of two independent uniforms of widths u,v, shifted by minimum a, is [positive(x-a)^2-positive(x-a-u)^2-positive(x-a-v)^2+positive(x-a-u-v)^2]/(2uv); p(integer k)=F(k+1)-F(k). Convolve 2 or 4 lines for 1 or 2 casts. No observed in-game validation.

Monster,HP,WDEF,level,minimum Avarice WA for 2 casts,minimum Slain WA for 2 casts,2-cast probability Avarice35/Avarice38/Slain43 (%)
Ligator,853,10,31,0,0,100/100/100
Golden Stirge,1278,15,42,16,16,100/100/100
Lupin,1336,5,37,14,14,100/100/100
Glowshroom,1377,15,39,19,19,100/100/100
Lorang,1714,10,38,28,29,100/100/100
Raffle,1722,20,40,33,34,100/100/100
Zombie Lupin,1774,5,41,27,28,100/100/100
Cold Eye,1894,10,40,34,35,100/100/100
Aqumander,2069,20,43,46,47,96.751/99.435/99.996
Skeledog,2134,15,44,45,46,97.789/99.684/99.999
Echopus,2163,10,45,43,43,99.346/99.961/100
Tortie,2226,30,46,58,59,38.727/64.157/87.739
Rafflesia,2285,20,47,54,54,68.242/86.485/97.355
Mummydog,2513,15,47,58,59,39.511/64.883/88.139
Clang,2657,10,49,59,60,33.369/58.934/84.692
Duskmander,2682,10,50,60,61,28.502/53.759/81.371
Croco,3136,10,52,77,78,0/0.144/3.438

Noncritical one-cast probabilities Avarice35/Avarice38/Slain43: Lupin 54.644/70.817/85.783; Golden Stirge 35.891/54.324/74.141; Glowshroom 12.795/25.814/46.571; Zombie Lupin 0/0/1.817; Ligator 100/100/100.

MetaCW 2026-11-30 snapshots: Steel Avarice 35 median 300000, ask 279999; 38 no recorded sales, ask 850000; 39 no sales, ask 1899999; 40 no sales, ask 3299999. Steel Slain 38 median 840000 ask 799999; 40 median 1599999 ask 1299999; 41 median 2316666 ask 1999999; 42 median 2999999 ask 2698888; 43 median 4222222 ask 4299999; 44 median 5656666 ask 5888888. Prices from MetaCW not HeneFM, not comprehensive historical recovery. Budget assumes existing glove and Tobi. 43 Slain needs 256 LUK total for guaranteed Aqumander 2 casts, 18 more than baseline. Recommend testing 35/38 Avarice before investing in Slain. Faded Canopy Raffle12 Echopus12 Glowshroom11 spawn positions. Turkey Leg lasts 5 min, event food expires Jan 6 UTC. 
Sources: https://meowdb.com/msclassic/guides/explaining-the-damage-formula ; https://meowdb.com/msclassic/skills/assassin/claw-mastery ; https://meowdb.com/msclassic/skills/thief/lucky-seven ; https://meowdb.com/msclassic/monsters ; https://metacw.com/price-check/1472014 ; https://metacw.com/price-check/1472018 ; https://meowdb.com/msclassic/guides/thanksgiving-event-guide .
Archive scope: calculation and source summary, not full verbatim chat; no full repo recovery or independent main-head verification.
