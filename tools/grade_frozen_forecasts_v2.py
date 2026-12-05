#!/usr/bin/env python3
"""Hardened forecast grader (original left untouched; frozen JSON never written).

  grade_frozen_forecasts_v2.py FROZEN.json PRICES.csv CATALOG.csv [--fee F]

CATALOG.csv = checkpoints/2026-12-02-black-friday-all-50-market-audit.csv
(columns Item, Source); stable id = last URL path segment. PRICES.csv columns:
item,entry_mesos,exit_mesos,entry_coupon,exit_coupon (item = name or id);
optional __CRATE__ row. Checks: catalog has exactly 50 unique items; frozen
items all in catalog; no duplicate/unexpected price rows; values finite and
positive; fee in [0,1). Result is PROVISIONAL unless all 50 items are priced.
Exit: 0 final, 2 provisional, 1 invalid."""
import csv, json, math, statistics, sys

EXPECTED = 50

def ident(source):
    return source.rstrip("/").rsplit("/", 1)[-1].lower()

def load_catalog(path):
    rows = list(csv.DictReader(open(path, newline="", encoding="utf-8-sig")))
    cat = {}
    for r in rows:
        name, i = r["Item"].strip(), ident(r["Source"])
        if not name or not i or name in cat or i in cat.values():
            raise ValueError(f"catalog duplicate/empty: {name!r}")
        cat[name] = i
    if len(cat) != EXPECTED:
        raise ValueError(f"catalog has {len(cat)} items, expected {EXPECTED}")
    return cat

def pos(v, what):
    x = float(v)
    if not math.isfinite(x) or x <= 0:
        raise ValueError(f"{what} must be finite and positive: {v!r}")
    return x

def grade(frozen, price_rows, catalog, fee=None):
    fee = frozen["evaluation"]["fee"] if fee is None else fee
    if not isinstance(fee, (int, float)) or not math.isfinite(fee) or not 0 <= fee < 1:
        raise ValueError(f"fee must be in [0,1): {fee!r}")
    by_id = {i: n for n, i in catalog.items()}
    for name, spec in frozen["lists"].items():
        its = spec["items"]
        if len(set(its)) != len(its):
            raise ValueError(f"duplicate item in list {name}")
        bad = [i for i in its if i not in catalog]
        if bad:
            raise ValueError(f"list {name} has items outside catalog: {bad}")
    rets, seen = {}, set()
    for r in price_rows:
        key = r["item"].strip()
        if key == "__CRATE__":
            canon = key
        elif key in catalog:
            canon = key
        elif key.lower() in by_id:
            canon = by_id[key.lower()]
        else:
            raise ValueError(f"unexpected item in prices: {key!r}")
        if canon in seen:
            raise ValueError(f"duplicate price row: {canon!r}")
        seen.add(canon)
        if not all((r.get(k) or "").strip() for k in
                   ("entry_mesos", "exit_mesos", "entry_coupon", "exit_coupon")):
            continue  # incomplete row = missing, never imputed
        e = pos(r["entry_mesos"], "entry_mesos") * 5000 / pos(r["entry_coupon"], "entry_coupon")
        x = pos(r["exit_mesos"], "exit_mesos") * 5000 / pos(r["exit_coupon"], "exit_coupon")
        rets[canon] = x * (1 - fee) / e - 1
    ranked = sorted((k for k in rets if k != "__CRATE__"), key=lambda k: (-rets[k], k))
    top5 = set(ranked[:5])
    out = {"priced": len(ranked), "provisional": len(ranked) < EXPECTED,
           "top5": ranked[:5], "crate": rets.get("__CRATE__"), "lists": {}}
    for name, spec in frozen["lists"].items():
        its = spec["items"]
        got = [rets[i] for i in its if i in rets]
        d = {"hits": len(top5 & set(its)), "priced": len(got),
             "missing": [i for i in its if i not in rets]}
        if got:
            d["mean"], d["median"] = statistics.mean(got), statistics.median(got)
            if out["crate"] is not None:
                d["mean_vs_crate"] = d["mean"] - out["crate"]
        out["lists"][name] = d
    return out

def main(argv=None):
    a = list(sys.argv[1:] if argv is None else argv)
    fee = None
    if "--fee" in a:
        k = a.index("--fee"); fee = float(a[k + 1]); del a[k:k + 2]
    if len(a) != 3:
        print(__doc__, file=sys.stderr); return 1
    try:
        res = grade(json.load(open(a[0])), list(csv.DictReader(open(a[1], newline=""))),
                    load_catalog(a[2]), fee)
    except (ValueError, KeyError, OSError) as e:
        print(f"INVALID: {e}", file=sys.stderr); return 1
    tag = "PROVISIONAL" if res["provisional"] else "FINAL"
    print(f"{tag}: priced {res['priced']}/{EXPECTED}; observed top5: {', '.join(res['top5'])}")
    if res["crate"] is not None:
        print(f"crate benchmark return: {res['crate']:+.2%}")
    for n, d in res["lists"].items():
        s = f"{n}: hits {d['hits']}/5, priced {d['priced']}/5"
        if "mean" in d:
            s += f", mean {d['mean']:+.2%}, median {d['median']:+.2%}"
            if "mean_vs_crate" in d:
                s += f", mean vs crate {d['mean_vs_crate']:+.2%}"
        if d["missing"]:
            s += f", MISSING {d['missing']}"
        print(s)
    return 2 if res["provisional"] else 0

if __name__ == "__main__":
    sys.exit(main())
