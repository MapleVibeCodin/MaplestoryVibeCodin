#!/usr/bin/env python3
"""Crate expected value from a CSV with columns reward,pull_rate,price_nx
(pull_rate as a fraction or percent; blank price = unpriced). Refuses to print
a full EV unless every reward is priced and rates sum to ~1; otherwise prints
the priced-only partial EV and the uncovered probability mass."""
import csv, sys

def main(path, cost_nx=None):
    rows = list(csv.DictReader(open(path)))
    rates = [float(r["pull_rate"].rstrip("%")) for r in rows]
    if sum(rates) > 1.5:
        rates = [x / 100 for x in rates]
    total = sum(rates)
    priced = [(r["reward"], p, float(r["price_nx"])) for r, p in zip(rows, rates) if r.get("price_nx", "").strip()]
    unpriced = [r["reward"] for r in rows if not r.get("price_nx", "").strip()]
    ev = sum(p * v for _, p, v in priced)
    cover = sum(p for _, p, _ in priced)
    print(f"rewards {len(rows)}, rate sum {total:.4f}, priced mass {cover:.4f}")
    if unpriced or abs(total - 1) > 0.005:
        print(f"PARTIAL EV (priced only): {ev:.2f} NX; uncovered mass {total - cover:.4f}; unpriced: {unpriced}")
        return 2
    print(f"EV per crate: {ev:.2f} NX" + (f"; vs cost {cost_nx}: {ev / cost_nx - 1:+.2%}" if cost_nx else ""))
    return 0

if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit("usage: crate_ev.py REWARDS.csv [crate_cost_nx]")
    sys.exit(main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else None))
