# NX unified ranking methodology v2 — functional competition implemented — December 3, 2026
User verbatim: great, implement this into our analysis method
Prewrite main b8ea4d45ae1b9dca74d6ae12772ad7d48cda828a, independently verified by raw ref and branch endpoints. Append-only; this is the operative supplement to 2026-12-03-nx-unified-long-hold-methodology-and-recovery-supplement.md and 2026-12-03-nx-functional-slot-competition-supplement.md. Preserve all original records. The user approved incorporating functional competition, not specific numerical subweights or calibration; below are explicit provisional defaults. No fresh HeneFM data, no full investment ranking, no actual return forecast.

## Scoring contract (100 total)
30 rarity-adjusted observed adoption, 25 measured stock-flow/consumption, 20 valuation/downside, 15 forward audience/substitute resilience, 10 exit liquidity. Split 15 into 5 structural slot density, 6 forward direct-substitute release pressure, 4 future reachable audience/compatibility. Do not subtract an additional clothing or class penalty, multiply observed wearer counts by eligible fraction, count complementary separates as direct substitutes, or reuse quick-flip ROI. Pure fundamental index uses adoption 30, stock-flow 25 and resilience 15; exclude valuation and exit. With all components known divide by 70 and multiply by 100 for pure score. Otherwise report intervals on 70-point denominator and coverage, not a definitive rank.

## Structural density (5 points, actual implementation)
Use archived 376 distinct crate designs across 8 rotations (slot census in preceding supplement); include focal item consistently, density measures catalog alternatives per nominal cosmetic position, not actual stock, current availability, equal desirability or sales. Non-clothing use slot count D. Clothing: D=(58+56+46)/(2-f)=160/(2-f), f share of clothing users choosing overalls, unknown. Default illustrative f=0.5; show f=0 and 1 bounds (D=80 to160). Overall competes with overall and a top/bottom outfit; top competes with other tops and overalls, bottom competes with other bottoms and overalls. Opposite separate is complementary. 2,576 theoretical top/bottom pairs are NOT 2,576 direct substitutes; do not use product count as score. Independent face/eye/glove/cape slots complement body clothes. Keep ring effects separate; ring score NA until actual effect slot/capacity and scope validated. Earrings outside BF.
Convert D into S=clamp(100*ln(160/D)/ln(160/13),0,100), contribution=0.05*S. Anchors 13 and160 fixed at this catalog version, log scale deliberately compresses large counts; proposed modeling choice, not calibrated price effect. Update catalog on new rotation, retain dated historical scores and fixed anchors for comparison. Count direct/transparent cosmetics separately when verified and adjust density scope consistently; currently crate-only. At f=.5 clothing scores 0.81/5, interval 0.00–1.38; eyes and face 5/5, gloves 4.85, capes 4.14, weapons 3.62, shoes 2.76, hats 1.43. This baseline is calculated for 48/50; both rings NA, not zero. No claim of 48 complete rankings.

## Forward direct-substitute pressure (6 points)
For each candidate i and horizon h=14 or30 days, inventory all active, retired-but-tradable, announced and potential substitute releases; store exact IDs, slot and function, release timing, pull odds, compatible weapon/gender flags, style overlap, relative attainable price, and availability. Distinguish structural count from incremental new/reissued supply. For observed upcoming or active crate j, normalized release exposure E(i,h)=sum over its substitutes of p_j * o_ij * a_ij * v_ij * b_j(h), with p_j probability fraction, o=style/function overlap (0 none,0.5 partial,1 close), a=compatible audience overlap (0–1, not candidate's historical wearer penalty), v=price overlap (0–1, from dated HeneFM price bands), b=expected crate openings relative to reference exposure over horizon (scenario, not actual known count). Sum across crates; account for alternate acquisition channels separately. If missing inputs, use explicit lower/upper scenario bounds or NA; no unknown-as-zero. Assign higher 0–100 cross-sectional midrank percentile to lower pressure only when comparable evidence across candidates; contribution 0.06*S_forward. Without complete comparable evidence, leave score unmeasured. Same-slot Pink Angel counts below are broad diagnostics only; 27 clothing-family items do not all directly replace a given top or bottom. Eye count zero is confirmed for this rotation, not zero future competition. Direct old alternatives matter for current substitution landscape; new production enters forward pressure, avoid counting the same static density again. Classify visual similarity with documented reasons, preferably independent checks; do not assert actual substitution elasticity.

## Future audience (4 points)
Measure future compatible reachable cohort with verified actual equipment flags, not gender preferences as restrictions. Universal compatible covers 100% on technical dimension; Blazing Sword historical core ordinary weapon audience proxy 34.30%, top500 27.2%, broader scenario 47.56%, none exact. Report actual observed wear/pull unchanged, conditional within-eligible adoption separately. For class/weapon-only restrictions, technical eligibility may inform future expansion as separate measure. Score 0–100 from verified reachable share, or bound under explicit proxy scenarios; unverified flags or cohort NA. Qualitative design/gender preference and set complementarity reported with evidence, not counted again as direct penalty. Avoid duplicate compatibility effect between audience size and substitute overlap: overlap is conditional on candidate eligible audience. Contribution 0.04*S_audience. A universal item with broad technical compatibility need not have broad aesthetic demand.

## All-50 structural implementation
Catalog count is functional total including focal item. Pink Angel column is broad category count, not verified pairwise competitors. Structural contribution only, maximum 5 points out of 100. Clothing midpoint conditional on f=.5, interval from f=0–1. Ring NA. Existing adoption, stock-flow, prices, risk and liquidity remain separate.
| Item | ID | Slot | Functional designs | Pink Angel broad count | Structural points /5 (base) | Structural sensitivity /5 |
|---|---|---|---:|---:|---:|---:|
| Dark Musician Scarf | 1107024 | Cape | 20 | 2 | 4.14 | 4.14–4.14 |
| Chained Princess Chain | 1107025 | Cape | 20 | 2 | 4.14 | 4.14–4.14 |
| Alien Mug | 1702242 | Weapon | 26 | 2 | 3.62 | 3.62–3.62 |
| Slime Stick | 1702130 | Weapon | 26 | 2 | 3.62 | 3.62–3.62 |
| Strawberry Basket | 1702225 | Weapon | 26 | 2 | 3.62 | 3.62–3.62 |
| Chained Princess Coat | 1057124 | Overall | 160 | 27 | 0.81 | 0.00–1.38 |
| Blazing Sword | 1702024 | Weapon | 26 | 2 | 3.62 | 3.62–3.62 |
| Frog Label Ring | 1112144 | Ring | NA | NA | NA | NA |
| Elizabeth Fan | 1702052 | Weapon | 26 | 2 | 3.62 | 3.62–3.62 |
| Blush | 1017054 | Face accessory | 13 | 2 | 5.00 | 5.00–5.00 |
| Maid Headband | 1007514 | Hat | 78 | 9 | 1.43 | 1.43–1.43 |
| Aviator Shades | 1027095 | Eye accessory | 13 | 0 | 5.00 | 5.00–5.00 |
| Frog Word Bubble Ring | 1112259 | Ring | NA | NA | NA | NA |
| Butterfly Ball Mask | 1027050 | Eye accessory | 13 | 0 | 5.00 | 5.00–5.00 |
| Love Gloves | 1087038 | Gloves | 14 | 2 | 4.85 | 4.85–4.85 |
| Dark Musician Coat | 1057105 | Overall | 160 | 27 | 0.81 | 0.00–1.38 |
| Cat Lolita Cape | 1107023 | Cape | 20 | 2 | 4.14 | 4.14–4.14 |
| Dark Musician Headphones | 1007157 | Hat | 78 | 9 | 1.43 | 1.43–1.43 |
| Yellow Shades | 1027002 | Eye accessory | 13 | 0 | 5.00 | 5.00–5.00 |
| Chained Princess Face Accessory | 1027081 | Eye accessory | 13 | 0 | 5.00 | 5.00–5.00 |
| Maid Dress | 1057209 | Overall | 160 | 27 | 0.81 | 0.00–1.38 |
| Slime Hair Pin | 1007324 | Hat | 78 | 9 | 1.43 | 1.43–1.43 |
| Dark Musician Shoes | 1077152 | Shoes | 40 | 6 | 2.76 | 2.76–2.76 |
| 80's Knit Pullover | 1047213 | Top | 160 | 27 | 0.81 | 0.00–1.38 |
| Elizabeth Gloves | 1087028 | Gloves | 14 | 2 | 4.85 | 4.85–4.85 |
| Chained Princess Ribbon | 1007190 | Hat | 78 | 9 | 1.43 | 1.43–1.43 |
| Mushroom Hair Pin | 1007325 | Hat | 78 | 9 | 1.43 | 1.43–1.43 |
| Pierced Apple | 1007431 | Hat | 78 | 9 | 1.43 | 1.43–1.43 |
| Chained Princess Shoes | 1077153 | Shoes | 40 | 6 | 2.76 | 2.76–2.76 |
| Hip Hop Sweats | 1057291 | Overall | 160 | 27 | 0.81 | 0.00–1.38 |
| Little Red Riding Dress | 1057229 | Overall | 160 | 27 | 0.81 | 0.00–1.38 |
| Elizabeth Dress | 1057218 | Overall | 160 | 27 | 0.81 | 0.00–1.38 |
| Red Hood Bandana | 1007212 | Hat | 78 | 9 | 1.43 | 1.43–1.43 |
| Elizabeth Hat | 1007208 | Hat | 78 | 9 | 1.43 | 1.43–1.43 |
| Pink Pop Suit | 1057101 | Overall | 160 | 27 | 0.81 | 0.00–1.38 |
| Fluffy Cat Hood | 1007223 | Hat | 78 | 9 | 1.43 | 1.43–1.43 |
| Cat Lolita Gloves | 1087069 | Gloves | 14 | 2 | 4.85 | 4.85–4.85 |
| Cat Lolita Shoes | 1077223 | Shoes | 40 | 6 | 2.76 | 2.76–2.76 |
| Fluffy Cat Outfit | 1057253 | Overall | 160 | 27 | 0.81 | 0.00–1.38 |
| Maid Shoes | 1077082 | Shoes | 40 | 6 | 2.76 | 2.76–2.76 |
| Lucia Hat | 1007641 | Hat | 78 | 9 | 1.43 | 1.43–1.43 |
| Lucia Cape | 1107022 | Cape | 20 | 2 | 4.14 | 4.14–4.14 |
| Lucia Outfit | 1057431 | Overall | 160 | 27 | 0.81 | 0.00–1.38 |
| Black Skull Hooded Vest | 1047165 | Top | 160 | 27 | 0.81 | 0.00–1.38 |
| Red Ribbon Shoes | 1077090 | Shoes | 40 | 6 | 2.76 | 2.76–2.76 |
| Lucia Shoes | 1077092 | Shoes | 40 | 6 | 2.76 | 2.76–2.76 |
| Low-Rise Ripped Jeans | 1067137 | Bottom | 160 | 27 | 0.81 | 0.00–1.38 |
| Rabbit Top | 1047272 | Top | 160 | 27 | 0.81 | 0.00–1.38 |
| Funky Xylophone Leggings | 1067195 | Bottom | 160 | 27 | 0.81 | 0.00–1.38 |
| Rabbit Bottom | 1067197 | Bottom | 160 | 27 | 0.81 | 0.00–1.38 |

## Missing evidence and ranking output
At each horizon report pure fundamental score interval, price-adjusted score interval, downside risks, measured weight coverage, provenance/confidence, scenario net returns after fees, and all named close substitutes. If score component unknown, add its weight to upper bound only and do not renormalize; for structural clothing range use endpoints in score interval even if conditional midpoint shown. Distinguish structural model evidence from empirically measured data. Sensitivity: compare 15% resilience default with alternate 10% and20% (shift difference from adoption, explicitly report weights), within 15 test structural 3/5/7 points while offsetting forward 8/6/4 and holding audience4. Retain provisional assumptions until calibrated to historical cohorts. Test predictive value on older rotations at same age while controlling pull, price, inflation and listing contraction; archive unusually uniform secondary return warning. No claims that catalog count alone implies appreciation.

## Validation
Machine parsed 50 unique IDs from master derived index, slot mapped from equipment ID prefix and verified aggregate count: {"Cape":4,"Weapon":5,"Overall":9,"Ring":2,"Face accessory":1,"Hat":10,"Eye accessory":4,"Gloves":3,"Shoes":6,"Top":3,"Bottom":3}; 48 structural scores present, 2 NA rings. Formula checks: monotonic, bounded 0–100, D=13 yields100, D=160 yields0, clothing sensitivity increasing with overall share in density and decreasing in score. Pure and full score weight sums 70 and100; resilience 5+6+4=15. No new runtime software or trading automation, no new prices or live bind counts. Recovery coverage unchanged: AGENTS next91, LATEST86, historical updater line1. Current user message exact; assistant content structured methodology rather than full verbatim response. Existing files untouched.