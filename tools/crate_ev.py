#!/usr/bin/env python3
"""Crate expected value.

  crate_ev.py REWARDS.csv --units percent|fraction [--cost-nx N] [--tolerance 1e-4]

CSV columns: reward_id,reward,pull_rate,price_nx. Units are explicit (no
guessing). price_nx blank = unpriced. Rejects duplicates, negative or
non-finite values. A full EV is printed only when every reward is priced and
the rates account for 100% within the tolerance; otherwise it prints the
priced-only partial EV, the unpriced mass and the unaccounted mass separately.
Exit codes: 0 full EV, 2 partial, 1 invalid input."""
import argparse, csv, math, sys

def num(text, what):
    v = float(text)
    if not math.isfinite(v) or v < 0:
        raise ValueError(f"{what} must be finite and non-negative: {text!r}")
    return v

MAX_TOLERANCE = 1e-3  # rounding allowance for published pull rates

def evaluate(rows, units, tolerance=1e-4):
    if units not in ("percent", "fraction"):
        raise ValueError(f"units must be percent or fraction, not {units!r}")
    if not (isinstance(tolerance, (int, float)) and math.isfinite(tolerance) and 0 <= tolerance <= MAX_TOLERANCE):
        raise ValueError(f"tolerance must be between 0 and {MAX_TOLERANCE}")
    if not rows:
        raise ValueError("no reward rows")
    scale = 100.0 if units == "percent" else 1.0
    seen, priced, unpriced = set(), [], []
    for r in rows:
        rid = (r.get("reward_id") or "").strip()
        if not rid:
            raise ValueError("every row needs reward_id")
        if rid in seen:
            raise ValueError(f"duplicate reward_id {rid}")
        seen.add(rid)
        rate = num(r["pull_rate"], f"pull_rate of {rid}") / scale
        if rate > 1:
            raise ValueError(f"pull_rate of {rid} exceeds 100%")
        price = (r.get("price_nx") or "").strip()
        if price:
            priced.append((rate, num(price, f"price_nx of {rid}")))
        else:
            unpriced.append((rid, rate))
    total = sum(p for p, _ in priced) + sum(p for _, p in unpriced)
    if total > 1 + tolerance:
        raise ValueError(f"pull rates sum to {total:.6f} > 1")
    ev = sum(p * v for p, v in priced)
    if not math.isfinite(ev):
        raise ValueError("EV is not finite")
    return {
        "ev_priced": ev,
        "priced_mass": sum(p for p, _ in priced),
        "unpriced_mass": sum(p for _, p in unpriced),
        "unaccounted_mass": max(0.0, 1 - total),
        "unpriced": [rid for rid, _ in unpriced],
        "complete": not unpriced and abs(1 - total) <= tolerance,
    }

def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--units", choices=["percent", "fraction"], required=True)
    ap.add_argument("--cost-nx", type=float)
    ap.add_argument("--tolerance", type=float, default=1e-4)
    a = ap.parse_args(argv)
    try:
        if a.cost_nx is not None and (not math.isfinite(a.cost_nx) or a.cost_nx <= 0):
            raise ValueError("--cost-nx must be positive")
        res = evaluate(list(csv.DictReader(open(a.csv, newline=""))), a.units, a.tolerance)
    except (ValueError, KeyError) as e:
        print(f"INVALID: {e}", file=sys.stderr)
        return 1
    print(f"priced mass {res['priced_mass']:.6f}, unpriced mass {res['unpriced_mass']:.6f}, "
          f"unaccounted mass {res['unaccounted_mass']:.6f}")
    if not res["complete"]:
        print(f"PARTIAL EV (priced only): {res['ev_priced']:.2f} NX; unpriced: {res['unpriced']}")
        return 2
    line = f"EV per crate: {res['ev_priced']:.2f} NX"
    if a.cost_nx:
        line += f"; vs cost {a.cost_nx:g}: {res['ev_priced'] / a.cost_nx - 1:+.2%}"
    print(line)
    return 0

if __name__ == "__main__":
    sys.exit(main())
