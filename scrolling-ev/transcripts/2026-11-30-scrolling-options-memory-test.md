# Scrolling options memory test — accessible conversation

Manual chronological copy from the visible conversation. Text, numbers, tables and source links retained; rich charts, icons and controls converted to text, not a platform-native export. Historical calculations and assumptions are not fresh market prices.

## User

tell me what was the options we had for scrolling? be detailed, this is a test

## Assistant commentary

I’ll recover the original scrolling research from GitHub, including the options, budgets, restart rules and EV comparisons, rather than recalculate them from memory.

## Assistant

I recovered our original scrolling research directly from GitHub, including the November 25 calculations and the superseding November 27 equipment decisions.

The overall goal was **to exploit cheap clean equipment and undervalued scrolls to produce objectively strong equipment for personal use**, regardless of popularity or resale value.

# 1. Our permanent scrolling rules

| Parameter | Established rule |
|---|---|
| Total equipment budget | 5 million mesos |
| Equipment | Female-compatible, level 40–50 Assassin |
| Scrolling | Self-scroll only |
| Citizenship | Never assume access |
| AP resets | None |
| Market prices | HeneFM only |
| Earring base | Pansy Earrings, 30k |
| Hat base | Dark Pilfer |
| Shoe base | Black Green-Lined Shoes |
| Failed earring opener | Always NPC zero-stat, four-slot earrings |
| 100% scrolls | Benchmark; allowed for earrings and overalls when obtainable from FM under the later rule |
| Cape efficiency | Maximum 200k expected cost per added stat |
| Chaos scrolls | Always consider |
| Crafting | Preferred when economically viable |
| Primary objective | Highest displayed damage range |
| Secondary objectives | Crit, accuracy, speed, HP and actual combat effectiveness |

We also established that every calculation must report **cost per additional retained stat**, include the cost of failures, and respect the budget on every possible outcome—not merely on average.

Source: [Permanent equipment rules](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/level-50-equipment-upgrades/README.md).

# 2. The universal scrolling strategy

We built a reusable [Universal Scrolling EV Optimizer](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/tree/main/scrolling-ev), with a standalone HTML interface and JavaScript calculation engine.

For ordinary additive stat scrolls:

| Tier | Success | Added stat | Expected stat per attempt |
|---|---:|---:|---:|
| Lesser | 100% | +1 | 1.0 |
| Intermediate | 60% | +2 | 1.2 |
| Greater | 10% | +3 | 0.3 |
| Chaos | 10% | +4 | 0.4 |

Chaos was modeled with a 45% unconditional destruction probability.

We explored all these approaches: guaranteed scrolling, cheap 10% openers, NPC recycling, repeated attempts on fresh equipment, mixed scroll tiers, preserving a successful fallback, adaptive switching after each result, self-crafted scrolls and stopping early when additional scrolling became inefficient.

The optimizer's key principle was that the next scroll should depend on your **remaining budget, remaining slots, existing added stats and best retained equipment**.

A fixed sequence isn't necessarily optimal.

# 3. Pansy Earrings — our most extensively tested item

Fixed assumptions:

- Clean base: **30,000 mesos**
- NPC recovery: 13,500 mesos, assumed for a surviving failed item.
- Five upgrade slots.
- Natural +3% critical damage.
- Always NPC a failed first-scroll earring with four slots remaining.

### Historical scroll prices

| Scroll | DEX | LUK |
|---|---:|---:|
| Lesser | 38–39k | 38–40k |
| Intermediate | 90–94k | 110–125k |
| Greater | 18.9–20k | 30–44.5k |
| Chaos | Unverified | 300–310k |

These were historical inputs, not today's prices.

### Option A — guaranteed five Lesser scrolls

At 38k per LUK scroll:

| Result | Value |
|---|---:|
| Added LUK | +5 guaranteed |
| Total cost | 220k |
| Cost per LUK | **44k** |

This was the low-risk baseline, and became an eligible actual strategy under the later FM availability rule.

### Option B — Greater opener, NPC failures, then four Lesser

[Diagram text: Clean Pansy — 30k. Apply one Greater (+3). 10% success: Keep +3 earring. Four Lesser scrolls. +7 LUK. 90% failure: NPC for 13.5k. Buy another clean Pansy and retry within budget.]

Our later practical LUK model permitted up to 13 opener attempts within a 1m gross hard cap, preserving a guaranteed +5 fallback.

| Metric | Result |
|---|---:|
| Probability of +7 | 74.58% |
| Probability of +5 fallback | 25.42% |
| Expected added LUK | 6.492 |
| Expected net spend | 526,156 |
| Expected cost per LUK | 81,052 |

### Option C — adaptive Greater and Intermediate scrolling

This was the more aggressive strategy when you explicitly wanted to avoid actually using 100% scrolls.

The earlier 1m optimization produced:

Expected added stat: +7.702
Expected expenditure: 943.6k
Cost per added stat: 122.5k
Chance of +8 or better: 55.70%

Start with Greater. If successful, the next optimal action was Intermediate. After that, adapt to the remaining cash and slots.

### Option D — specifically targeting +8, +9 or +10

We optimized each target separately rather than pretending maximizing average stats was equivalent to maximizing the probability of a particular outcome.

| Target | Chance of reaching target | Cost/stat across all runs | Cost/stat on successful runs |
|---|---:|---:|---:|
| +8 | 66.75% | 139.6k | 107.1k |
| +9 | 49.73% | 163.3k | 95.0k |
| +10 | 25.86% | 216.7k | 91.9k |

These results used the older 1m no-Lesser model, including the mandatory NPC disposal rule. Its DEX-to-LUK equivalence assumption is incompatible with the later fixed-AP rule, so it must not be presented as a validated current LUK optimum.

### Option E — your 100-earring experiment

You specifically requested:

> try running this type : 1 10%, do 100 iterations. keep the ones that succed, npc the rest. Then with the remaining ones, throw two 10%'s onto. Report back results

We actually simulated that experiment using 100 fresh Pansy Earrings and a reproducible random seed.

[Chart data: NPC failure 92; +3 6; +6 2; +9 0.]

| Metric | Simulated result |
|---|---:|
| Clean earrings | 100 |
| Greater scrolls consumed | 116 |
| Earrings NPCed | 92 |
| Net expenditure | 3,949,008 |
| Theoretical expected expenditure | 4,051,560 |
| Chance of at least one +9 | 9.52% |
| Chance of at least one +6 or higher | 85.31% |

This was an experimental batch, not our normal 1m budget recommendation.

**Sources:** [Original earring calculations, experiments and rule changes](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/scrolling-ev/RESEARCH_HANDOFF.md).

# 4. Overall armor

We compared Dark Avenger, Blue Avenger, Purple Avenger and alternatives including Red Sauna Robe.

Dark Avenger was particularly attractive because of its natural **+6 LUK** variant, whereas DEX-based armor depended on whether the DEX was useful to your actual build.

Historical model inputs: 15k base, 9k assumed NPC recovery, ten slots, Greater DEX 19k, Intermediate DEX 370k.

| Budget | Expected added effective stat | Expected spend | Cost/stat |
|---|---:|---:|---:|
| 250k | 2.96 | 236k | 79.6k |
| 500k | 5.01 | 461k | 92.0k |
| 750k | 6.37 | 707k | 111.1k |
| **1m** | **7.36** | **954k** | **129.5k** |
| 1.5m | 8.89 | 1.449m | 162.9k |
| 2m | 10.21 | 1.944m | 190.4k |

[Chart data: 250k 2.96371, 500k 5.00938, 750k 6.36501, 1m 7.36378, 1.5m 8.89393, 2m 10.21342.]

Our conclusion was that **750k–1m was the sweet spot**, with 500k being especially efficient per point.

Doubling the budget from 1m to 2m only produced another 2.85 expected stat points. Spending that additional money on earrings or another equipment slot was likely more efficient.

We later considered female Dark Shadow top and bottom armor instead of an overall, because inexpensive HP scrolls provided substantial survivability without sacrificing natural LUK.

Source: [Overall research](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/scrolling-ev/OVERALL_RESEARCH.md).

# 5. Cape — your Chaos preference

You specifically said:

> im willing to pay 200k per added stat. reverse engineer that. also i have a preference for playing with the new chaos scrolls, and also preference for making my own equips using crafting. run the calculation again for cape

We reverse-optimized the budget around your **200k/stat efficiency ceiling**.

### Chaos opener strategy

Historical inputs: Green Napoleon 30k, NPC recovery 13k, Chaos 180k, Lesser 75k.

Apply Chaos on fresh capes, retain the first +4 success, then finish with four Lesser scrolls. If all attempts fail, use a fresh cape with five Lesser.

[Interactive calculator, original parameters preserved: Maximum Chaos opener attempts, default 5, range 1–6. p=1-Math.pow(.9,tries); ev=5+3*p; cost=p*2341500+(1-p)*405000. Chance of +8=p*100%; Expected added stat=ev; Expected expenditure=cost; Cost per stat=cost/ev; Worst-case gross cash requirement=tries*210000+405000 mesos. Historical prices and modeled NPC recovery. This is the original displayed calculator expression, not a corrected or newly audited formula.]

We settled on **five Chaos attempts** for a simple Chaos-oriented policy that remained below your expected cost/stat ceiling.

### Other cape options we investigated

| Strategy | Expected added stat | Expected spend |
|---|---:|---:|
| Simple 500k plan | 5.20 | 462.8k |
| Adaptive 2m Chaos-first | 7.19 | 1.436m |
| Adaptive 5m Chaos-first | 7.52 | 1.503m |
| Crafted White Justice Cape, Chaos-first | 6.98 | 1.387m |

The important conclusion was that even with 5m available, spending substantially more on the cape produced very little additional benefit.

We also compared White Justice and Black Justice Cape crafting. Those allowed self-made equipment but sacrificed natural stats compared with certain Napoleon variants.

The later practical build favored **White Napoleon** because its natural +3 speed complements Haste and Black Green-Lined Shoes.

Source: [Cape research](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/scrolling-ev/CAPE_RESEARCH.md).

# 6. Gloves — WATK vs critical rate vs mixed

We investigated Work Gloves, Dark Cleave and the level 50 Moon glove variants.

Dark Cleave was attractive because it had natural +4 LUK and +2% critical rate, with an eligible crafting recipe.

### Historical glove prices

| Tier | Weapon ATT | Critical rate |
|---|---:|---:|
| Lesser | 625k | 60k |
| Intermediate | 1.5m | 200k |
| Greater | 500k | 30k |
| Chaos | 5.8m+ | 55k |

### Weapon ATT options

| Build | Cost | Added WATK | Illustrative max range gain |
|---|---:|---:|---:|
| Three Lesser | 1.925m | +3 | +23.52 |
| Four Lesser | 2.550m | +4 | +31.36 |
| Five Lesser | 3.175m | +5 | +39.20 |
| Adaptive 5m strategy | 4.843m expected | +5.72 expected | +44.84 |

### Critical rate options

| Budget | Expected added critical rate |
|---|---:|
| 500k | 5.40% |
| 1m | 6.64% |
| 2m | 8.26% |
| 3m | 9.19% |
| 5m | 10.24% |

Critical rate scrolling was dramatically cheaper than WATK scrolling, but it doesn't directly increase the character-window damage range.

### Our mixed strategy

Use up to five Crit Chaos openers on clean Dark Cleaves.

- If Chaos succeeds, apply three guaranteed WATK scrolls and one guaranteed Crit scroll.
- If every opener fails, obtain a fresh glove and apply three WATK and two Crit Lesser scrolls.

| Result | Value |
|---|---:|
| Guaranteed added WATK | +3 |
| Chance of +5% added crit | 40.95% |
| Expected added crit | 3.23% |
| Expected cost | 2.414m |
| Maximum gross expenditure | 2.570m |

That was our compromise between raw damage and inexpensive critical-rate improvements.

Source: [Glove research](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/scrolling-ev/GLOVE_RESEARCH.md).

# 7. Black Green-Lined Shoes

You permanently locked this particular boot base.

Natural stats: +4 DEX, +4 avoidability, five slots, no natural speed. Historical base price 15k, assumed NPC recovery 4.2k.

| Scroll | Historical model price |
|---|---:|
| Speed Lesser | 15k |
| Speed Intermediate | 125k |
| Speed Greater | 7k |
| Speed Chaos | 29k |

### Our four main options

| Strategy | Added speed | Expected cost |
|---|---:|---:|
| Five Lesser | +5 guaranteed | 90k |
| Repeated Greater opener + four Lesser | +7 upon completion | 242.2k |
| Repeated Chaos opener + four Lesser | +8 upon completion | 481.1k |
| Adaptive 1m optimization | +8.66 expected | 974.3k |

The uncapped opener costs are expected renewal costs, not guaranteed maximum expenditures.

### Best practical 1m strategy

Up to 20 Chaos openers, followed by four Lesser on success, or five Lesser on a new fallback if all fail.

Chance of +8 speed: 87.84%
Guaranteed minimum: +5
Expected spend: 433.6k
Hard gross cap: 970k

However, when paired with White Napoleon's +3 natural speed, a +7 speed boot already supplies the ten equipment speed points needed to reach 140 speed with max Haste, assuming no other modifiers.

Therefore, **Greater-first boots became the more economical practical choice**.

### Double-Chaos strategy

You also asked whether we should apply a second Chaos if the first one fails without destroying the boots, then sell a second-slot success.

We calculated the break-even market resale price for a +4 speed boot with three unused slots:

**322,784 mesos**, assuming a 3% selling fee and 29k Chaos cost.

| Resale value | Marginal EV of second Chaos |
|---|---:|
| 200k | −11,910 |
| 300k | −2,210 |
| 350k | +2,640 |
| 400k | +7,490 |

We didn't establish a reliable sale price for that exact variant, so the second-Chaos strategy remained conditional.

Sources: [Boot optimization](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/level-50-equipment-upgrades/transcripts/2026-11-27-green-lined-1m-speed-optimization.md) and [Double-Chaos analysis](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/level-50-equipment-upgrades/transcripts/2026-11-27-second-chaos-resale.md).

# 8. Claw and hat

### Claw

You established a permanent 70k benchmark for guaranteed claw attack scrolls. We also found historical cheaper observations at 63k.

The later research compared these clean variants using seven Lesser scrolls at 63k each:

| Clean claw | Clean ATT | Finished ATT | Total modeled cost |
|---|---:|---:|---:|
| Adamantium Avarice | 29 | 36 | 518.8k |
| Blood Avarice | 30 | 37 | 491–541k |
| Dark Avarice | 30 | 37 | 661k |
| Steel Slain | 31 | 38 | 741k |
| Steel Slain | 32 | 39 | 1.080m |

We were also supposed to investigate +1/+2/+3 above-standard clean weapons, newer claws, and the two-handed weapon crafting catalyst.

The full original claw optimization was not recovered in the archive. The later comparison above was recovered, but I won't invent the missing earlier result.

### Dark Pilfer

Permanent hat base: level 40, natural +4 LUK, seven upgrade slots.

| Strategy | Result | Historical cost |
|---|---|---:|
| Seven HP Lesser | +70 HP | 50k |
| Seven accuracy Lesser | +7 accuracy | 113k |
| Four HP + three accuracy Lesser | +40 HP, +3 accuracy | **77k** |

We favored the mixed strategy for inexpensive utility, with pure accuracy scrolling being more relevant when accuracy becomes the limiting factor against higher-level monsters.

# 9. Scroll crafting catalysts

You explicitly established these permanent probability assumptions:

Intermediate: 75%
Greater: 20%
Chaos: 5%

No Lesser outcomes in our catalyst model. These are your chosen modeling probabilities, not confirmed official rates.

Separately, your estimated armor and weapon crafting catalyst stat outcomes were 15% positive, 25% negative and 60% neutral. We kept those distinct from scroll catalyst tier probabilities.

### The 12-catalyst Shoes Speed experiment

Our historical recipe assumptions were:

| Ingredient | Quantity per craft | Unit cost |
|---|---:|---:|
| Scroll Catalyst | 1 | 70k |
| Amethyst | 3 | 1k |
| Fragment of Magic | 10 | 170 |
| Parchment | 1 | 500 |
| Crafting fee | — | 10k |
| **Total** | | **85,200** |

The archived 12-craft experiment produced:

| Output | Count |
|---|---:|
| Intermediate | 9 |
| Greater | 2 |
| Chaos | 1 |
| Lesser | 0 |

Total cost: **1,022,400 mesos**.

At our historical modeled sale prices and after a 3% fee, projected profit was **79,520 mesos**, or 7.78%.

We also compared Gloves Crit, Earring LUK and Shoes Speed production for resale. Gloves Crit generally had higher projected profit per catalyst, while Shoes Speed had better modeled liquidity.

Shoe Jump was explicitly removed from the catalyst crafting comparison. Gloves Accuracy was subsequently excluded from that shortlist as well.

Source: [Catalyst research and experiments](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/scrolling-ev/CATALYST_RESEARCH.md).

# 10. Our latest practical equipment allocation

This was the later, more cost-conscious package from November 27. It moved away from spending the entire 5m on expensive high-stat gambles.

| Equipment | Strategy | Expected cost |
|---|---|---:|
| Dark Pilfer | Four HP, three accuracy Lesser | 77k |
| Pansy Earrings | Five LUK Lesser | 220k |
| White Napoleon | Five LUK Lesser | 542.5k |
| Female Dark Shadow top/bottom | Fourteen HP Lesser combined | 236.7k |
| Black Green-Lined Shoes | Capped Greater speed opener + Lesser | 214.9k |
| 31 ATT Steel Slain | Seven ATT Lesser | 741k |
| Gloves | Deferred pending optimal allocation | — |
| **Total** | | **2,032,112** |

Original 5m capital allocation: 40.6% spent
Expected expenditure: 2.032m
Expected remaining capital: 2.968m

Modeled package stats, excluding gloves:

Equipment LUK: 23
Claw ATT: 38
Equipment HP: 180
Equipment DEX: 4
Speed: 8–10
Accuracy: 7

This was our latest recovered practical recommendation, not a proven globally optimal 5m build.

Source: [November 27 personal-use equipment deep dive](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/level-50-equipment-upgrades/transcripts/2026-11-27-personal-use-deep-dive.md).

---

## Memory recovery status

I successfully recovered the earring, overall, cape, glove, boot, catalyst, hat and later claw research from our actual GitHub files.

I also recovered your permanent equipment locks, the mandatory failed-earring NPC rule, the 100-earring experiment, the 12-catalyst experiment, the double-Chaos analysis and our later changes to the optimization objectives.

The original final all-slot 5m optimization and portions of the original claw research remain missing from the archive. All prices above are historical. Under our latest established workflow, actionable new calculations require authenticated HeneFM quotes rather than cached search prices.

**No need to rebuild the completed research.** This response recovers our existing work; it does not introduce a new optimization or price update. This exchange itself has not yet been committed to GitHub.

## Archive boundary

The preceding statement about the exchange not yet being committed is historical dialogue; this archive now preserves that reply. Next conversation turn begins in level-50-equipment-upgrades/transcripts/2026-11-30-functional-alerts-exchange.md.
