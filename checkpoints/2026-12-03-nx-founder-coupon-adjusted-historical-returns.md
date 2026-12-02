# Founder historical coupon-adjusted analysis — Dec 3 2026
User verbatim: ok do next step
Prewrite main 66999b7f4036a8729eedc5dd7183c3176a98ee26, ref/branch independently verified. Reused exact archived catalog 13c7ac37950d557729c991ad97e92769edd6baf9, daily secondary dataset 5fd590a10bafbabf09d4cdaa35988ac22d2a74f9, wear snapshot dcbc32bd23a89c6f96986869669acb4ee22250d3, Aurora coupon series 86839cc9764c96692d03ef4334289958f9c639ae. No repeat collection. 50 Founder rewards exact-name joined. All prices historical secondary daily sold medians, not HeneFM trailing average; same-source coupon benchmark primary within this retrospective proxy, HeneFM typical asking sensitivity separate. Do not use for new acquisition prices. Dates Nov4–Nov18 (14d from modeled final opening), Nov4–Dec1 (27d), Nov1–Dec1 (30d, starts pre modeled cutoff). 3% assumed sale fee, no extra expenses. Net coupon adjusted = .97*(P1/P0)/(C1/C0)-1. Exact per-day positive volume required. Three-day windows: median of daily NX equivalents (not pooled sale median), at least two valid days in each window, Nov4–6 vs Nov18–20 and Nov29–Dec1. No current HeneFM price refresh. Wear snapshot later than entry and exit; descriptive not predictive. 
## Results
```json
{
  "coupon": {
    "nov1": 50999.5,
    "nov4": 74999,
    "nov18": 99999,
    "dec1": 133166,
    "HeneFMNov4": 88694,
    "HeneFMDec1": 149999
  },
  "stats": {
    "r14": {
      "n": 50,
      "median": 0.4728064466468357,
      "positive": 50
    },
    "r27": {
      "n": 49,
      "median": 0.13812785203043898,
      "positive": 40
    },
    "r30": {
      "n": 49,
      "median": 0.15864638009244159,
      "positive": 44
    },
    "mixed": {
      "n": 49,
      "median": 0.19490894213537513,
      "positive": 42
    },
    "win14": {
      "n": 50,
      "median": 0.33015364045915263,
      "positive": 46
    },
    "win25": {
      "n": 50,
      "median": 0.13540817661089066,
      "positive": 41
    }
  },
  "thresholds": {
    "r14": [
      {
        "min": 5,
        "n": 37,
        "median": 0.47608234179415665,
        "positive": 37
      },
      {
        "min": 10,
        "n": 23,
        "median": 0.6004978659423814,
        "positive": 23
      },
      {
        "min": 20,
        "n": 7,
        "median": 0.40650468831770503,
        "positive": 7
      }
    ],
    "r27": [
      {
        "min": 5,
        "n": 24,
        "median": 0.0829673900373944,
        "positive": 17
      },
      {
        "min": 10,
        "n": 8,
        "median": 0.07649377602825291,
        "positive": 5
      },
      {
        "min": 20,
        "n": 0,
        "median": null,
        "positive": 0
      }
    ],
    "r30": [
      {
        "min": 5,
        "n": 24,
        "median": 0.16090158804032562,
        "positive": 19
      },
      {
        "min": 10,
        "n": 8,
        "median": 0.19108736269714477,
        "positive": 6
      },
      {
        "min": 20,
        "n": 0,
        "median": null,
        "positive": 0
      }
    ],
    "win14": [
      {
        "min": 5,
        "n": 50,
        "median": 0.33015364045915263,
        "positive": 46
      },
      {
        "min": 10,
        "n": 47,
        "median": 0.3265574325019609,
        "positive": 43
      },
      {
        "min": 20,
        "n": 32,
        "median": 0.3811313399442432,
        "positive": 28
      }
    ],
    "win25": [
      {
        "min": 5,
        "n": 50,
        "median": 0.13540817661089066,
        "positive": 41
      },
      {
        "min": 10,
        "n": 49,
        "median": 0.13267698423229812,
        "positive": 40
      },
      {
        "min": 20,
        "n": 37,
        "median": 0.10983905220211176,
        "positive": 28
      }
    ]
  },
  "pull14": {
    "1": {
      "n": 16,
      "median": 0.8187603064894748,
      "positive": 16
    },
    "2": {
      "n": 4,
      "median": 0.6270144339867665,
      "positive": 4
    },
    "3": {
      "n": 2,
      "median": 0.4914512241348856,
      "positive": 2
    },
    "2.5": {
      "n": 28,
      "median": 0.43681844171016393,
      "positive": 28
    }
  },
  "pull27": {
    "1": {
      "n": 16,
      "median": 0.09261584169409487,
      "positive": 13
    },
    "2": {
      "n": 4,
      "median": 0.10670420414826454,
      "positive": 3
    },
    "3": {
      "n": 2,
      "median": 0.2397452430389153,
      "positive": 2
    },
    "2.5": {
      "n": 27,
      "median": 0.1766323267344747,
      "positive": 22
    }
  },
  "slot27": {
    "Hat": {
      "n": 11,
      "median": 0.1800106160884687,
      "positive": 11
    },
    "Ring": {
      "n": 2,
      "median": -0.10106313941350337,
      "positive": 1
    },
    "Weapon": {
      "n": 4,
      "median": 0.1609079047486166,
      "positive": 4
    },
    "Face accessory": {
      "n": 1,
      "median": 0.09260940290290876,
      "positive": 1
    },
    "Shoes": {
      "n": 4,
      "median": 0.15359308869211286,
      "positive": 3
    },
    "Eye accessory": {
      "n": 1,
      "median": -0.08949201249184413,
      "positive": 0
    },
    "Gloves": {
      "n": 1,
      "median": 0.3345403033509009,
      "positive": 1
    },
    "Cape": {
      "n": 2,
      "median": 0.2595390035633195,
      "positive": 2
    },
    "Overall outfit": {
      "n": 5,
      "median": 0.09262228048528098,
      "positive": 4
    },
    "Bottom": {
      "n": 7,
      "median": 0.18368757851730932,
      "positive": 5
    },
    "Top": {
      "n": 10,
      "median": 0.1655532206406205,
      "positive": 8
    },
    "Earrings": {
      "n": 1,
      "median": -0.009807278042253231,
      "positive": 0
    }
  },
  "lowEndpoint": 25
}
```
| Item | Pull % | Historical wear | 14d net NX | 27d net NX | 30d net NX | 3-day smoothed late exit net NX | Dec1 sales |
|---|---:|---:|---:|---:|---:|---:|---:|
| Angel Halo | 1 | 10200 | 60.05% | 79.44% | 106.11% | 83.15% | 4 |
| White Label Ring | 1 | NA | 11.15% | 6.04% | 51.80% | 11.26% | 12 |
| Angel Wand | 1 | 6396 | 98.04% | 22.92% | 75.97% | 23.11% | 9 |
| Dollish Pink | 1 | 9332 | 81.87% | 9.26% | 35.09% | 5.73% | 7 |
| Slime Slippers | 1 | 8654 | 28.72% | 10.53% | 22.13% | 7.45% | 10 |
| Black Sunglasses | 1 | 6088 | 40.65% | -8.95% | 16.09% | -13.82% | 11 |
| Blue Watch | 2.5 | 18260 | 87.07% | 33.45% | 41.17% | 25.91% | 15 |
| Baby Angel Wings | 1 | 8027 | 99.25% | 5.01% | 21.26% | 5.78% | 8 |
| Bunny Earmuffs | 1 | 6960 | 163.72% | 26.33% | 26.10% | 20.88% | 5 |
| Bunny Ears | 1 | 6740 | 99.70% | 7.33% | 11.67% | -1.25% | 9 |
| Orange Toy Hammer | 1 | 3040 | 107.86% | 4.06% | 15.86% | 1.91% | 9 |
| Orange Mushroom Balloon | 1 | 4696 | 95.21% | 46.89% | 50.59% | 34.31% | 2 |
| Gold Kitty Slippers | 2.5 | 12806 | 8.03% | -29.76% | -4.48% | -25.32% | 10 |
| Black Enamel Shoes | 2.5 | 4823 | 130.37% | 82.10% | 85.74% | 62.63% | 2 |
| White Ribboned Sailor Dress | 2 | 5597 | 38.23% | -22.61% | 5.26% | -22.16% | 3 |
| Red Sailor Skirt | 2.5 | 5019 | 124.78% | 24.67% | 50.29% | 14.23% | 1 |
| Cherub's Bow | 1 | 2933 | 81.88% | 9.26% | 2.48% | 15.48% | 12 |
| Blue Bucket Hat | 2.5 | 4232 | 41.86% | 18.00% | 33.74% | 21.41% | 7 |
| Slime T-Shirt | 1 | 4622 | 13.17% | -13.81% | -12.89% | -9.39% | 7 |
| Slime Earrings | 1 | 4471 | 27.31% | -0.98% | 7.73% | 2.14% | 8 |
| Blue Cap | 2 | 4566 | 83.21% | 13.81% | 22.84% | 10.52% | 10 |
| Yellow Spatula | 1 | 1157 | 117.04% | 27.47% | 30.02% | 30.57% | 4 |
| Toga | 1 | 2128 | 63.17% | 9.26% | 18.20% | 13.27% | 5 |
| Kitty Chat Ring | 2.5 | NA | 9.13% | -26.25% | -3.55% | -17.64% | 11 |
| Jean Shorts | 2.5 | 2752 | 52.77% | 45.68% | 23.84% | 32.07% | 4 |
| White Jeans | 2.5 | 3958 | 94.00% | 18.37% | 20.74% | 20.83% | 2 |
| Lined Hip-Hop Pants | 2.5 | 5500 | 47.61% | -1.03% | 10.57% | -2.68% | 4 |
| Ripped Jeans | 2.5 | 9800 | 54.59% | -11.23% | -10.56% | -22.10% | 5 |
| Rainbow Knit | 2.5 | 1982 | 30.01% | 0.16% | 7.54% | 1.54% | 6 |
| Sailor Hat | 2 | 2082 | 71.58% | 23.69% | 17.31% | 15.12% | 2 |
| Purple Dorothy Dress | 2.5 | 1267 | 36.02% | NA | NA | 9.44% | NA |
| Sailor Outfit | 2 | 3116 | 53.82% | 7.53% | 27.96% | 10.36% | 3 |
| Orange Baseball Jacket | 2.5 | 1111 | 24.36% | 26.07% | 23.83% | 19.29% | 1 |
| Orange Hooded Shirt | 2.5 | 7606 | 18.22% | -18.05% | -10.84% | -18.05% | 6 |
| Tourist T | 2.5 | 1619 | 23.54% | 15.45% | 10.14% | 19.66% | 3 |
| Red Sailor Shirt | 2.5 | 3377 | 81.87% | 13.81% | 16.09% | 12.56% | 6 |
| White Hooded Vest | 2.5 | 1541 | 33.30% | 17.66% | 9.49% | 20.38% | 3 |
| Cat Hat | 2.5 | 3301 | 22.55% | 0.89% | 6.34% | 7.23% | 2 |
| Cat Suit | 2.5 | 1822 | 21.66% | 9.63% | 11.45% | 10.98% | 7 |
| Butterfly Skirt | 2.5 | 2331 | 140.08% | 27.60% | 14.16% | 29.83% | 2 |
| Patissier Uniform | 3 | 1184 | 44.06% | 16.83% | 5.59% | 16.83% | 1 |
| Pink Allstar | 2.5 | 711 | 46.95% | 28.68% | 21.53% | 18.64% | 2 |
| Beret | 2.5 | 1857 | 21.25% | 3.19% | 10.80% | 20.38% | 3 |
| Patissier Hat | 3 | 1158 | 54.23% | 31.12% | 18.01% | 13.81% | 5 |
| Meshcap | 2.5 | 2493 | 56.57% | 22.80% | 6.70% | 20.44% | 2 |
| Reggae Hat | 2.5 | 1113 | 39.91% | 15.57% | 13.51% | 17.52% | 3 |
| Yellow Rainbow Sneaks | 2.5 | 1406 | 45.50% | 20.19% | 10.45% | 11.93% | 2 |
| Beetle Long Sleeve | 2.5 | 347 | 45.51% | 20.19% | 13.52% | 17.52% | 3 |
| Red Trainer Jacket | 2.5 | 936 | 45.50% | 20.19% | 13.51% | 20.19% | 2 |
| Red Trainer Pants | 2.5 | 947 | 39.91% | 10.31% | 8.36% | 9.43% | 2 |
## Source quality checks
Public secondary item page https://maplestory-classic.com/market/black-enamel-shoes Dec1 snapshot matches archive 30k/39 sales Nov4,95k/4 Nov18,100k/2 Dec1 (archive fractional 94999.5/99999.5, rounded). https://maplestory-classic.com/market/angel-halo Dec2 updated reports Dec1 1.8M/19 sales versus archived 1642277/4, not same observation cutoff; preserve both, do not silently revise. https://henefm.com/items/1112222?back=%2Fshops%2FAvitzia&chart=common&range=30d indexed result contains Dec1 and Nov30 asking periods but opened page lacks numeric full table; no complete synchronized HeneFM sold history. Previously recovered Halo asking/asking Nov2–Dec2 +148.81% before fees, not comparable exact same interval. Uniform 50/50 positive 14d net is regime/data-quality warning; no causal or future prediction. Missing Purple Dorothy Dress Dec1. Same-source secondary medians may be revised, no trade receipts. Next apply to Grand Launch and Halloween using Nov11 modeled cutoff to Nov25 14d, Dec1 20d; Nov4–Dec1 sale-end comparison and matched-age comparisons where possible. No full repo/history recovery or runtime tests; prior ledger retained. No raw restricted provider data or credentials. Structured summary, not full verbatim assistant reply.