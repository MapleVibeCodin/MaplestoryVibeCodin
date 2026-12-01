# December 1 crafting conversation archive

Scope: visible project exchanges following the fresh recovery checkpoint e11fe29b821d7488253e6772af144d5bc2f301c6. Existing research summaries remain untouched. User typed messages are reproduced verbatim below. Assistant prose and ordinary tables are transcribed from visible replies; interactive displays are represented by their default values or formulas, and citations are represented by the source records, not the original UI. Raw uploaded screenshots, image widgets, tool internals, collapsed commentary and the pre-recovery assistant response are not reproduced. This is not a complete verbatim export of all account history.

## Exchange 1
User:
cheapest way to get from 8  to 9 weaponcrafting

Assistant:
**Craft Screws using Iron Hog's Metal Hooves.** This is the cheapest reliable way I found to level Weaponcrafting from 8 to 9 in MapleStory Classic World. You can potentially make a small profit.

Level 8 → 9 requires **2,214 crafting EXP**, assuming you're starting at 0% mastery. Your character must be at least level 45.

Level 5 Screw recipe
Materials per craft: 10 Iron Hog's Metal Hooves
Output per craft: 3 Screws
Mastery EXP: 15
Crafting fee: 0 mesos

Total required from 0% mastery

| | Quantity |
|---|---:|
| Crafts | 148 |
| Metal Hooves | 1,480 |
| Screws produced | 444 |
| Mastery gained | 2,220 |

## Current HeneFM prices

| Item | Lowest listing | 24h average sold |
|---|---:|---:|
| [Iron Hog's Metal Hoof](https://henefm.com/items/4000023) | 45 | 51 |
| [Screw](https://henefm.com/items/4003000) | 130 | 169 |

**Cheapest hoof listing found:**

- Seller: AZ887
- Channel 40, FM 18
- Price: 45 mesos each
- Stock: 2,400

That's enough to complete the entire level for **66,600 mesos upfront**, before reselling the Screws. The listing may sell before you arrive.

## Profit or loss after reselling

Assuming you buy all the hooves at 45 mesos each and pay a 3% selling fee:

| Screw selling price | Net profit/loss |
|---:|---:|
| 145 | −4,151 |
| 150 | −1,998 |
| 155 | +155 |
| 160 | +2,309 |
| 169 | +6,185 |
| 180 | +10,922 |

**Break-even selling price: 155 mesos per Screw.**

[Interactive Weaponcrafting cost calculator: mastery 0–99%; hoof price default 45, screw price default 160. Crafts = ceil(2214*(1-mastery/100)/15); upfront = crafts*10*hoof; profit = crafts*3*screw*.97-upfront.]

Players on Reddit also recommend crafting Screws from Iron Hog hooves for inexpensive mastery. However, I haven't found a firsthand report specifically documenting the entire level 8–9 progression using this recipe. Test one craft to confirm you still receive 15 mastery before purchasing in bulk.

**My recommendation:** Buy hooves at 45 or less, craft Screws, and list them at 160–165. Don't waste money crafting weapons or using catalysts solely to gain mastery.

[Research saved and verified on GitHub](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/checkpoints/2026-12-01-weaponcrafting-8-to-9-hoof-screws.md).

## Exchange 2
User:
do the scroll crafting with catalyst again, best item?

Assistant:
**Shoes Speed is my pick for repeatable crafting profit. Gloves Crit Rate is better for profit per catalyst, but Shoes Speed requires less capital and has a much larger market.**

I've recovered our previous catalyst model and kept Shoes Jump excluded, as requested.

## Updated catalyst crafting comparison

Using your established probabilities of 75% Intermediate, 20% Greater and 5% Chaos, a 3% selling fee, and a catalyst purchase price of 70k.

| Scroll | Cost/craft* | Expected net profit | ROI |
|---|---:|---:|---:|
| Gloves Crit Rate | 120.4k | **47.0k** | 39.1% |
| Shoes Speed | 85.9k | **43.0k** | 50.0% |
| Earring LUK | 104.9k | **26.9k** | 25.7% |

*Material costs carried forward from our previous research. Output values use retrieved HeneFM 24-hour average sales; the complete three-price valuation has not yet been verified.

[Bar display of 47.0k, 43.0k, 26.9k.]

## Refreshed HeneFM selling prices

| Scroll | Intermediate | Greater | Chaos |
|---|---:|---:|---:|
| Gloves Crit Rate | 212k | 47.4k | 81.4k |
| Shoes Speed | 172k | 7.5k | 47k |
| Earring LUK | 141.7k | 57.4k | 364k |

The Shoes Speed Intermediate selling average is substantially higher than our previous November 25 benchmark of 130.4k. That makes the recipe much more attractive now.

## 12-catalyst batch — updated material costs

After checking additional material prices and the newer Shoes Speed Greater quote:

| Metric | Shoes Speed | Gloves Crit | Earring LUK |
|---|---:|---:|---:|
| Arcforge required | 6 | 9 | 8 |
| Total investment | 1.040m | 1.468m | 1.281m |
| Expected profit | **512k** | **541k** | **301k** |
| ROI | **49.2%** | 36.9% | 23.5% |
| Modeled loss probability | 1.39% | 1.39% | 4.73% |
| Intermediate sales/day | 386 | 119 | 1,225 |
| Estimated batch clearance* | 2.2h | 7.3h | 5.2h |

*Assuming you capture 25% of market demand. Not measured selling times. Loss probabilities assume our provisional catalyst odds and fixed prices.

## Shoes Speed shopping list

[Interactive calculator, defaults 12 crafts, catalyst 70000; per craft 1 catalyst, 3 amethyst at 1500, 10 fragments at 170, 1 parchment at 500, fee 10000. Cost n*(16700+catalyst); expected net sales n*129368.9; profit net-cost.]

## Recommended selling prices

| Shoes Speed | List at |
|---|---:|
| [Intermediate](https://henefm.com/items/2040705) | 169,999 |
| [Greater](https://henefm.com/items/2040706) | 7,499 |
| [Chaos](https://henefm.com/items/2040707) | 45,999 |

At these more aggressive selling prices, your expected profit is approximately **40.7k per craft**.

I would prioritize buying catalysts below 75k and repeatedly crafting Shoes Speed in batches of 10–20. The mathematical break-even catalyst price is approximately 112.7k using average sold prices, but buying that high leaves no margin for risk.

This is a refreshed comparison of our three previous finalists, not a complete new audit of every craftable scroll. Some market snapshots differ in age, and the full three-price median calculation remains outstanding.

[Research saved and verified on GitHub](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/scrolling-ev/2026-12-01-catalyst-refresh-speed-crit-luk.md).

## Exchange 3
User:
what if i get everything at average value?

Assistant:
Buying everything at the **24-hour average sold price**, rather than sniping cheap materials, significantly reduces the profit.

The biggest change is the catalyst itself. HeneFM now shows an average of **96,200 mesos**, with the cheapest listing at 97,900. That's 26,200 more per craft than our previous 70k assumption.

## Profit using average prices for everything

| Metric | Shoes Speed | Gloves Crit | Earring LUK |
|---|---:|---:|---:|
| Catalyst | 96,200 | 96,200 | 96,200 |
| Other materials + fees | 15,662 | 52,257 | 36,762 |
| Total cost/craft | 111,862 | 148,457 | 132,962 |
| Expected net revenue | 129,495 | 167,374 | 132,022 |
| **Profit/craft** | **17,633** | **18,917** | **−940** |
| ROI | **15.76%** | 12.74% | −0.71% |

Sources: HeneFM material and scroll prices.

## Catalyst price sensitivity

[Interactive calculator: catalyst 60k–120k, default 96200, step100. Batch quantities 12,20,50,100. Each item net/base values: Speed 129495/15662, Crit 167373.5/52257, LUK 132021.85/36762. Profit=(net-base-catalyst)*n; investment=(base+catalyst)*n; ROI=(net-base-catalyst)/(base+catalyst).]

## Risk with 12 catalysts

| Metric | Shoes Speed | Gloves Crit | Earring LUK |
|---|---:|---:|---:|
| Investment | 1.342m | 1.781m | 1.596m |
| Expected profit | 211.6k | 227k | −11.3k |
| Chance of losing money | 15.69% | 15.69% | 57.27% |

## Maximum catalyst purchase prices

| Target | Shoes Speed | Gloves Crit | Earring LUK |
|---|---:|---:|---:|
| Break even | 113,833 | 115,117 | 95,260 |
| 10k profit/craft | 103,833 | 105,117 | 85,260 |
| 20k profit/craft | 93,833 | 95,117 | 75,260 |
| 30k profit/craft | 83,833 | 85,117 | 65,260 |

**I'd still craft Shoes Speed.** The higher ROI, lower capital requirement and faster turnover outweigh the additional 1,284 mesos per craft from Gloves Crit.

All calculations use our assumed 75/20/5 catalyst probabilities and 3% selling fee. Prices are reported 24-hour sales averages, not guaranteed execution prices; the parchment snapshot is from yesterday.

[Saved and verified on GitHub](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/scrolling-ev/2026-12-01-catalyst-all-average-prices.md).

## Exchange 4
User:
[https://henefm.com/items/1472017](https://henefm.com/items/1472017)
[https://henefm.com/items/1472016?back=%2F%3Fsort%3Dlistings%26q%3Davarice%26page%3D1](https://henefm.com/items/1472016?back=%2F%3Fsort%3Dlistings%26q%3Davarice%26page%3D1)
[https://henefm.com/items/2044702](https://henefm.com/items/2044702)
[https://henefm.com/items/1472015](https://henefm.com/items/1472015)

Assistant:
I've checked all four HeneFM links.

## Current prices

| Item | Lowest listed | 24h average sold |
|---|---:|---:|
| [Dark Avarice](https://henefm.com/items/1472017) | 70k | 83.9k |
| [Adamantium Avarice](https://henefm.com/items/1472016) | 65k | 67.5k |
| [Blood Avarice](https://henefm.com/items/1472015) | 25k | 33.8k |
| [Claw Attack Greater](https://henefm.com/items/2044702) | 89.7k | 96.3k |

## Claw differences

Dark Avarice
29 ATT · +1 Critical Damage · 7 slots

Adamantium Avarice
29 ATT · +1 Critical Rate · 7 slots

Blood Avarice
29 ATT · +1 Accuracy · 7 slots

[Item sprite images omitted.]

## If you're planning to gamble with 10% scrolls

The Greater scroll gives **+4 weapon attack**, with a 10% success rate and no destruction on failure.

Assuming we buy clean average-stat claws, apply one Greater, NPC the failures and retain the successes:

| Metric | Dark | Adamantium | Blood |
|---|---:|---:|---:|
| Average base cost | 83.9k | 67.5k | 33.8k |
| Scroll cost | 96.3k | 96.3k | 96.3k |
| NPC recovery | 12.5k | 12k | 12k |
| Expected cost per successful opener | 1.690m | 1.530m | **1.193m** |
| Successful result | 33 ATT | 33 ATT | 33 ATT |
| Slots remaining | 6 | 6 | 6 |

**Blood Avarice is the cheapest gambling base.** Adamantium would be more interesting if the critical-rate bonus commands a sufficiently higher resale price.

These are expected production costs, not confirmed resale profits. We'd need to compare historical sales of the successful 33 ATT, six-slot versions to determine which is actually the most profitable to scroll.

## Exchange 5
User:
im going to be making my own claws, best to make?

Assistant:
**Adamantium Avarice is the best of the three to craft.** However, if you're making claws specifically to gamble with 10% attack scrolls, there is a much cheaper approach: make Steel Avarice at level 8, or buy cheap clean Steel Avarices and upgrade them at level 9.

The November 18 patch significantly increased the crafting fees for upgraded Avarices to 40–45k. Older guides showing 1–2k fees are outdated.

## 1. Crafting from scratch

All three upgraded claws require one Steel Avarice.

| Steel Avarice materials | Quantity | Average unit price | Total |
|---|---:|---:|---:|
| Bronze Ingot | 4 | 273 | 1,092 |
| Iron Ingot | 4 | 1,400 | 5,600 |
| Processed Leather | 60 | 502 | 30,120 |
| Screw | 24 | 170 | 4,080 |
| Crafting fee | | | 11,500 |
| **Total** | | | **52,392** |

| | Blood | Adamantium | Dark |
|---|---:|---:|---:|
| Steel Avarice | 52,392 | 52,392 | 52,392 |
| Additional materials | 1,155 | 1,585 | 24,500 |
| Upgrade fee | 40,000 | 40,000 | 45,000 |
| **Full crafting cost** | **93,547** | **93,977** | **121,892** |
| Clean average sold | 30,700 | 67,200 | 81,300 |
| Profit after 3% fee | −63,768 | −28,793 | −43,031 |

None of the three is profitable to craft from scratch and sell at standard stats.

## 2. Buy Steel Avarice and upgrade it yourself

I found clean 28 ATT Steel Avarices listed at **23,500 mesos**, with 113 clean copies listed across the market. That's considerably cheaper than crafting them.

| | Blood | Adamantium | Dark |
|---|---:|---:|---:|
| Purchased Steel Avarice | 23,500 | 23,500 | 23,500 |
| Upgrade materials | 1,155 | 1,585 | 24,500 |
| Crafting fee | 40,000 | 40,000 | 45,000 |
| **Total cost** | **64,655** | **65,085** | **93,000** |
| Clean resale profit | −34,876 | +99 | −14,139 |

Adamantium is effectively break-even, even without getting an above-average roll.

## 3. Crafting with a weapon catalyst

The potential upside is in producing above-average clean claws.

Current HeneFM asking prices, with all seven slots remaining:

| Clean attack | Steel | Blood | Dark |
|---|---:|---:|---:|
| 28 ATT | 23.5k | 14.4k | 25k |
| 29 ATT | 35k | 23.9k | 70k |
| 30 ATT | 88.9k | 99k | 200k |
| 31 ATT | 350k | — | 555.6k |
| 32 ATT | — | — | 1.35m |

Dark Avarice has an attractive upside, but weapon catalyst probabilities are not verified. One Reddit player reported eight level-40 claw crafts with catalysts: six unchanged and two below-average results.

Do not apply our scroll catalyst's 75/20/5 probabilities to weapon catalysts.

## 4. Crafting and gambling with 10% scrolls

Using the updated Greater scroll average of 101,600 mesos and NPCing failed openers:

| Self-crafted claw | Successful ATT | Expected net cost per success |
|---|---:|---:|
| Steel | 32 | 1.436m |
| Blood | 33 | 1.843m |
| Adamantium | 33 | 1.848m |
| Dark | 33 | 2.122m |

All successful claws retain six upgrade slots.

## What I would make

- **For ordinary crafting:** Adamantium Avarice.
- **For catalyst gambling:** Dark Avarice has interesting upside, but I'd need better roll-probability evidence before committing to bulk crafting.
- **For inexpensive 10% scrolling:** Steel Avarice purchased clean from FM.

If you're determined to manufacture your own claws from raw materials, Adamantium offers the best balance of production cost, critical rate and resale value among the three upgraded Avarices. It still loses money at standard resale prices.

[Saved research to GitHub](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/scrolling-ev/2026-12-01-avarice-crafting-costs.md).

## Exchange 6
User:
[Eight image attachments: six crafting chat screenshots and two market alerts, see source record. Raw images intentionally not published.]
set this as the sell price :
Dark avarice (average attack, 6 slots) = 44k
Blood avarice (aerage attack, 6 slots) = 15k 
ADamantine Avarice (avg attack, 6 slots) = 30k 
Also sent the screenshots of  12 crafts, tell me results

Assistant:
## 12 Shoes Speed catalyst crafts — results

After reviewing the six crafting screenshots and accounting for overlapping chat logs, my reconstruction is **9 Intermediate and 3 Greater scrolls**.

Total crafts: 12
Arcforge mastery gained: +720

| Tier | Quantity | Actual | Our model |
|---|---:|---:|---:|
| Intermediate | 9 | 75% | 75% |
| Greater | 3 | 25% | 20% |
| Chaos | 0 | 0% | 5% |
| Lesser | 0 | 0% | 0% |

Your Intermediate rate matches our assumed probability exactly. Getting zero Chaos in 12 attempts is not unusual: there's a 54% chance of that happening under our 5% Chaos assumption.

The screenshots overlap, so the result is a reconstruction using your stated total of 12 crafts, rather than 12 independently numbered records.

## Estimated profit

Using our last HeneFM average selling prices:

| Scroll | Quantity | Unit value | Total |
|---|---:|---:|---:|
| Intermediate | 9 | 172,000 | 1,548,000 |
| Greater | 3 | 10,100 | 30,300 |
| **Gross revenue** | **12** | | **1,578,300** |
| Selling fee (3%) | | | −47,349 |
| **Net revenue** | | | **1,530,951** |

### Your profit depending on catalyst purchase price

Using the previous average material cost of 15,662 per craft, excluding catalysts:

| Catalyst cost | Total investment | Estimated profit |
|---:|---:|---:|
| 65k | 967,944 | **563,007** |
| 70k | 1,027,944 | **503,007** |
| 80k | 1,147,944 | **383,007** |
| 90k | 1,267,944 | **263,007** |
| 96.2k | 1,342,344 | **188,607** |
| 100k | 1,387,944 | **143,007** |

Actual profit depends on your purchase costs and completed sales.

## Materials consumed

| Material | Quantity |
|---|---:|
| Scroll Crafting Catalyst | 12 |
| Amethyst | 36 |
| Fragment of Magic | 120 |
| Processed Parchment | 12 |
| Crafting fees | 120,000 mesos |

## Avarice — permanent calculation prices

I've saved your specified resale prices for average-attack claws with six remaining slots.

| Claw | Fixed selling price | Net after 3% fee |
|---|---:|---:|
| Dark Avarice | 44,000 | 42,680 |
| Blood Avarice | 15,000 | 14,550 |
| Adamantium Avarice | 30,000 | 29,100 |

These will be used as failed-opener recovery values in future claw scrolling calculations, instead of NPC prices. They do not apply to successful +4 ATT claws.

Both the resale prices and your 12-craft results have been [saved and verified on GitHub](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/scrolling-ev/2026-12-01-avarice-failed-opener-prices-and-12-speed-crafts.md).

I'll keep your actual catalyst results separate from our theoretical 75/20/5 probability model so we can build a larger sample over time.

## Exchange 7
User:
ok now update everything onto the github

[This archive is the response action. The final confirmation has not yet been emitted at time of writing.]

## Preservation notes
All previous assistant numerical claims above are historical, not automatically validated by transcription. In particular, the earlier clean-claw NPC-opening estimates in exchange 4 should be recalculated under the latest user-fixed recovery values. See new handoff for corrected scenario. Original sourcing lives in the five research records; no new market lookup in this archive turn. User's unrelated market-alert screenshots contained Skull Shield W.DEF152 +2, 25k ask, 23.5k estimated profit, about5h, CH12 FM7; Squishy Shoes W.DEF16 -2, DEX2 +1, 90k ask, 21.5k estimated profit, about24h, CH2 FM15. These are historical alert displays, not confirmed sales. Seller handles intentionally omitted in this supplemental summary. Raw screenshots remain outside public repository.
