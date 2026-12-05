#!/usr/bin/env python3
"""Summarize private daily HeneFM watchlist snapshots (JSONL from Collect-DailyMarket.ps1) into one
derived CSV row per item per day. Runs anywhere (cloud or Windows). Does not fetch anything.

Usage: python3 summarize_daily.py <snapshot.jsonl or folder> [--out daily_summary.csv]

Numeric fields of each response are flattened (dotted keys). Missing fields stay blank, never 0.
The CSV contains derived values for personal analysis; keep raw JSONL private (HeneFM terms).
"""
import argparse
import csv
import glob
import json
import os
import sys


def flatten(obj, prefix=""):
    out = {}
    if isinstance(obj, dict):
        for k, v in obj.items():
            out.update(flatten(v, f"{prefix}{k}."))
    elif isinstance(obj, list):
        return out  # lists (e.g. listings) are summarized by count only
    elif isinstance(obj, (int, float)) and not isinstance(obj, bool):
        out[prefix[:-1]] = obj
    elif isinstance(obj, str) and prefix[:-1].lower().endswith(("asof", "updatedat", "timestamp")):
        out[prefix[:-1]] = obj
    return out


def load(paths):
    rows = []
    for p in paths:
        day = os.path.basename(p).split(".")[0]
        with open(p, encoding="utf-8-sig") as fh:
            for n, line in enumerate(fh, 1):
                line = line.strip()
                if not line:
                    continue
                try:
                    rec = json.loads(line)
                except ValueError:
                    print(f"skip malformed line {p}:{n}", file=sys.stderr)
                    continue
                row = {"day": day, "itemId": rec.get("itemId"), "label": rec.get("label"),
                       "collectedUtc": rec.get("collectedUtc")}
                row.update(flatten(rec.get("response") or {}))
                rows.append(row)
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--out", default="daily_summary.csv")
    a = ap.parse_args(argv)
    paths = sorted(glob.glob(os.path.join(a.src, "*.jsonl"))) if os.path.isdir(a.src) else [a.src]
    rows = load(paths)
    if not rows:
        print("no records", file=sys.stderr)
        return 1
    fixed = ["day", "itemId", "label", "collectedUtc"]
    extra = sorted({k for r in rows for k in r} - set(fixed))
    with open(a.out, "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=fixed + extra, restval="")
        w.writeheader()
        w.writerows(sorted(rows, key=lambda r: (r["day"], str(r["itemId"]))))
    print(f"{len(rows)} rows, {len(paths)} day files -> {a.out}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
