#!/usr/bin/env python3
"""Grade frozen NX forecast lists. Reads the frozen JSON (never writes it) and a
prices CSV with columns: item,entry_mesos,exit_mesos,entry_coupon,exit_coupon
(medians over the entry and outcome windows). Optional crate row named
__CRATE__ gives the benchmark. Prints per-list results; missing items are
reported, never imputed."""
import csv, json, statistics, sys

def nx(mesos, coupon):
    return float(mesos) * 5000.0 / float(coupon)

def main(frozen_path, prices_path, fee=None):
    frozen = json.load(open(frozen_path))
    fee = frozen["evaluation"]["fee"] if fee is None else fee
    rows = {}
    for r in csv.DictReader(open(prices_path)):
        if all(r.get(k) for k in ("entry_mesos", "exit_mesos", "entry_coupon", "exit_coupon")):
            e, x = nx(r["entry_mesos"], r["entry_coupon"]), nx(r["exit_mesos"], r["exit_coupon"])
            rows[r["item"].strip()] = x * (1 - fee) / e - 1
    ranked = sorted((k for k in rows if k != "__CRATE__"), key=rows.get, reverse=True)
    top5 = set(ranked[:5])
    crate = rows.get("__CRATE__")
    print(f"priced items: {len(ranked)}; observed top5: {', '.join(ranked[:5])}")
    if crate is not None:
        print(f"crate benchmark return: {crate:+.2%}")
    for name, spec in frozen["lists"].items():
        items = spec["items"]
        got = [rows[i] for i in items if i in rows]
        missing = [i for i in items if i not in rows]
        hits = len(top5 & set(items))
        line = f"{name}: hits {hits}/5, priced {len(got)}/5"
        if got:
            line += f", mean {statistics.mean(got):+.2%}, median {statistics.median(got):+.2%}"
            if crate is not None:
                line += f", mean vs crate {statistics.mean(got) - crate:+.2%}"
        if missing:
            line += f", MISSING {missing}"
        print(line)

if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit("usage: grade_frozen_forecasts.py FROZEN.json PRICES.csv [fee]")
    main(sys.argv[1], sys.argv[2], float(sys.argv[3]) if len(sys.argv) > 3 else None)
