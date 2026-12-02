# Grand Launch historical coupon-adjusted analysis — Dec 3 2026
User verbatim: OK LETS DO THAT. same in depth
Prewrite main a39c4f57655692046564971a6e55bd5aafe6c405 verified via branch and ref. Reused full catalog 13c7ac37950d557729c991ad97e92769edd6baf9, secondary daily dataset 5fd590a10bafbabf09d4cdaa35988ac22d2a74f9, wearer snapshot dcbc32bd23a89c6f96986869669acb4ee22250d3, Aurora coupon benchmark 86839cc9764c96692d03ef4334289958f9c639ae, prior Founder report. Library title/content search retrieved original NX_30_day_with_crate_dates.xlsx rows, no additional complete daily prices. No duplicate collection. Grand Launch dates and 7d expiry verified https://ms-classic.com/fashion/crates/mystery-fashion-crate and https://mapleclassic.wiki/wiki/Update%3A21_October_2026_Grand_Launch; 3500 NX or 11/35000, Beauty Essentials Pack extra potential source unknown quantity; Toy Rifle crossbow only, Plastic Slingshot universal. Pull rate groups reconciled to 50 and100% from GMS Hub Oct28 rates mirror https://gms-hub.com/en/tools/drop-rate/ and partial corroboration https://www.mmoexp.com/News/maplestory-classic-world-cash-shop-halloween-items-prices.html; no direct Nexon probability table independently accessed. Catalog prior blanks preserved. 50 later wearer counts; Torn-up Jeans case-insensitive match and slot correction. Historical secondary daily medians for item AND coupon; 3% assumed selling fee. Net NX return=.97*(P1/P0)/(C1/C0)-1. All 50 assessed, not all histories present. 14d Nov11–25, 20d Nov11–Dec1, 27d Nov4–Dec1 (sale end), 14d sale-end Nov4–18. 30d cutoff window future Dec11. Three-day daily NX-equivalent medians windows Nov11–13 vs Nov25–27 and Nov29–Dec1, >=2 valid days per window. No pooled median. Entry-band and correlation analyses descriptive; later wearers cannot predict past returns, selection bias. No new acquisition or current price recommendation.
## Derived aggregate statistics
```json
{
  "coupon": {
    "11-04": 74999,
    "11-11": 80000,
    "11-18": 99999,
    "11-24": 124999,
    "11-25": 124999.5,
    "12-01": 133166
  },
  "rates": {
    "sum": 100,
    "counts": {
      "1": 15,
      "2": 7,
      "3": 4,
      "1.5": 1,
      "2.5": 23
    }
  },
  "stats": {
    "r14": {
      "n": 43,
      "nom": 0.8332999999999999,
      "adj": 0.1733166932667729,
      "net": 0.13811719246876986,
      "positive": 30
    },
    "r20": {
      "n": 34,
      "nom": 1.1062490697674419,
      "adj": 0.265337440348102,
      "net": 0.22737731713765896,
      "positive": 26
    },
    "r27": {
      "n": 34,
      "nom": 1.9078757271760218,
      "adj": 0.6377136180592228,
      "net": 0.588582209517446,
      "positive": 33
    },
    "r14sale": {
      "n": 41,
      "nom": 1.5000681849174962,
      "adj": 0.8750448884551574,
      "net": 0.8187935418015027,
      "positive": 41
    },
    "r20mixed": {
      "n": 34,
      "nom": 1.1062490697674419,
      "adj": 0.1865211986134172,
      "net": 0.15092556265501467,
      "positive": 24
    },
    "win14": {
      "n": 43,
      "nom": null,
      "adj": null,
      "net": 0.01077393286033046,
      "positive": 23
    },
    "win18": {
      "n": 43,
      "nom": null,
      "adj": null,
      "net": 0.06405075921654357,
      "positive": 26
    }
  },
  "thresholds": {
    "r14": [
      {
        "min": 5,
        "n": 29,
        "nom": 0.9300096500482502,
        "adj": 0.23521111687534768,
        "net": 0.1981547833690871,
        "positive": 23
      },
      {
        "min": 10,
        "n": 3,
        "nom": 0.9300096500482502,
        "adj": 0.23521111687534768,
        "net": 0.1981547833690871,
        "positive": 3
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
    "r20": [
      {
        "min": 5,
        "n": 2,
        "nom": 0.9000130001850032,
        "adj": 0.14144030769716198,
        "net": 0.10719709846624703,
        "positive": 2
      },
      {
        "min": 10,
        "n": 0,
        "nom": null,
        "adj": null,
        "net": null,
        "positive": 0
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
    "r27": [
      {
        "min": 5,
        "n": 2,
        "nom": 1.6190878466834466,
        "adj": 0.4750684815449274,
        "net": 0.4308164270985797,
        "positive": 2
      },
      {
        "min": 10,
        "n": 0,
        "nom": null,
        "adj": null,
        "net": null,
        "positive": 0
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
        "n": 42,
        "nom": null,
        "adj": null,
        "net": 0.01613083316651087,
        "positive": 23
      },
      {
        "min": 10,
        "n": 37,
        "nom": null,
        "adj": null,
        "net": 0.03916438298465508,
        "positive": 22
      },
      {
        "min": 20,
        "n": 10,
        "nom": null,
        "adj": null,
        "net": 0.1105710242856126,
        "positive": 8
      }
    ],
    "win18": [
      {
        "min": 5,
        "n": 43,
        "nom": null,
        "adj": null,
        "net": 0.06405075921654357,
        "positive": 26
      },
      {
        "min": 10,
        "n": 29,
        "nom": null,
        "adj": null,
        "net": 0.17150044737229853,
        "positive": 19
      },
      {
        "min": 20,
        "n": 8,
        "nom": null,
        "adj": null,
        "net": 0.14008476330480957,
        "positive": 5
      }
    ]
  },
  "pull14": {
    "1": {
      "n": 12,
      "nom": 1.3553844481794652,
      "adj": 0.5074520766431643,
      "net": 0.46222851434386947,
      "positive": 11
    },
    "2": {
      "n": 4,
      "nom": 0.7012155669679355,
      "adj": 0.08878231798875064,
      "net": 0.056118848449088155,
      "positive": 2
    },
    "3": {
      "n": 4,
      "nom": 0.6678655591572122,
      "adj": 0.06743822761352625,
      "net": 0.035415080785120456,
      "positive": 2
    },
    "2.5": {
      "n": 23,
      "nom": 0.7842732022766856,
      "adj": 0.14193941721474768,
      "net": 0.10768123469830515,
      "positive": 15
    },
    "1.5": {
      "n": 0,
      "nom": null,
      "adj": null,
      "net": null,
      "positive": 0
    }
  },
  "pull20": {
    "1": {
      "n": 11,
      "nom": 1.4000140001400014,
      "adj": 0.4418178815253153,
      "net": 0.3985633450795558,
      "positive": 9
    },
    "2": {
      "n": 3,
      "nom": 1.5000416673611228,
      "adj": 0.5019098973378326,
      "net": 0.4568526004176978,
      "positive": 2
    },
    "3": {
      "n": 2,
      "nom": 0.7738074829640423,
      "adj": 0.06562184519414416,
      "net": 0.033653189838319775,
      "positive": 1
    },
    "2.5": {
      "n": 18,
      "nom": 0.9930735767394179,
      "adj": 0.1973468162981049,
      "net": 0.16142641180916173,
      "positive": 14
    },
    "1.5": {
      "n": 0,
      "nom": null,
      "adj": null,
      "net": null,
      "positive": 0
    }
  },
  "pullSmooth": {
    "1": {
      "n": 12,
      "nom": null,
      "adj": null,
      "net": 0.28691699808574256,
      "positive": 10
    },
    "2": {
      "n": 4,
      "nom": null,
      "adj": null,
      "net": 0.07379629584372571,
      "positive": 3
    },
    "3": {
      "n": 4,
      "nom": null,
      "adj": null,
      "net": -0.014718700187488776,
      "positive": 2
    },
    "2.5": {
      "n": 23,
      "nom": null,
      "adj": null,
      "net": -0.027246336925274783,
      "positive": 11
    },
    "1.5": {
      "n": 0,
      "nom": null,
      "adj": null,
      "net": null,
      "positive": 0
    }
  },
  "slot20": {
    "Hat": {
      "n": 4,
      "nom": 1.0000150002250041,
      "adj": 0.20151690384933352,
      "net": 0.16547139673385336,
      "positive": 3
    },
    "Top": {
      "n": 8,
      "nom": 0.8825028251082526,
      "adj": 0.1309210009211077,
      "net": 0.09699337089347437,
      "positive": 5
    },
    "Bottom": {
      "n": 5,
      "nom": 0.7142816325947514,
      "adj": 0.029861455683733995,
      "net": -0.0010343879867780181,
      "positive": 2
    },
    "Face accessory": {
      "n": 1,
      "nom": 1.4000140001400014,
      "adj": 0.4418178815253153,
      "net": 0.3985633450795558,
      "positive": 1
    },
    "Shoes": {
      "n": 6,
      "nom": 1.2791911114403982,
      "adj": 0.369233054347445,
      "net": 0.3281560627170217,
      "positive": 6
    },
    "Weapon": {
      "n": 2,
      "nom": 1.9606889050811969,
      "adj": 0.7786455432054411,
      "net": 0.7252861769092778,
      "positive": 2
    },
    "Eye accessory": {
      "n": 2,
      "nom": 1.8095190476190477,
      "adj": 0.6878296547881877,
      "net": 0.637194765144542,
      "positive": 1
    },
    "Cape": {
      "n": 2,
      "nom": 1.255779043826189,
      "adj": 0.3551681623394496,
      "net": 0.314513117469266,
      "positive": 2
    },
    "Overall outfit": {
      "n": 4,
      "nom": 0.9989254050073637,
      "adj": 0.20086232522257264,
      "net": 0.16483645546589554,
      "positive": 4
    },
    "Earrings": {
      "n": 0,
      "nom": null,
      "adj": null,
      "net": null,
      "positive": 0
    }
  },
  "slotSmooth": {
    "Hat": {
      "n": 8,
      "nom": null,
      "adj": null,
      "net": -0.05244718142797683,
      "positive": 3
    },
    "Top": {
      "n": 9,
      "nom": null,
      "adj": null,
      "net": -0.040653367755562275,
      "positive": 3
    },
    "Bottom": {
      "n": 7,
      "nom": null,
      "adj": null,
      "net": 0.10203655970479564,
      "positive": 4
    },
    "Face accessory": {
      "n": 1,
      "nom": null,
      "adj": null,
      "net": 0.35801059549057035,
      "positive": 1
    },
    "Shoes": {
      "n": 6,
      "nom": null,
      "adj": null,
      "net": 0.1987688373732025,
      "positive": 6
    },
    "Weapon": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": 0.41340623776449514,
      "positive": 2
    },
    "Eye accessory": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": 0.12693179790680936,
      "positive": 1
    },
    "Cape": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": 0.12114492218980588,
      "positive": 2
    },
    "Overall outfit": {
      "n": 5,
      "nom": null,
      "adj": null,
      "net": 0.038805695851072075,
      "positive": 3
    },
    "Earrings": {
      "n": 1,
      "nom": null,
      "adj": null,
      "net": 0.21936277304253005,
      "positive": 1
    }
  },
  "founderMatched": {
    "n": 50,
    "nom": 0.5334713378334037,
    "adj": -0.018574418084293998,
    "net": -0.04801718554176515,
    "positive": 18
  },
  "founderAge20": {
    "n": 49,
    "nom": 0.8789504950495048,
    "adj": 0.12736428434001734,
    "net": 0.09354335580981665,
    "positive": 34
  },
  "paired": {
    "n": 34,
    "r14": {
      "n": 34,
      "nom": 0.8624215564468792,
      "adj": 0.19195456394425847,
      "net": 0.15619592702593066,
      "positive": 27
    },
    "r20": {
      "n": 34,
      "nom": 1.1062490697674419,
      "adj": 0.265337440348102,
      "net": 0.22737731713765896,
      "positive": 26
    },
    "improved": 15
  },
  "smoothPaired": {
    "n": 43,
    "r14": {
      "n": 43,
      "nom": null,
      "adj": null,
      "net": 0.01077393286033046,
      "positive": 23
    },
    "r18": {
      "n": 43,
      "nom": null,
      "adj": null,
      "net": 0.06405075921654357,
      "positive": 26
    },
    "improved": 28
  },
  "correlations": {
    "r14": {
      "n": 43,
      "wear": 0.5440954394442766,
      "wearPerPull": 0.638477801268499,
      "pull": -0.4381715799169988
    },
    "r20": {
      "n": 34,
      "wear": 0.016348357524828112,
      "wearPerPull": 0.20336134453781513,
      "pull": -0.38171913409719366
    },
    "win14": {
      "n": 43,
      "wear": 0.4504681365146481,
      "wearPerPull": 0.5561763817577771,
      "pull": -0.3960844843516986
    },
    "win18": {
      "n": 43,
      "wear": 0.2680459075807913,
      "wearPerPull": 0.37617034128662036,
      "pull": -0.34933952840763
    }
  },
  "entryBands": [
    {
      "band": "<50k",
      "n": 20,
      "nom": 0.8739420716740304,
      "adj": 0.12577809451303223,
      "net": 0.09200475167764122,
      "positive": 13
    },
    {
      "band": "50–100k",
      "n": 8,
      "nom": 1.3541887364322733,
      "adj": 0.4142881735171281,
      "net": 0.3718595283116143,
      "positive": 8
    },
    {
      "band": "100k+",
      "n": 6,
      "nom": 1.5939588706667933,
      "adj": 0.5583310278400153,
      "net": 0.5115810970048148,
      "positive": 5
    }
  ],
  "missing": [
    "Blue Frill Blouse",
    "Black \"Hit Me\" Shirt",
    "Torn-up Jeans",
    "Race Ace Cap",
    "Stylish Pink Cotton Cap",
    "Buddy Overall Jeans (Blue)",
    "Buddy Overall Jeans (Red)"
  ],
  "lowEndpoint": 32
}
```
## Full 50-row results
| Item | Pull % | Slot | Later wear | Days in archive | 14d net NX | 20d net NX | 27d net NX | Smoothed late net NX | Nov11 median | Dec1 median | Dec1 sales |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Starred Hunting Hat | 2 | Hat | 788 | 29 | -16.92% | -2.69% | 29.24% | 1.44% | 34000 | 56777 | 1 |
| Black Blazer | 1 | Top | 4075 | 31 | 65.55% | 63.49% | 175.89% | 35.43% | 179999.5 | 504999 | 2 |
| Black Suit Pants | 1 | Bottom | 4061 | 30 | 31.08% | 111.28% | 364.36% | 51.09% | 234443.5 | 850000 | 1 |
| Gentleman's Mustache | 1 | Face accessory | 2251 | 31 | 11.74% | 39.86% | 90.02% | 35.80% | 99999 | 239999 | 2 |
| Black Dress Shoes | 2.5 | Shoes | 4190 | 31 | 54.05% | 34.52% | 152.22% | 24.43% | 59999 | 138499.5 | 2 |
| Toy Rifle | 1 | Weapon | 1480 | 31 | 98.43% | 96.91% | 200.20% | 61.80% | 54749 | 184999.5 | 4 |
| Blue Frill Blouse | 2 | Top | 371 | 0 | NA | NA | NA | NA | NA | NA | NA |
| Blue Bell Dress | 2 | Bottom | 362 | 31 | -6.88% | 45.69% | 67.62% | -1.03% | 29999.5 | 75000 | 2 |
| Frameless Glasses | 1 | Eye accessory | 3839 | 31 | 68.50% | 133.09% | 286.28% | 42.97% | 350000 | 1400000 | 1 |
| Cute Mouse Ears | 1 | Hat | 1995 | 31 | 42.79% | 16.55% | 36.58% | 19.39% | 49999 | 99999 | 1 |
| Superstar Hoodie | 1 | Top | 2121 | 31 | -0.67% | -15.79% | -11.19% | -21.54% | 49999 | 72249.5 | 2 |
| Washed Jeans | 2.5 | Bottom | 2277 | 30 | -6.15% | -11.06% | 11.40% | -13.39% | 37999 | 57999 | 1 |
| Black Classic Sneakers | 2.5 | Shoes | 6457 | 31 | 10.77% | 31.12% | 130.48% | 17.15% | 59999.5 | 135000 | 1 |
| Plastic Slingshot | 2 | Weapon | 2907 | 31 | 53.32% | 48.15% | 173.16% | 20.88% | 68834.5 | 175000 | 1 |
| Black "Hit Me" Shirt | 1.5 | Top | 2216 | 0 | NA | NA | NA | NA | NA | NA | NA |
| Green Camping Hat | 3 | Hat | 753 | 30 | -6.73% | NA | NA | -6.08% | NA | NA | NA |
| Green Camping Shirt | 3 | Top | 1353 | 30 | -12.20% | NA | NA | -6.20% | NA | NA | NA |
| Green Camping Shorts | 3 | Bottom | 2271 | 31 | 48.99% | -0.10% | 31.11% | 43.35% | 34999.5 | 59999 | 1 |
| Camping Boots | 3 | Shoes | 1646 | 30 | 13.81% | 6.83% | 20.19% | 3.14% | 30000 | 55000 | 1 |
| Ragged Top | 1 | Top | 2427 | 29 | 88.83% | 149.03% | 264.20% | 87.56% | 77999 | 333333 | 3 |
| Torn-up Jeans | 1 | Bottom | 3113 | 0 | NA | NA | NA | NA | NA | NA | NA |
| Heart Balloon | 1 | Cape | 3757 | 31 | 52.64% | 38.83% | 145.84% | 21.95% | 169999.5 | 405000 | 3 |
| Puffy Brown Hat | 2.5 | Hat | 1065 | 30 | -7.85% | NA | NA | -5.80% | NA | NA | NA |
| White Beanie | 2.5 | Hat | 8482 | 31 | 19.82% | 16.55% | 45.68% | 7.14% | 99999.5 | 200000 | 5 |
| Orange Hooded Vest | 2.5 | Top | 3660 | 31 | 1.07% | -3.59% | 13.82% | -8.59% | 37777 | 62500 | 2 |
| Faded Bell-Bottom Jeans | 2.5 | Bottom | 1784 | 31 | 24.16% | -6.76% | 13.63% | 10.20% | 32499 | 51999 | 3 |
| White Casual Suit | 2.5 | Top | 4850 | 31 | 11.75% | 4.89% | 40.48% | -3.45% | 49999 | 89999 | 5 |
| Race Ace Cap | 1 | Hat | 1152 | 0 | NA | NA | NA | NA | NA | NA | NA |
| Race Ace Suit | 2.5 | Overall outfit | 349 | 30 | 3.47% | 51.52% | 91.75% | 3.88% | 29999 | 78000 | 1 |
| Race Queen Boots | 2.5 | Shoes | 2089 | 30 | 13.11% | 56.92% | 102.57% | 22.23% | 38250 | 102999 | 3 |
| Race Queen Uniform | 2.5 | Overall outfit | 925 | 29 | 5.14% | 11.57% | 61.41% | 6.41% | 33950 | 64999 | 3 |
| Detective Hat | 2.5 | Hat | 988 | 30 | -1.95% | NA | NA | -5.80% | NA | NA | NA |
| Premium Trenchcoat | 2.5 | Overall outfit | 1277 | 31 | 14.33% | 21.40% | 36.57% | -3.62% | 30000 | 62499 | 2 |
| Brown Dress Shoes | 2.5 | Shoes | 1727 | 30 | 45.51% | 43.66% | 72.39% | 17.52% | 31999 | 78888 | 3 |
| Michael Wings | 1 | Cape | 4775 | 31 | 38.60% | 24.08% | 56.30% | 2.28% | 537500 | 1144444 | 4 |
| Silver Earrings | 1 | Earrings | 3729 | 29 | 49.66% | NA | NA | 21.94% | NA | NA | NA |
| Beige Checkered Hat | 2.5 | Hat | 2401 | 30 | -7.21% | NA | NA | -11.21% | NA | NA | NA |
| Brown Casual Look | 2.5 | Overall outfit | 2156 | 30 | -3.00% | 6.43% | 14.03% | -2.72% | 32000 | 58444 | 2 |
| Orange Hard-Rimmed Glasses | 1 | Eye accessory | 2486 | 31 | 9.38% | -5.65% | 32.67% | -17.58% | 105000 | 169999 | 1 |
| Stylish Pink Cotton Cap | 1 | Hat | 1610 | 0 | NA | NA | NA | NA | NA | NA | NA |
| Buddy Overall Jeans (Blue) | 2 | Overall outfit | 2776 | 0 | NA | NA | NA | NA | NA | NA | NA |
| Velcro High Tops | 2.5 | Shoes | 4392 | 31 | 24.16% | 15.74% | 44.67% | 43.90% | 39999 | 79443.5 | 2 |
| Buddy Overall Jeans (Red) | 2 | Overall outfit | 2741 | 0 | NA | NA | NA | NA | NA | NA | NA |
| Kitty Camping Hat | 2.5 | Hat | 5106 | 31 | 20.69% | 27.97% | 70.90% | -4.69% | 55555 | 121999.5 | 2 |
| Crusader T-Shirt | 2.5 | Top | 1217 | 31 | -1.34% | 45.68% | 62.09% | 9.88% | 30000 | 75000 | 1 |
| Wild Pants | 2.5 | Bottom | 921 | 30 | -11.19% | NA | NA | -4.86% | NA | NA | NA |
| Black Cardigan Set | 2.5 | Top | 3974 | 31 | 16.91% | -0.24% | 9.26% | -11.14% | 40888 | 70000 | 3 |
| Denim Wrinkled Skirt | 2.5 | Bottom | 2736 | 28 | 24.16% | NA | NA | 22.07% | NA | NA | NA |
| Green Overall | 2 | Overall outfit | 1172 | 28 | 18.10% | NA | NA | 13.32% | NA | NA | NA |
| Cherry Layered T | 2.5 | Top | 1419 | 31 | -5.59% | 14.51% | 43.14% | -4.07% | 33333 | 65499 | 3 |
## Primary-source cross-check and limitations
HeneFM indexed Frameless Glasses https://henefm.com/items/1027029?back=%2Fshops%2FCtrlAltDel&range=30d shows Nov4 typical asking275000, Nov11 458750, Nov13 579999.5, confirms early appreciation direction but not same sale statistic or full holding endpoint. Older Nov11 partial variant typical asking449999.5 vs fuller458750. Do not blend HeneFM typical asks into secondary sold medians. Secondary public pages https://maplestory-classic.com/market/frameless-glasses and /black-suit-pants opened but search for Nov25 not returned. No full HeneFM sold means; seven missing item series and further missing endpoints, no manual replacement or assumed zero. 20d late exact volume extremely thin; smoothed 43 valid items. No causal calibration or actual depletion, no future return forecast. Do not adjust scoring weights yet. Next Halloween matched Nov11–25, Nov11–Dec1, then Teddy/Tania. Full historical repo review remains incomplete, ledger unchanged, no runtime tests. No overwrite, no verbatim assistant transcript, no provider credentials or raw restricted datasets.