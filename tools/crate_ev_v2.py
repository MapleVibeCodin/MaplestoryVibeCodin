#!/usr/bin/env python3
"""Hardened wrapper around crate_ev.evaluate (original left untouched).
Adds: units validation, non-empty rows, rates within [0, 100%], tolerance in
(0, MAX_TOLERANCE], finite EV. Same CLI and exit codes as crate_ev.py."""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import crate_ev

MAX_TOLERANCE = 1e-3  # 0.1 percentage point: rounding bound for published rates

def evaluate(rows, units, tolerance=1e-4):
    if units not in ("percent", "fraction"):
        raise ValueError(f"units must be percent or fraction: {units!r}")
    if not isinstance(tolerance, (int, float)) or not math.isfinite(tolerance) \
            or not 0 < tolerance <= MAX_TOLERANCE:
        raise ValueError(f"tolerance must be in (0, {MAX_TOLERANCE}]: {tolerance!r}")
    rows = list(rows)
    if not rows:
        raise ValueError("no reward rows")
    cap = 100.0 if units == "percent" else 1.0
    for r in rows:
        try:
            rate = float(r.get("pull_rate"))
        except (TypeError, ValueError):
            raise ValueError(f"bad pull_rate for {r.get('reward_id')!r}")
        if not math.isfinite(rate) or not 0 <= rate <= cap:
            raise ValueError(f"pull_rate out of range for {r.get('reward_id')!r}: {rate}")
    res = crate_ev.evaluate(rows, units, tolerance)
    if not math.isfinite(res["ev_priced"]):
        raise ValueError("computed EV is not finite")
    return res

def main(argv=None):
    crate_ev.evaluate = evaluate  # CLI path uses the hardened version
    return crate_ev.main(argv)

if __name__ == "__main__":
    sys.exit(main())
