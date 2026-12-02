# Teddy Bear historical coupon-adjusted analysis — Dec 3 2026
User verbatim: ok lets do next
Prewrite main c4fb0b2015d1b364d9f5160cf08342491f5380fb, independently verified branch/ref. Reused pinned full catalog, daily secondary prices, historical wear snapshot, coupon series blobs 13c7ac37950d557729c991ad97e92769edd6baf9, 5fd590a10bafbabf09d4cdaa35988ac22d2a74f9, dcbc32bd23a89c6f96986869669acb4ee22250d3, 86839cc9764c96692d03ef4334289958f9c639ae. 50 rewards, all50 complete exact returns, 49 later wearer counts, ring unknown. No duplicate collection. 3500 NX/35000 bundle, Nov4–18 sale, 7-day expiry => modeled cutoff Nov25 conditional on pool behavior. https://gcmaple.com/en/news/47031 and https://mapleclassic.wiki/wiki/Update%3A4_November_2026_Cash_Shop_Update. Beauty Essentials potential extra production https://metaroad.gg/maplestory-classic/news/maplestory-classic-world-cash-shop-update-november-11. Official rates link https://www.nexon.com/maplestory/general-post/46331 shell only; GMS Hub Oct28 table predates release; Metaroad current simulator lacks Teddy; searches for Cozy/rates did not recover table. All50 rates unknown, not guessed; demand/pull and rarity correlations NA. Four weapon covers restricted: Teddy Bear 1h sword/axe/blunt/wand/staff; Pillow 1h sword/axe/blunt; Pink Rabbit Puppet and White Rabbit's Foot claws only. 
Method secondary daily sold medians both item and coupon; .97*(P1/P0)/(C1/C0)-1. 7d Nov18–25, 6d Nov25–Dec1, 13d Nov18–Dec1. Future 14d/30d cutoff Dec9/Dec25. Three-day median of normalized daily prices Nov25–27 or Nov18–20 vs Nov29–Dec1, >=2 valid days, not pooled sale median. Same-age and same-calendar controls, later wear descriptive only. No current acquisition prices; all historical secondary proxies. Unusually uniform first week 0/50 net positive and previous older cohorts universal gains warrant data provenance validation; no causal attribution to final crate opening. Fee once per hypothetical trade window, not compounded. 
## Derived stats
```json
{
  "coupon": {
    "11-18": 99999,
    "11-25": 124999.5,
    "12-01": 133166
  },
  "heneCoupon": {
    "11-18": 99999,
    "11-19": 119999.5,
    "11-25": 125625.5,
    "12-01": 149999
  },
  "stats": {
    "r7": {
      "n": 50,
      "nom": -0.014935793324724,
      "adj": -0.2119533629868846,
      "net": -0.23559476209727814,
      "positive": 0
    },
    "r6": {
      "n": 50,
      "nom": 0.20751205221076796,
      "adj": 0.13346051372212042,
      "net": 0.09945669831045689,
      "positive": 44
    },
    "r13": {
      "n": 50,
      "nom": 0.1771339924498463,
      "adj": -0.1160489756319768,
      "net": -0.14256750636301752,
      "positive": 4
    },
    "mixed": {
      "n": 50,
      "nom": 0.20751205221076796,
      "adj": 0.01130211078076404,
      "net": -0.019036952542658858,
      "positive": 16
    },
    "win4": {
      "n": 50,
      "nom": null,
      "adj": null,
      "net": 0.04295977736426537,
      "positive": 38
    },
    "win11": {
      "n": 50,
      "nom": null,
      "adj": null,
      "net": -0.040034895782647795,
      "positive": 12
    }
  },
  "thresholds": {
    "r6": [
      {
        "min": 5,
        "n": 35,
        "nom": 0.2073317967292283,
        "adj": 0.13329131253664728,
        "net": 0.09929257316054807,
        "positive": 29
      },
      {
        "min": 10,
        "n": 9,
        "nom": 0.18179999999999996,
        "adj": 0.10932527146568938,
        "net": 0.0760455133217186,
        "positive": 6
      },
      {
        "min": 20,
        "n": 1,
        "nom": 0.7236870614510242,
        "adj": 0.6179807220900779,
        "net": 0.5694413004273755,
        "positive": 1
      }
    ],
    "r13": [
      {
        "min": 5,
        "n": 35,
        "nom": 0.1764844292285792,
        "adj": -0.11653675533973618,
        "net": -0.14304065267954413,
        "positive": 4
      },
      {
        "min": 10,
        "n": 9,
        "nom": -0.07142959185131215,
        "adj": -0.3027040517514934,
        "net": -0.3236229301989486,
        "positive": 1
      },
      {
        "min": 20,
        "n": 1,
        "nom": 0.47742142857142866,
        "adj": 0.10944734718857885,
        "net": 0.0761639267729215,
        "positive": 1
      }
    ],
    "win4": [
      {
        "min": 5,
        "n": 50,
        "nom": null,
        "adj": null,
        "net": 0.04295977736426537,
        "positive": 38
      },
      {
        "min": 10,
        "n": 50,
        "nom": null,
        "adj": null,
        "net": 0.04295977736426537,
        "positive": 38
      },
      {
        "min": 20,
        "n": 47,
        "nom": null,
        "adj": null,
        "net": 0.04324761901320229,
        "positive": 37
      }
    ],
    "win11": [
      {
        "min": 5,
        "n": 50,
        "nom": null,
        "adj": null,
        "net": -0.040034895782647795,
        "positive": 12
      },
      {
        "min": 10,
        "n": 50,
        "nom": null,
        "adj": null,
        "net": -0.040034895782647795,
        "positive": 12
      },
      {
        "min": 20,
        "n": 47,
        "nom": null,
        "adj": null,
        "net": -0.033639537469421055,
        "positive": 11
      }
    ]
  },
  "slotSmooth": {
    "Hat": {
      "n": 10,
      "nom": null,
      "adj": null,
      "net": 0.037171534506601156,
      "positive": 7
    },
    "Overall outfit": {
      "n": 6,
      "nom": null,
      "adj": null,
      "net": 0.0516023142633355,
      "positive": 6
    },
    "Gloves": {
      "n": 1,
      "nom": null,
      "adj": null,
      "net": 0.046906024158802184,
      "positive": 1
    },
    "Shoes": {
      "n": 7,
      "nom": null,
      "adj": null,
      "net": 0.05304810736086951,
      "positive": 7
    },
    "Cape": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": -0.041202357683146784,
      "positive": 0
    },
    "Weapon": {
      "n": 4,
      "nom": null,
      "adj": null,
      "net": 0.05357563718966463,
      "positive": 3
    },
    "Ring": {
      "n": 1,
      "nom": null,
      "adj": null,
      "net": 0.0686539602366143,
      "positive": 1
    },
    "Top": {
      "n": 8,
      "nom": null,
      "adj": null,
      "net": 0.034243544906658596,
      "positive": 6
    },
    "Bottom": {
      "n": 7,
      "nom": null,
      "adj": null,
      "net": 0.037752668878971773,
      "positive": 5
    },
    "Eye accessory": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": 0.012233189301253444,
      "positive": 1
    },
    "Face accessory": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": -0.023260335500023765,
      "positive": 1
    }
  },
  "correlations": {
    "r7": {
      "n": 49,
      "wear": -0.320091851054551
    },
    "r6": {
      "n": 49,
      "wear": 0.05337006997099601
    },
    "r13": {
      "n": 49,
      "wear": -0.20450022986974378
    },
    "win4": {
      "n": 49,
      "wear": 0.2010204081632653
    },
    "win11": {
      "n": 49,
      "wear": -0.2895555899478034
    }
  },
  "comparisons": {
    "Founder": {
      "age6": {
        "n": 50,
        "nom": 0.14581748671957084,
        "adj": 0.07420299861849633,
        "net": 0.0419769086599413,
        "positive": 32
      },
      "age13": {
        "n": 0,
        "nom": null,
        "adj": null,
        "net": null,
        "positive": 0
      },
      "calendar6": {
        "n": 49,
        "nom": 0.11111790131001453,
        "adj": 0.04297780292868425,
        "net": 0.011688468840823862,
        "positive": 28
      },
      "calendar13": {
        "n": 49,
        "nom": 0.002068333258798738,
        "adj": -0.24751189299410803,
        "net": -0.2700865362042848,
        "positive": 1
      },
      "smooth4": {
        "n": 50,
        "nom": null,
        "adj": null,
        "net": 0.06594493075594854,
        "positive": 40
      }
    },
    "Grand Launch": {
      "age6": {
        "n": 42,
        "nom": 0.666648611099537,
        "adj": 0.3888810763385535,
        "net": 0.34721464404839675,
        "positive": 42
      },
      "age13": {
        "n": 42,
        "nom": 1.3078328371613948,
        "adj": 0.8029797546265078,
        "net": 0.7488903619877125,
        "positive": 42
      },
      "calendar6": {
        "n": 34,
        "nom": 0.051960625000000094,
        "adj": -0.012551611186883138,
        "net": -0.04217506285127676,
        "positive": 15
      },
      "calendar13": {
        "n": 33,
        "nom": 0.09730311471258557,
        "adj": -0.17599676968487565,
        "net": -0.20071686659432952,
        "positive": 9
      },
      "smooth4": {
        "n": 43,
        "nom": null,
        "adj": null,
        "net": 0.27386355540523644,
        "positive": 43
      }
    },
    "Halloween": {
      "age6": {
        "n": 48,
        "nom": 1.0684997480752514,
        "adj": 0.7237587679729595,
        "net": 0.6720460049337704,
        "positive": 48
      },
      "age13": {
        "n": 48,
        "nom": 1.742506765155717,
        "adj": 1.1425660016970256,
        "net": 1.0782890216461147,
        "positive": 48
      },
      "calendar6": {
        "n": 42,
        "nom": 0.1044626857276022,
        "adj": 0.03673072319216186,
        "net": 0.005628801496396885,
        "positive": 22
      },
      "calendar13": {
        "n": 41,
        "nom": 0.03999599999999992,
        "adj": -0.21903068347776466,
        "net": -0.24245976297343175,
        "positive": 6
      },
      "smooth4": {
        "n": 48,
        "nom": null,
        "adj": null,
        "net": 0.4391431194473474,
        "positive": 48
      }
    }
  },
  "entryBands": [
    {
      "band": "under50k",
      "n": 25,
      "nom": 0.20654796843409629,
      "adj": 0.13255555307118816,
      "net": 0.09857888647905244,
      "positive": 25
    },
    {
      "band": "50–100k",
      "n": 18,
      "nom": 0.21366300867906352,
      "adj": 0.13923425839462478,
      "net": 0.10505723064278616,
      "positive": 14
    },
    {
      "band": "100k+",
      "n": 7,
      "nom": 0.20769230769230762,
      "adj": 0.13362971490759357,
      "net": 0.09962082346036572,
      "positive": 5
    }
  ],
  "lowEndpoint": 15,
  "palette": [],
  "pinkRabbitAsk": {
    "nov19": 999999,
    "nov25": 484999,
    "dec1": 524999.75,
    "nov25toDec1Net": -0.12061424302553192,
    "nov19toNov25Net": -0.5506190635723653
  }
}
```
## All 50
| Item | Slot | Later wear | Days | 7d removal net NX | 6d cutoff net NX | 13d removal net NX | Smoothed cutoff net NX | Smoothed removal net NX | Nov25 median | Dec1 median | Dec1 sales |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Teddy Bear Headgear | Hat | 2875 | 28 | -33.49% | 56.94% | 7.62% | 10.73% | -10.85% | 59999 | 103419.5 | 22 |
| Teddy Bear Costume | Overall outfit | 1752 | 27 | -22.40% | 13.62% | -9.10% | 4.93% | 7.44% | 47999.5 | 59899.5 | 2 |
| Teddy Bear Gloves | Gloves | 3119 | 28 | -19.10% | 11.49% | -7.01% | 4.69% | 7.06% | 48999.5 | 59999 | 5 |
| Teddy Bear Shoes | Shoes | 2060 | 28 | -20.68% | 23.71% | 1.17% | 3.50% | 5.45% | 45999 | 62499 | 6 |
| Cuddle Bear | Cape | 4020 | 27 | -42.82% | -8.95% | -46.33% | -7.17% | -31.17% | 69999.5 | 69999 | 5 |
| Teddy Bear | Weapon | 3481 | 28 | -48.27% | 13.31% | -39.57% | 3.11% | -31.81% | 100000 | 124444 | 7 |
| Teddy Bear Chat Ring | Ring | NA | 28 | -33.68% | 12.82% | -22.86% | 6.87% | -10.46% | 55555 | 68838 | 8 |
| Woodsman Hat | Hat | 1657 | 27 | -25.63% | 9.86% | -15.78% | 4.32% | -3.15% | 45999 | 55500 | 6 |
| Bomber Jacket | Top | 2904 | 27 | -22.40% | 7.41% | -14.08% | 3.74% | -2.40% | 48999 | 57800 | 7 |
| Patched Denim Jeans | Bottom | 2284 | 27 | -26.45% | 11.29% | -15.61% | -2.78% | -5.75% | 44999 | 54999 | 3 |
| Green Sports Goggles | Eye accessory | 3026 | 27 | -41.80% | -1.36% | -40.82% | -5.87% | -29.31% | 59999 | 64999.5 | 10 |
| Pillow | Weapon | 532 | 27 | -35.33% | 9.26% | -27.16% | 9.81% | -12.59% | 50000 | 59999 | 6 |
| Olive Beanie | Hat | 3967 | 27 | -21.42% | 18.76% | -3.80% | 12.96% | 5.82% | 53666.5 | 69999 | 8 |
| Blue Kitty Hood | Overall outfit | 5046 | 28 | -23.17% | 10.17% | -12.73% | 5.39% | -2.71% | 50000 | 60500 | 4 |
| Mix-n-Match Sneakers | Shoes | 4366 | 27 | -23.95% | 9.43% | -14.21% | 3.11% | -1.51% | 49000 | 58888 | 3 |
| Bandage Strip | Face accessory | 3484 | 27 | -49.56% | 9.96% | -42.82% | 1.61% | -37.17% | 130000 | 157000 | 4 |
| Starry Sky Blue Beanie | Hat | 5784 | 27 | -22.40% | 9.26% | -12.59% | 9.81% | -4.64% | 49999 | 60000 | 11 |
| Pelvis Hoodie | Top | 2328 | 27 | -22.22% | 4.33% | -16.34% | -3.00% | -10.46% | 48000 | 54999.5 | 4 |
| Big Rabbit Feet | Shoes | 1588 | 28 | -21.56% | 8.24% | -12.47% | 5.30% | -5.98% | 46499 | 55277.5 | 4 |
| Bunny-Padded Snowboard Pants | Bottom | 3011 | 27 | -24.73% | 3.78% | -19.47% | 3.78% | -3.36% | 48499.5 | 55277 | 6 |
| White Rabbit's Foot | Weapon | 2527 | 27 | -39.03% | 7.60% | -32.36% | 7.60% | -18.50% | 55000 | 64999 | 10 |
| Grey Visor Beanie | Hat | 3267 | 27 | -24.09% | 9.26% | -14.49% | 3.11% | -1.51% | 50000 | 59999 | 5 |
| Black Fur Wrap Coat | Overall outfit | 1635 | 27 | -22.32% | 3.78% | -16.89% | 4.69% | -1.39% | 48499.5 | 55277 | 4 |
| Pink Knitted Gumball | Hat | 836 | 28 | -20.75% | 4.33% | -14.76% | -2.36% | -4.75% | 47999 | 54999 | 7 |
| Pink Snowboard Top | Top | 1218 | 27 | -22.40% | 12.64% | -9.89% | -3.00% | -10.46% | 48499.5 | 59999 | 5 |
| Pink Snowboard Pants | Bottom | 846 | 27 | -19.28% | 5.68% | -12.06% | -1.59% | -4.75% | 47388 | 54999.5 | 2 |
| Pink Galoshes | Shoes | 1948 | 27 | -27.25% | 11.28% | -16.54% | 0.88% | -6.88% | 45000 | 54999.5 | 4 |
| Blue Pajama Hat | Hat | 5597 | 27 | -17.31% | -6.15% | -19.99% | -1.58% | -11.86% | 64999 | 67000 | 8 |
| Blue Polka-Dot Pajama Top | Top | 8111 | 27 | -22.40% | 7.61% | -13.91% | 8.16% | -2.81% | 54999 | 64999.5 | 8 |
| Blue Polka-Dot Pajama Pants | Bottom | 7221 | 27 | -29.45% | 13.72% | -17.29% | 12.16% | -2.32% | 50000 | 62450 | 10 |
| Blue Marble Slippers | Shoes | 7919 | 28 | -20.31% | 10.84% | -8.94% | 5.82% | -2.32% | 52943.5 | 64449.5 | 6 |
| Bunny Hat | Hat | 1671 | 27 | -24.40% | 10.80% | -13.64% | 1.10% | -1.25% | 47250 | 57499 | 4 |
| Bunny Costume | Overall outfit | 2072 | 28 | -20.79% | 11.49% | -8.95% | 4.27% | 0.10% | 48999 | 59999 | 6 |
| Bunny Slippers | Shoes | 5772 | 27 | -32.10% | 14.46% | -19.88% | 7.13% | -10.46% | 174999 | 219999 | 11 |
| Pink Rabbit Puppet | Weapon | 3845 | 28 | -50.21% | 1.69% | -47.80% | -0.21% | -45.74% | 385000 | 429999 | 11 |
| Old School Uniform Hat | Hat | 1060 | 27 | -19.12% | 4.45% | -12.91% | 4.45% | -0.76% | 47944 | 54999 | 3 |
| Old School Blazer | Top | 3754 | 28 | -36.09% | 30.08% | -14.30% | 10.10% | -17.28% | 69999 | 100000 | 5 |
| Old School Uniform Pants | Bottom | 3602 | 27 | -32.10% | 75.60% | 22.92% | 37.48% | 20.11% | 70000 | 134999 | 5 |
| White High Top | Shoes | 8266 | 27 | -13.78% | 61.76% | 43.79% | 37.42% | 46.81% | 55555 | 98700 | 9 |
| Medical Eye Patch | Eye accessory | 4091 | 28 | -43.62% | 15.69% | -32.76% | 8.32% | -31.02% | 188888 | 240000 | 3 |
| My Buddy Rex | Cape | 10978 | 27 | -42.99% | -4.16% | -43.67% | -1.07% | -30.07% | 95000 | 99999 | 15 |
| Old School Uniform Top | Top | 1383 | 27 | -17.01% | 9.27% | -6.52% | 3.11% | 0.50% | 49994 | 59999 | 5 |
| Old School Uniform Skirt | Bottom | 839 | 28 | -22.40% | 11.29% | -10.97% | 3.62% | 3.28% | 45000 | 55000 | 5 |
| Superstar Headphones | Hat | 4858 | 28 | -40.98% | -17.23% | -49.64% | -9.39% | -36.51% | 164999 | 150000 | 7 |
| Blue Snow Flower Wear | Overall outfit | 1058 | 28 | -22.88% | 12.30% | -10.71% | 5.56% | 5.28% | 44999 | 55500 | 4 |
| Ice Cold Red | Face accessory | 7296 | 27 | -46.65% | -11.71% | -51.44% | -6.26% | -44.03% | 165000 | 160000 | 14 |
| Kitty Hoodie | Overall outfit | 2553 | 27 | -23.12% | 13.81% | -9.80% | 5.73% | -0.41% | 48000 | 59999 | 6 |
| Pink Down Parka | Top | 705 | 27 | -20.96% | 2.43% | -16.54% | 2.43% | 0.39% | 48888 | 54999.5 | 4 |
| Amorian Pink Skirt | Bottom | 577 | 27 | -21.44% | 9.93% | -10.97% | 4.42% | 1.48% | 45555 | 55000 | 6 |
| Red Hooded Coat | Top | 4952 | 27 | -29.45% | 22.92% | -10.60% | 10.04% | -7.38% | 50000 | 67499 | 8 |
## HeneFM verification
Pink Rabbit Puppet historical all-variant typical asking Nov19 999999 and Nov25 484999 from https://henefm.com/items/1702017?back=%2Fshops%2FCeMoney&chart=all&range=7d (daily labels despite 7d URL); Dec1 524999.75 common version https://henefm.com/items/1702017?back=%2Fshops%2FItsLoAcKeR&chart=common&range=30d ; different scopes, not exact apples-to-apples, direction diagnostic only. White High Top Nov18 54999 typical ask https://henefm.com/items/1077087?back=%2Fshops%2FTickets&chart=all&range=30d; no synchronized HeneFM sold history. HeneFM coupon typical asks Nov25 125625.5 Dec1 149999, mixed benchmark changes cohort six-day median +9.95% to -1.90%, illustrates fragility. No independent confirmation of actual depletion or total production. Next Tania still pre modeled cutoff Dec9; analyze sale window Nov18–Dec1, not claim post-removal returns. Tania rates source https://maplelandhub.com/classic/en/guides/classic-cash-shop-2026-11 newly located; verify before use. No full historical repo review, prior ledger unchanged. Structured summary and exact user message, not full verbatim assistant response; no overwrite, credentials or restricted raw data.