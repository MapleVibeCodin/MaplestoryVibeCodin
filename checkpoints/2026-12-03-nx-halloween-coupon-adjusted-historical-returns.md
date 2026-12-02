# Halloween historical coupon-adjusted analysis — Dec 3 2026
User verbatim: ok lets do next
Prewrite main ac34138c61f125e5f97f9cb75aecaa11e2a6e33f verified via ref and branch. Reused pinned full data blobs 13c7ac37950d557729c991ad97e92769edd6baf9, 5fd590a10bafbabf09d4cdaa35988ac22d2a74f9, dcbc32bd23a89c6f96986869669acb4ee22250d3, 86839cc9764c96692d03ef4334289958f9c639ae; prior Founder/Grand Launch results. No repeat collection. All 50 catalog rewards and 50 wearer counts, pull rates newly confirmed via https://gms-hub.com/en/tools/drop-rate/ Halloween table (9x1%,31x2%,2x2.5%,8x3%, sum100). Dates, price, expiry, stamp eligibility, compatibility corroborated https://ms-classic.com/fashion/crates/halloween-mystery-fashion-crate and https://mapleclassic.wiki/wiki/Update%3A28_October_2026_Cash_Shop_Update. Same premium4900 NX/49k bundle/7d as BF, equal daily NX spend modeled35.714% standard crate volume; real openings unknown. Evil Skull/Cat Soul any weapon; Witch's Broomstick spear/polearm; Glowing Pumpkin Basket all listed ordinary weapon types. Actual Halloween gameplay event continued until Nov18, seasonal demand possible not measured. No exact-name overlap with catalog, Skull Shirt Tania versus Skull T-Shirt Halloween distinct catalog entries (https://mscwmegaphone.com/fashion/items/skull-shirt and /skull-t-shirt), do not assert identical ID or true rerelease. 
Historical secondary daily sold medians both item and coupon, .97*(P1/P0)/(C1/C0)-1. Windows Nov11–25 14d, Nov11–Dec1 20d, Nov4–Dec1 27d from sale removal, Nov4–18 14d from sale removal. 30d cutoff future Dec11. Three-day daily NX-equivalent median (>=2 valid days) Nov11–13 versus Nov25–27 or Nov29–Dec1. No pooled median, no true primary HeneFM sold history, no actual new acquisition. Later wear counts descriptive and lookahead, no causal prediction. 
## Derived stats
```json
{
  "coupon": {
    "11-04": 74999,
    "11-11": 80000,
    "11-18": 99999,
    "11-25": 124999.5,
    "12-01": 133166
  },
  "heneCoupon": {
    "nov11": 84499.5,
    "dec1": 149999
  },
  "rates": {
    "sum": 100,
    "counts": {
      "1": 9,
      "2": 31,
      "3": 8,
      "2.5": 2
    }
  },
  "stats": {
    "r14": {
      "n": 48,
      "nom": 0.9045718104129169,
      "adj": 0.2189308343876043,
      "net": 0.1823629093559762,
      "positive": 43
    },
    "r20": {
      "n": 42,
      "nom": 1.2178488095238094,
      "adj": 0.3323814244019101,
      "net": 0.29240998166985277,
      "positive": 39
    },
    "r27": {
      "n": 42,
      "nom": 1.9167372861718175,
      "adj": 0.642704442016732,
      "net": 0.5934233087562302,
      "positive": 41
    },
    "r14sale": {
      "n": 47,
      "nom": 1.892842857142857,
      "adj": 1.169624910677678,
      "net": 1.1045361633573476,
      "positive": 47
    },
    "r20mixed": {
      "n": 42,
      "nom": 1.2178488095238094,
      "adj": 0.2493890991297084,
      "net": 0.21190742615581715,
      "positive": 35
    },
    "win14": {
      "n": 48,
      "nom": null,
      "adj": null,
      "net": 0.02066536736850133,
      "positive": 28
    },
    "win18": {
      "n": 48,
      "nom": null,
      "adj": null,
      "net": 0.05204700866950951,
      "positive": 28
    }
  },
  "thresholds": {
    "r14": [
      {
        "min": 5,
        "n": 39,
        "nom": 0.9765425422812284,
        "adj": 0.26499228702913435,
        "net": 0.2270425184182603,
        "positive": 35
      },
      {
        "min": 10,
        "n": 19,
        "nom": 1.297059495184235,
        "adj": 0.4701239574137399,
        "net": 0.42602023869132766,
        "positive": 17
      },
      {
        "min": 20,
        "n": 2,
        "nom": 1.5681884815839848,
        "adj": 0.6436472028025615,
        "net": 0.5943377867184845,
        "positive": 2
      }
    ],
    "r20": [
      {
        "min": 5,
        "n": 9,
        "nom": 1.3500370007400146,
        "adj": 0.4117940019164139,
        "net": 0.36944018185892147,
        "positive": 8
      },
      {
        "min": 10,
        "n": 1,
        "nom": 2.18333,
        "adj": 0.9123980595647541,
        "net": 0.8550261177778113,
        "positive": 1
      },
      {
        "min": 20,
        "n": 0,
        "nom": null,
        "adj": null,
        "net": null,
        "positive": 0
      }
    ],
    "win14": [
      {
        "min": 5,
        "n": 48,
        "nom": null,
        "adj": null,
        "net": 0.02066536736850133,
        "positive": 28
      },
      {
        "min": 10,
        "n": 43,
        "nom": null,
        "adj": null,
        "net": 0.021418499247556566,
        "positive": 26
      },
      {
        "min": 20,
        "n": 29,
        "nom": null,
        "adj": null,
        "net": 0.11188020407951105,
        "positive": 23
      }
    ],
    "win18": [
      {
        "min": 5,
        "n": 48,
        "nom": null,
        "adj": null,
        "net": 0.05204700866950951,
        "positive": 28
      },
      {
        "min": 10,
        "n": 39,
        "nom": null,
        "adj": null,
        "net": 0.11150404301464123,
        "positive": 25
      },
      {
        "min": 20,
        "n": 21,
        "nom": null,
        "adj": null,
        "net": 0.16480551586764713,
        "positive": 15
      }
    ]
  },
  "pull14": {
    "1": {
      "n": 8,
      "nom": 0.8931581135878344,
      "adj": 0.21162603920037082,
      "net": 0.17527725802435967,
      "positive": 7
    },
    "2": {
      "n": 30,
      "nom": 0.9045718104129169,
      "adj": 0.2189308343876043,
      "net": 0.1823629093559762,
      "positive": 26
    },
    "3": {
      "n": 8,
      "nom": 1.2420375,
      "adj": 0.4349097396389585,
      "net": 0.3918624474497898,
      "positive": 8
    },
    "2.5": {
      "n": 2,
      "nom": 0.6751743631345059,
      "adj": 0.07211588086960719,
      "net": 0.039952404443518885,
      "positive": 2
    }
  },
  "pull20": {
    "1": {
      "n": 6,
      "nom": 0.9146014825804079,
      "adj": 0.15020439606530667,
      "net": 0.1156982641833475,
      "positive": 4
    },
    "2": {
      "n": 26,
      "nom": 1.314785793601237,
      "adj": 0.3906167001193921,
      "net": 0.3488981991158103,
      "positive": 25
    },
    "3": {
      "n": 8,
      "nom": 1.3928758933259044,
      "adj": 0.4375296356883316,
      "net": 0.3944037466176816,
      "positive": 8
    },
    "2.5": {
      "n": 2,
      "nom": 0.8188676983045832,
      "adj": 0.09269194737670772,
      "net": 0.05991118895540648,
      "positive": 2
    }
  },
  "pullSmooth": {
    "1": {
      "n": 8,
      "nom": null,
      "adj": null,
      "net": 0.023349277950590996,
      "positive": 4
    },
    "2": {
      "n": 30,
      "nom": null,
      "adj": null,
      "net": 0.02878498450098088,
      "positive": 17
    },
    "3": {
      "n": 8,
      "nom": null,
      "adj": null,
      "net": 0.22462969210588113,
      "positive": 7
    },
    "2.5": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": -0.07035332793325605,
      "positive": 0
    }
  },
  "slotSmooth": {
    "Hat": {
      "n": 15,
      "nom": null,
      "adj": null,
      "net": 0.036346808914701656,
      "positive": 10
    },
    "Top": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": -0.08598199818112617,
      "positive": 0
    },
    "Bottom": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": 0.275986647248084,
      "positive": 1
    },
    "Gloves": {
      "n": 4,
      "nom": null,
      "adj": null,
      "net": -0.017487572812276087,
      "positive": 2
    },
    "Weapon": {
      "n": 3,
      "nom": null,
      "adj": null,
      "net": 0.2557611510460511,
      "positive": 3
    },
    "Overall outfit": {
      "n": 12,
      "nom": null,
      "adj": null,
      "net": 0.18991158109603545,
      "positive": 7
    },
    "Shoes": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": 0.4139817226771132,
      "positive": 2
    },
    "Eye accessory": {
      "n": 1,
      "nom": null,
      "adj": null,
      "net": 0.11135138461538463,
      "positive": 1
    },
    "Cape": {
      "n": 4,
      "nom": null,
      "adj": null,
      "net": -0.04708557963033222,
      "positive": 1
    },
    "Face accessory": {
      "n": 3,
      "nom": null,
      "adj": null,
      "net": -0.06465282871420264,
      "positive": 1
    }
  },
  "paired": {
    "n": 42,
    "r14": {
      "n": 42,
      "nom": 0.92677947689958,
      "adj": 0.2331437977909223,
      "net": 0.19614948385719466,
      "positive": 38
    },
    "r20": {
      "n": 42,
      "nom": 1.2178488095238094,
      "adj": 0.3323814244019101,
      "net": 0.29240998166985277,
      "positive": 39
    },
    "improved": 25
  },
  "smoothPaired": {
    "n": 48,
    "improved": 30
  },
  "correlations": {
    "r14": {
      "n": 48,
      "wear": 0.5914185688936773,
      "wearPerPull": 0.4834586263891321,
      "pull": 0.12460982176169151
    },
    "r20": {
      "n": 42,
      "wear": 0.391621424519893,
      "wearPerPull": 0.2264808362369338,
      "pull": 0.18915429516090748
    },
    "win14": {
      "n": 48,
      "wear": 0.49728614850195396,
      "wearPerPull": 0.44040382110290927,
      "pull": 0.04672741499635806
    },
    "win18": {
      "n": 48,
      "wear": 0.4592922275293096,
      "wearPerPull": 0.2904906643508467,
      "pull": 0.24029447550546498
    }
  },
  "entryBands": [
    {
      "band": "<50k",
      "n": 32,
      "nom": 1.2178488095238094,
      "adj": 0.3323814244019101,
      "net": 0.29240998166985277,
      "positive": 30
    },
    {
      "band": "50–100k",
      "n": 7,
      "nom": 1.051419076241371,
      "adj": 0.2323981053670583,
      "net": 0.1954261622060467,
      "positive": 6
    },
    {
      "band": "100k+",
      "n": 3,
      "nom": 2.18333,
      "adj": 0.9123980595647541,
      "net": 0.8550261177778113,
      "positive": 3
    }
  ],
  "missing": [
    "Cat Soul",
    "Ragged Gomushin"
  ],
  "lowEndpoint": 33,
  "catSoulAsk": {
    "nom": 2.3333325,
    "adjusted": 0.8777787157497718,
    "net": 0.8214453542772784
  }
}
```
## All 50
| Item | Pull % | Slot | Later wear | Days available | 14d net NX | 20d net NX | 27d sale-end net NX | Smoothed late net NX | Nov11 median | Dec1 median | Dec1 sales |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Scream Mask | 3 | Hat | 4061 | 31 | 36.57% | 51.28% | 89.10% | 26.92% | 40000 | 103845 | 4 |
| Prisoner Top | 2 | Top | 985 | 31 | 20.71% | 13.63% | 31.94% | -9.17% | 30000 | 58499.5 | 2 |
| Prisoner Pants | 2 | Bottom | 1114 | 31 | 13.76% | 81.16% | 118.53% | 56.98% | 32166.5 | 99999 | 1 |
| Brown Bandage | 2 | Gloves | 1017 | 30 | 9.45% | NA | NA | 0.86% | NA | NA | NA |
| Witch's Broomstick | 1 | Weapon | 1155 | 31 | 33.74% | 68.35% | 102.92% | 34.31% | 44999 | 129999.5 | 2 |
| Tiger Mask | 2 | Hat | 217 | 29 | -1.87% | 3.39% | 25.20% | -2.65% | 30999 | 54999 | 1 |
| Skull T-Shirt | 2 | Top | 3826 | 31 | -0.69% | -6.11% | 19.51% | -8.03% | 43443.5 | 70000 | 1 |
| Bone Buckled Slacks | 3 | Bottom | 2232 | 31 | 3.47% | 19.20% | 47.51% | -1.79% | 32999 | 67499 | 2 |
| Skull Beanie | 3 | Hat | 4451 | 31 | 14.36% | 22.68% | 45.69% | 18.00% | 38000 | 80000 | 3 |
| Dark Suit | 3 | Overall outfit | 8933 | 31 | 72.13% | 100.32% | 230.51% | 78.48% | 87999 | 302499.5 | 2 |
| Black Bandage | 2 | Gloves | 4251 | 31 | 24.16% | 36.94% | 129.26% | -15.82% | 49999 | 117499.5 | 6 |
| Black Leather Boots | 3 | Shoes | 5147 | 31 | 47.44% | 133.09% | 212.17% | 71.65% | 39999.5 | 159999 | 3 |
| Skull Patch | 1 | Eye accessory | 2174 | 31 | 23.31% | 42.80% | 39.61% | 11.14% | 73000 | 178888 | 6 |
| Dark Devil Hat | 2 | Hat | 5062 | 31 | 46.73% | 45.68% | 66.93% | 6.77% | 55000 | 137500 | 4 |
| Dark Enamel Suit | 3 | Overall outfit | 2593 | 31 | 15.29% | 15.62% | 51.75% | 8.18% | 35000 | 69443.5 | 2 |
| Pumpkin Headgear | 2 | Hat | 1811 | 31 | 24.16% | 14.05% | 25.79% | -0.43% | 35000 | 68500 | 6 |
| Black Coat of Death | 2 | Overall outfit | 3411 | 31 | 49.75% | 64.71% | 105.88% | 48.23% | 39999 | 113055 | 4 |
| Black Shoes of Death | 3 | Shoes | 3498 | 31 | 41.80% | 33.20% | 80.43% | 11.15% | 35000 | 80000 | 1 |
| Evil Skull | 1 | Weapon | 3018 | 30 | 33.03% | NA | NA | 25.58% | NA | NA | NA |
| Devil Horns | 2 | Hat | 6729 | 31 | 62.79% | 85.50% | 86.33% | 55.22% | 300000 | 954999 | 10 |
| Grey Skull Overall | 2.5 | Overall outfit | 850 | 31 | 4.52% | 5.15% | 28.80% | -5.02% | 32666.5 | 58943.5 | 4 |
| Skull Gloves | 2 | Gloves | 3101 | 31 | 14.97% | 65.47% | 151.30% | 34.38% | 40499 | 115000 | 2 |
| Witch Hat | 2 | Hat | 992 | 31 | 10.36% | 25.29% | 40.95% | 3.61% | 30000 | 64499.5 | 2 |
| Red Skull Overall | 2.5 | Overall outfit | 400 | 29 | 3.47% | 6.83% | 20.19% | -9.05% | 30000 | 55000 | 3 |
| Count Dracula Cape | 1 | Cape | 3105 | 31 | 11.75% | -0.10% | 17.07% | -7.75% | 87499 | 150000 | 3 |
| Iljimae Mask | 2 | Hat | 3474 | 31 | 17.95% | 50.93% | 112.24% | 16.48% | 49999 | 129499.5 | 6 |
| Stealth Suit | 2 | Overall outfit | 3309 | 31 | 47.01% | 44.23% | 80.28% | 29.80% | 39999.5 | 98999 | 3 |
| Cat Soul | 1 | Weapon | 3050 | 0 | NA | NA | NA | NA | NA | NA | NA |
| Mummy Hat | 2 | Hat | 1143 | 30 | -5.55% | 33.20% | 68.10% | 2.15% | 34999 | 80000 | 1 |
| Mummy Suit | 2 | Overall outfit | 2026 | 31 | 42.60% | 40.90% | 82.10% | 32.75% | 37221.5 | 89998.5 | 2 |
| White Bandage | 2 | Gloves | 4843 | 31 | 22.70% | 15.90% | 180.96% | -4.35% | 80443.5 | 160000 | 1 |
| Mummy Mask | 2 | Face accessory | 5644 | 31 | 81.07% | 222.77% | 303.46% | 151.46% | 120000 | 664660.5 | 2 |
| Hat of Death | 2 | Hat | 2615 | 31 | 39.68% | 118.52% | 203.51% | 88.03% | 40000 | 149999 | 7 |
| Ghost Costume | 3 | Overall outfit | 4367 | 31 | 53.65% | 45.69% | 95.11% | 45.69% | 39999 | 99999 | 2 |
| Coffin of Gloom | 2 | Cape | 5462 | 31 | 10.05% | 5.95% | 36.58% | -1.66% | 54999 | 99999.5 | 4 |
| Pumpkin Hat | 2 | Hat | 1596 | 30 | 22.91% | NA | NA | -7.29% | NA | NA | NA |
| Pumpkin Suit | 2 | Overall outfit | 737 | 29 | 3.47% | NA | NA | -11.72% | NA | NA | NA |
| Glowing Pumpkin Basket | 2 | Weapon | 2224 | 31 | 23.40% | 16.55% | 40.08% | 16.55% | 49999 | 99999.5 | 4 |
| Devilish Horns | 2 | Hat | 787 | 31 | 9.91% | 8.43% | 37.79% | -8.31% | 33888.5 | 63055 | 4 |
| Witch Clothes | 2 | Overall outfit | 828 | 29 | -5.94% | 21.85% | 50.78% | -2.15% | 32999 | 69000 | 1 |
| Ragged Gomushin | 2 | Shoes | 1966 | 0 | NA | NA | NA | NA | NA | NA | NA |
| Demon Goblin | 1 | Hat | 2166 | 30 | -3.71% | NA | NA | -35.81% | NA | NA | NA |
| Ghost Suit | 2 | Overall outfit | 1451 | 31 | 18.52% | 58.93% | 118.52% | 34.48% | 36666 | 99999 | 1 |
| Gargoyle Wings | 1 | Cape | 2023 | 31 | 5.54% | -16.96% | -2.69% | -16.83% | 49999.5 | 71250 | 6 |
| Battle Scar | 1 | Face accessory | 2444 | 31 | 8.64% | 3.60% | 7.91% | -6.47% | 199999 | 355555 | 5 |
| Devil Wings | 1 | Cape | 2974 | 31 | 56.01% | 19.54% | 43.77% | 12.38% | 97493 | 199999 | 5 |
| Blue Chinese Undead Hat | 2 | Hat | 1494 | 28 | 16.46% | 21.23% | 50.78% | 10.03% | 33166.5 | 68999 | 1 |
| Blue Chinese Undead Costume | 2 | Overall outfit | 1333 | 31 | 10.81% | 10.72% | 38.40% | -8.15% | 33333 | 63332.5 | 2 |
| Maple-Stein Head | 2 | Hat | 304 | 31 | 35.80% | 36.58% | 78.14% | 3.63% | 31999 | 74999 | 1 |
| Maple-Stein Face | 2 | Face accessory | 664 | 30 | 9.02% | NA | NA | -6.64% | NA | NA | NA |
## HeneFM cross-check
Cat Soul absent secondary series, 3050 later wear. Indexed HeneFM Nov11 typical asking 1.2M standard variant https://henefm.com/items/1702326?back=%2Fshops%2FDevelopment&range=30d&variant=91adf16ea6721b72af12b395786a3b17aef802cfa9864ca3d8d1e0c4302bde55 ; Dec1 3,999,999 typical asking common version https://henefm.com/items/1702326?back=%2Fshops%2FVocabulary&range=30d (different snapshot, variant matching not independently established). HeneFM coupon Nov11 84499.5, Dec1 149999, asking/asking illustrative +87.78% gross NX-adjusted, 82.14% hypothetical after fee, not actual sold return; exclude pooled cohort. Dec3 retrieved headline Cat Soul 3.8M avg sold,3.9M floor,20 listings,-19.2%,19 reported sales/24h https://henefm.com/items/1702326?back=/shops/Mambaout&range=30d not same historical endpoint or guaranteed executable. Mummy Mask indexed Nov11 all-version ask125k https://henefm.com/items/1017021?back=%2Fshops%2FPumpKing&chart=all&range=30d ; Nov25 common ask399999 https://henefm.com/items/1017021?back=%2Fshops%2FSooWoop&range=30d ; mixed versions/crawl, direction only. Evil Skull full historical chart unavailable on open. Cat Soul missing disproportionately important selection bias; cannot conclude rare group weak universally. Smoothed Halloween 5.2% vs Grand Launch6.4% same dates; rare vs common opposite Grand Launch; do not recalibrate weights yet. Two missing entire secondary series (Cat Soul,Ragged Gomushin); 8 more missing Dec1 or other endpoints. 33/42 exact 20d exit <5 sales. Next Teddy Bear cutoff Nov25 to Dec1 only6d, sale-end Nov18 to Dec1 13d; true 14d cutoff Dec9 future. No whole repository recovery, prior ledger unchanged; no runtime tests. Append-only summary not complete verbatim assistant response. No credentials or raw restricted datasets.