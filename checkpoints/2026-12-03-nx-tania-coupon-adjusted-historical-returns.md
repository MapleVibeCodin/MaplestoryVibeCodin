# Tania historical coupon-adjusted analysis — Dec 3 2026
User verbatim: ok now do next
Prewrite main 03ee99823921bc1e780ecda15bae547a3a483ca4, independently verified ref and branch. Reused exact historical blobs 13c7ac37950d557729c991ad97e92769edd6baf9, 5fd590a10bafbabf09d4cdaa35988ac22d2a74f9, dcbc32bd23a89c6f96986869669acb4ee22250d3, 86839cc9764c96692d03ef4334289958f9c639ae. All50 catalog and wearer matches, 44 with any historical price rows, 40 complete Nov18–Dec1, 44 Nov25–Dec1, 42 smoothed full. 9x1%,4x1.5%,26x2%,11x3%, sum100; newly recovered exact rates from https://maplelandhub.com/classic/en/guides/classic-cash-shop-2026-11 (derived from original Nexon rates, not direct historical table verified); dates, 3500 NX/35000 bundle, 7d expiry, one stamp and weapon compatibility from https://ms-classic.com/fashion/crates/tania-mystery-fashion-crate. Tania Sword broad includes claws, Yo Yo any weapon; Black Friday same sale end Dec2 07:59 UTC, modeled final cutoff Dec9, no post-removal data in archive. 14d post cutoff Dec23,30d Jan8 2027 future. Equal daily spend BF35.7% modeled Tania production, not actual openings. Beauty pack once/world from Nov18 and new Zenith world may affect sample, unknown quantities. Selective 5-slot coupon promotion Nov29 11/50k NX vs 55k (same guide) introduces benchmark supply and effective-price confounding; 5000 NX standalone convention retained, not true NX conversion.
Historical secondary sold medians item/coupon; .97*(P1/P0)/(C1/C0)-1. 7d Nov18–25,6d Nov25–Dec1,13d Nov18–Dec1 all PRE removal. Three-day medians of daily normalized prices Nov18–20 or Nov25–27 vs Nov29–Dec1, >=2 days; not pooled transaction median. Same-calendar comparisons with old rotations and BF, BF 4 exact and5 smoothed too sparse. Later wear observations descriptive not predictive. No current acquisition prices; HeneFM trailing24h sold averages only for any new acquisition. 
## Derived statistics
```json
{
  "coupon": {
    "11-18": 99999,
    "11-25": 124999.5,
    "12-01": 133166
  },
  "heneCoupon": {
    "11-18": 99999,
    "11-25": 125625.5,
    "12-01": 149999
  },
  "rates": {
    "sum": 100,
    "counts": {
      "1": 9,
      "2": 26,
      "3": 11,
      "1.5": 4
    }
  },
  "stats": {
    "r7": {
      "n": 40,
      "nom": -0.2262604277045691,
      "adj": -0.38101205612845823,
      "net": -0.39958169444460445,
      "positive": 1
    },
    "r6": {
      "n": 44,
      "nom": 0.21979565217391306,
      "adj": 0.14499081314985096,
      "net": 0.11064108875535539,
      "positive": 36
    },
    "r13": {
      "n": 40,
      "nom": -0.053845152379658534,
      "adj": -0.28949928204506764,
      "net": -0.31081430358371565,
      "positive": 1
    },
    "mixed": {
      "n": 44,
      "nom": 0.21979565217391306,
      "adj": 0.021589735279394673,
      "net": -0.009057956778987242,
      "positive": 7
    },
    "win4": {
      "n": 44,
      "nom": null,
      "adj": null,
      "net": 0.01712565337738281,
      "positive": 29
    },
    "win11": {
      "n": 42,
      "nom": null,
      "adj": null,
      "net": -0.09218133177086624,
      "positive": 2
    }
  },
  "thresholds": {
    "r6": [
      {
        "min": 5,
        "n": 44,
        "nom": 0.21979565217391306,
        "adj": 0.14499081314985096,
        "net": 0.11064108875535539,
        "positive": 36
      },
      {
        "min": 10,
        "n": 42,
        "nom": 0.21646231884057976,
        "adj": 0.1418618988624203,
        "net": 0.10760604189654754,
        "positive": 34
      },
      {
        "min": 20,
        "n": 25,
        "nom": 0.1864237288135593,
        "adj": 0.11366544680947466,
        "net": 0.08025548340519051,
        "positive": 17
      }
    ],
    "r13": [
      {
        "min": 5,
        "n": 40,
        "nom": -0.053845152379658534,
        "adj": -0.28949928204506764,
        "net": -0.31081430358371565,
        "positive": 1
      },
      {
        "min": 10,
        "n": 38,
        "nom": -0.053845152379658534,
        "adj": -0.28949928204506764,
        "net": -0.31081430358371565,
        "positive": 1
      },
      {
        "min": 20,
        "n": 21,
        "nom": -0.25001249999999997,
        "adj": -0.4368081941899584,
        "net": -0.45370394836425965,
        "positive": 0
      }
    ],
    "win4": [
      {
        "min": 5,
        "n": 44,
        "nom": null,
        "adj": null,
        "net": 0.01712565337738281,
        "positive": 29
      },
      {
        "min": 10,
        "n": 44,
        "nom": null,
        "adj": null,
        "net": 0.01712565337738281,
        "positive": 29
      },
      {
        "min": 20,
        "n": 44,
        "nom": null,
        "adj": null,
        "net": 0.01712565337738281,
        "positive": 29
      }
    ],
    "win11": [
      {
        "min": 5,
        "n": 42,
        "nom": null,
        "adj": null,
        "net": -0.09218133177086624,
        "positive": 2
      },
      {
        "min": 10,
        "n": 42,
        "nom": null,
        "adj": null,
        "net": -0.09218133177086624,
        "positive": 2
      },
      {
        "min": 20,
        "n": 42,
        "nom": null,
        "adj": null,
        "net": -0.09218133177086624,
        "positive": 2
      }
    ]
  },
  "pull13": {
    "1": {
      "n": 7,
      "nom": -0.5000076923076924,
      "adj": -0.6245383147580983,
      "net": -0.6358021653153554,
      "positive": 1
    },
    "2": {
      "n": 20,
      "nom": -0.053845152379658534,
      "adj": -0.28949928204506764,
      "net": -0.31081430358371565,
      "positive": 0
    },
    "3": {
      "n": 10,
      "nom": 0.10002200044000875,
      "adj": -0.17395506343961342,
      "net": -0.19873641153642507,
      "positive": 0
    },
    "1.5": {
      "n": 3,
      "nom": -0.52,
      "adj": -0.6395512368021867,
      "net": -0.6503646996981212,
      "positive": 0
    }
  },
  "pullSmooth": {
    "1": {
      "n": 8,
      "nom": null,
      "adj": null,
      "net": -0.4859141343841716,
      "positive": 1
    },
    "2": {
      "n": 20,
      "nom": null,
      "adj": null,
      "net": -0.08771796628798884,
      "positive": 0
    },
    "3": {
      "n": 10,
      "nom": null,
      "adj": null,
      "net": -0.04046293973652065,
      "positive": 1
    },
    "1.5": {
      "n": 4,
      "nom": null,
      "adj": null,
      "net": -0.4995550955430501,
      "positive": 0
    }
  },
  "slotSmooth": {
    "Top": {
      "n": 6,
      "nom": null,
      "adj": null,
      "net": -0.08250158445039935,
      "positive": 0
    },
    "Bottom": {
      "n": 6,
      "nom": null,
      "adj": null,
      "net": -0.06391917497664085,
      "positive": 0
    },
    "Gloves": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": -0.24934709929557958,
      "positive": 0
    },
    "Shoes": {
      "n": 6,
      "nom": null,
      "adj": null,
      "net": -0.16189154241091458,
      "positive": 0
    },
    "Cape": {
      "n": 3,
      "nom": null,
      "adj": null,
      "net": -0.5116161614776917,
      "positive": 1
    },
    "Weapon": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": -0.4726260746837248,
      "positive": 0
    },
    "Eye accessory": {
      "n": 2,
      "nom": null,
      "adj": null,
      "net": -0.5711876373689916,
      "positive": 0
    },
    "Earrings": {
      "n": 1,
      "nom": null,
      "adj": null,
      "net": -0.17680719606889483,
      "positive": 0
    },
    "Hat": {
      "n": 8,
      "nom": null,
      "adj": null,
      "net": -0.14044240919346163,
      "positive": 0
    },
    "Overall outfit": {
      "n": 5,
      "nom": null,
      "adj": null,
      "net": -0.08870272195597761,
      "positive": 1
    },
    "Face accessory": {
      "n": 1,
      "nom": null,
      "adj": null,
      "net": -0.4985900239906811,
      "positive": 0
    }
  },
  "correlations": {
    "r7": {
      "n": 40,
      "wear": -0.5363086583274873,
      "wearPerPull": -0.6305313916087046,
      "pull": 0.6118116408686559
    },
    "r6": {
      "n": 44,
      "wear": -0.3765705924448127,
      "wearPerPull": -0.5260078682116925,
      "pull": 0.5687843924221349
    },
    "r13": {
      "n": 40,
      "wear": -0.5789375800749728,
      "wearPerPull": -0.6659471677418826,
      "pull": 0.6089584032958885
    },
    "win4": {
      "n": 44,
      "wear": -0.24933051444679352,
      "wearPerPull": -0.4555320648343904,
      "pull": 0.6677651316731172
    },
    "win11": {
      "n": 42,
      "wear": -0.5780281352189086,
      "wearPerPull": -0.6942497204550157,
      "pull": 0.6863886066569161
    }
  },
  "comparisons": {
    "Founder": {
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
        "net": -0.0017043128162774202,
        "positive": 25
      }
    },
    "Grand Launch": {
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
        "net": -0.004044546339507127,
        "positive": 21
      }
    },
    "Halloween": {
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
        "net": 0.013217933633583256,
        "positive": 27
      }
    },
    "Teddy Bear": {
      "calendar6": {
        "n": 50,
        "nom": 0.20751205221076796,
        "adj": 0.13346051372212042,
        "net": 0.09945669831045689,
        "positive": 44
      },
      "calendar13": {
        "n": 50,
        "nom": 0.1771339924498463,
        "adj": -0.1160489756319768,
        "net": -0.14256750636301752,
        "positive": 4
      },
      "smooth4": {
        "n": 50,
        "nom": null,
        "adj": null,
        "net": 0.04295977736426537,
        "positive": 38
      }
    },
    "Black Friday": {
      "calendar6": {
        "n": 4,
        "nom": 0.2579526791694032,
        "adj": 0.1808078332294717,
        "net": 0.14538359823258745,
        "positive": 2
      },
      "calendar13": {
        "n": 0,
        "nom": null,
        "adj": null,
        "net": null,
        "positive": 0
      },
      "smooth4": {
        "n": 5,
        "nom": null,
        "adj": null,
        "net": -0.09611762499999998,
        "positive": 2
      }
    }
  },
  "entryBands": [
    {
      "band": "under50k",
      "n": 7,
      "nom": 0.20454545454545459,
      "adj": -0.09546475144488153,
      "net": -0.12260080890153502,
      "positive": 0
    },
    {
      "band": "50–100k",
      "n": 23,
      "nom": -0.06602363809265044,
      "adj": -0.2986445322802138,
      "net": -0.3196851963118075,
      "positive": 0
    },
    {
      "band": "100k+",
      "n": 10,
      "nom": -0.5100038461538462,
      "adj": -0.6320447757801425,
      "net": -0.6430834325067383,
      "positive": 1
    }
  ],
  "noCloak": {
    "r7": {
      "n": 39,
      "nom": -0.23583752207580488,
      "adj": -0.38867368565521,
      "net": -0.40701347508555363,
      "positive": 0
    },
    "r6": {
      "n": 43,
      "nom": 0.22219999999999995,
      "adj": 0.14724771262934988,
      "net": 0.11283028125046934,
      "positive": 35
    },
    "r13": {
      "n": 39,
      "nom": -0.06602363809265044,
      "adj": -0.2986445322802138,
      "net": -0.3196851963118075,
      "positive": 0
    },
    "win4": {
      "n": 43,
      "nom": null,
      "adj": null,
      "net": 0.017136473978169864,
      "positive": 29
    },
    "win11": {
      "n": 41,
      "nom": null,
      "adj": null,
      "net": -0.09565994158575486,
      "positive": 1
    }
  },
  "missing": [
    "Orange Hooded Zip-Up",
    "Prep School Uniform Pants",
    "Prep Uniform",
    "Pre-School Pants",
    "Skull Shirt",
    "Muscle Man T"
  ],
  "lowEndpoint": 0,
  "paletteDerived": {
    "floors": {
      "nov18": 48053.8,
      "nov25": 50439.806,
      "dec1": 60576.306,
      "dec2": 64019.806,
      "latestSoldAvg": 60896.6
    },
    "bands": [
      {
        "label": "at or below proxy floor",
        "n": 30,
        "nom": 0.22222222222222232,
        "adj": 0.14726857205793298,
        "net": 0.11285051489619491,
        "positive": 30
      },
      {
        "label": "above floor to 1.5x",
        "n": 6,
        "nom": 0.09728495262675307,
        "adj": 0.029993169696978406,
        "net": -0.0009066253939309377,
        "positive": 3
      },
      {
        "label": "above 1.5x to 3x",
        "n": 1,
        "nom": 0,
        "adj": -0.06132571377078222,
        "net": -0.08948594235765883,
        "positive": 0
      },
      {
        "label": "above 3x",
        "n": 7,
        "nom": 0.05555444444444446,
        "adj": -0.00917818528503267,
        "net": -0.038902839726481675,
        "positive": 3
      }
    ]
  },
  "cloakPatch": {
    "pre": 50000,
    "post": 800000,
    "nom": 15,
    "adj": 14.354493395947168
  }
}
```
## All50 item results
| Item | Pull% | Slot | Later wear | Days | First7d net NX | Next6d net NX | Full13d net NX | Smoothed late6d net NX | Smoothed full net NX | Nov18 median | Dec1 median | Dec1 sales |
|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Tania Tailored Jacket | 2 | Top | 1972 | 14 | -41.80% | 11.28% | -33.23% | 1.71% | -8.67% | 59999 | 54999 | 15 |
| Tania Tartan Pants | 2 | Bottom | 1131 | 14 | -30.16% | 11.29% | -19.88% | -1.33% | -8.43% | 50000 | 55000 | 13 |
| Tania Gloves | 1 | Gloves | 5573 | 14 | -51.22% | 1.76% | -48.83% | -6.76% | -46.02% | 350000 | 245875 | 50 |
| Tania En Fuego | 2 | Shoes | 2362 | 14 | -58.01% | 14.81% | -50.30% | -2.04% | -22.81% | 85000 | 58000 | 9 |
| Tania Cloak | 1 | Cape | 4878 | 14 | 183.90% | 3.19% | 202.02% | -3.79% | 465.86% | 204999.5 | 849999.5 | 42 |
| Tania Sword | 1 | Weapon | 5556 | 13 | NA | -3.89% | NA | -8.50% | -30.34% | NA | NA | NA |
| Tania Bolero | 2 | Top | 2119 | 14 | -41.80% | 11.29% | -33.23% | -1.02% | -13.90% | 59999 | 55000 | 17 |
| Tania Tartan Skirt | 2 | Bottom | 2501 | 14 | -49.78% | 14.57% | -40.69% | 8.77% | -18.01% | 69999 | 56999 | 21 |
| Sky Rider Jacket | 3 | Top | 2376 | 14 | -36.51% | 11.28% | -27.16% | 2.81% | -8.67% | 55000 | 54999 | 21 |
| Denim Cargos | 3 | Bottom | 3997 | 14 | -28.61% | 8.87% | -19.88% | 2.82% | -5.09% | 50000 | 55000 | 14 |
| White Toy Shades | 1.5 | Eye accessory | 3589 | 14 | -65.24% | -2.44% | -65.04% | 1.67% | -50.05% | 125000 | 60000 | 40 |
| Beaded Cross Earrings | 1.5 | Earrings | 6333 | 14 | -54.26% | 42.89% | -32.62% | 19.87% | -17.68% | 99999 | 92500 | 22 |
| Yo Yo | 1 | Weapon | 4461 | 14 | -64.18% | -15.02% | -68.62% | -23.62% | -64.18% | 649999 | 279999.5 | 34 |
| Pink Sweater | 3 | Top | 869 | 14 | -30.16% | 11.29% | -19.87% | 2.80% | -2.84% | 49999 | 55000 | 25 |
| Pink Layered Skirt | 3 | Bottom | 286 | 14 | -22.40% | 11.29% | -10.97% | 3.63% | -0.51% | 45000 | 55000 | 14 |
| Winged Cap | 2 | Hat | 4137 | 14 | -51.50% | 9.26% | -45.37% | 8.74% | -20.10% | 80000 | 59999 | 26 |
| Orange Hooded Zip-Up | 2 | Top | 1141 | 0 | NA | NA | NA | NA | NA | NA | NA | NA |
| Light Blue Ripped Jeans | 2 | Bottom | 2175 | 14 | -37.38% | 8.87% | -29.71% | 1.55% | -6.88% | 56999.5 | 55000 | 13 |
| Penguin Slippers | 1 | Shoes | 3970 | 14 | -54.35% | -8.95% | -57.15% | -14.78% | -44.42% | 169999 | 99999 | 21 |
| Dragonfly Wings | 1 | Cape | 3267 | 14 | -59.89% | -17.99% | -66.09% | -20.56% | -61.07% | 665833 | 309999 | 37 |
| Man's Shirts | 2 | Overall outfit | 7590 | 14 | -26.55% | 2.80% | -22.15% | -3.35% | -13.64% | 327500 | 350000 | 58 |
| Tweed Headband | 2 | Hat | 3952 | 14 | -51.50% | 7.44% | -46.28% | 2.07% | -30.36% | 80000 | 58999 | 25 |
| Prep School Uniform | 2 | Top | 793 | 14 | -22.40% | 10.68% | -11.46% | 1.89% | -0.51% | 45000 | 54699 | 18 |
| Prep School Uniform Pants | 2 | Bottom | 477 | 0 | NA | NA | NA | NA | NA | NA | NA | NA |
| Blue Book Bag | 1 | Cape | 2978 | 14 | -64.85% | 0.49% | -63.58% | 2.26% | -51.16% | 130000 | 64999 | 16 |
| Prep Uniform | 2 | Overall outfit | 535 | 0 | NA | NA | NA | NA | NA | NA | NA | NA |
| Moon Bunny Headgear | 2 | Hat | 2001 | 14 | -37.14% | 13.98% | -26.14% | 2.94% | -6.88% | 55555 | 56333 | 20 |
| Moon Bunny Costume | 2 | Overall outfit | 1859 | 14 | -30.85% | 8.25% | -22.83% | -1.28% | -8.87% | 50500 | 53500 | 18 |
| Moon Bunny Gloves | 2 | Gloves | 3747 | 14 | -40.70% | 11.29% | -31.97% | 4.16% | -3.85% | 58888 | 55000 | 13 |
| Moon Bunny Paws | 2 | Shoes | 1851 | 14 | -30.16% | 17.36% | -15.50% | 0.05% | -8.67% | 50000 | 58000 | 11 |
| White Tiger Hat | 2 | Hat | 2629 | 14 | -55.38% | 10.85% | -49.01% | 4.76% | -19.42% | 79999 | 56000 | 25 |
| Monotone Jacket | 2 | Top | 2567 | 14 | -39.21% | 11.40% | -30.19% | 1.85% | -7.83% | 60000 | 57500 | 16 |
| Pre-School Pants | 2 | Bottom | 239 | 0 | NA | NA | NA | NA | NA | NA | NA | NA |
| Red Hip Hop | 3 | Overall outfit | 1632 | 12 | NA | 9.26% | NA | 5.57% | NA | NA | NA | NA |
| 5 O'Clock Shadow | 1.5 | Face accessory | 3310 | 13 | NA | 8.03% | NA | -0.46% | -49.86% | NA | NA | NA |
| Blue Aviator Shades | 1 | Eye accessory | 2392 | 14 | -73.45% | -8.95% | -75.08% | -6.26% | -64.19% | 190000 | 65000 | 27 |
| Skull Shirt | 2 | Top | 2381 | 0 | NA | NA | NA | NA | NA | NA | NA | NA |
| Jewel Chain Jeans | 3 | Bottom | 1910 | 14 | -22.40% | 11.29% | -10.97% | 4.06% | -5.90% | 45000 | 55000 | 21 |
| Angelic Ribbon | 1.5 | Hat | 3553 | 14 | -71.55% | -0.67% | -70.86% | -2.79% | -57.87% | 149999 | 60000 | 23 |
| Strawberry Milk Dress | 2 | Overall outfit | 2619 | 14 | -50.11% | 13.31% | -41.73% | 0.96% | -23.89% | 70000 | 56000 | 13 |
| Strawberry Shoes | 2 | Shoes | 1456 | 14 | -30.16% | 11.85% | -19.47% | 0.84% | -9.57% | 50000 | 55277.5 | 10 |
| Strawberry Milk Frill Bonnet | 2 | Hat | 1121 | 14 | -41.80% | 11.28% | -33.23% | 0.96% | -8.67% | 59999 | 54999.5 | 20 |
| Leopard Print Hat | 3 | Hat | 1722 | 14 | -30.16% | 11.29% | -19.88% | 5.08% | -3.00% | 50000 | 55000 | 14 |
| Leopard Print Coat | 3 | Overall outfit | 1235 | 14 | -30.16% | 11.29% | -19.87% | 1.71% | -6.60% | 49999 | 55000 | 27 |
| Leopard Print Shoes | 3 | Shoes | 715 | 14 | -20.64% | 7.24% | -12.26% | 3.19% | -0.51% | 44000 | 53000 | 17 |
| Red Loose-Fit Beanie | 2 | Hat | 2289 | 14 | -30.16% | 11.29% | -19.88% | 2.94% | -6.88% | 50000 | 55000 | 9 |
| Rising Star Baggy Digs | 3 | Overall outfit | 943 | 14 | -24.09% | 11.29% | -12.91% | 3.29% | 1.70% | 46000 | 55000 | 23 |
| Booster Shoes | 3 | Shoes | 5571 | 14 | -61.20% | 16.55% | -53.38% | 6.86% | -27.09% | 99999 | 63999 | 23 |
| Moon and Sun Cape | 1 | Cape | 4411 | 11 | NA | -25.33% | NA | -25.12% | NA | NA | NA | NA |
| Muscle Man T | 2 | Top | 1446 | 0 | NA | NA | NA | NA | NA | NA | NA | NA |
## Patch shock and historical palette recovery
Tania Cloak Nov24 patch restored flame wings, independent patch sources https://meowdb.com/msclassic/patch-notes/2026-11-24 and https://ms-classic.com/news/november-24-maintenance-v2-1-0 ; secondary daily median Nov23 50k -> Nov24 800k (16x), Nov25 750k, Dec1 849999.5. Only positive exact 13d, exclude sensitivity yields 0/39 positive. Separate event-driven cosmetic shock, not regular scarcity evidence. HeneFM https://henefm.com/items/1107063?back=%2Fshops%2FDevis&chart=common&range=30d Nov25 typical ask875k, Dec1 1M, asking only; corroborates premium but not exact sale statistic. 
New historical Palette typical asking observations from https://henefm.com/items/2430045?back=%2Fshops%2FMaxMillie&range=30d: derived hypothetical net conversion floors Nov18 48053.8, Nov25 50439.806, Dec1 60576.306, Dec2 64019.806; retrieved 24h sold average313.9k yields floor60896.6. Ask-derived floors not guaranteed executable and no contemporaneous sold average history. Mixed secondary item sold median/primary asking floor bands explicitly proxy. New source can support prior cohort palette sensitivity later, not full authorized sold history. Do not archive bulk provider data or credentials. 
## Next
Historical 276 rewards assessed, incomplete primary historical and Teddy rates; not all equivalent 14/30d. Consolidate comparable holding windows, validate source provenance, separate in-sale vs post-cutoff, special patch effects, missing data and lookahead. Then apply to Black Friday all50 with updated HeneFM sold averages, avoid false prediction or calibrated weights. Full repo recovery remains incomplete, prior ledger unchanged; no runtime tests. Exact user message and structured record, not full verbatim assistant reply. Append only.