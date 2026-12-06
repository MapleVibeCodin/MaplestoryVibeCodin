"""Manual, single-image NX observation notebook. No capture, client control, feed, or transactions.
Requires Windows PowerShell and the existing offline WinRT OCR helper. Python stdlib only.
Use only saved screenshots you are permitted to analyze; records stay under MapleResearch.
"""
import argparse
import csv
import datetime as dt
import hashlib
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parent.parent
HELPER = ROOT / "Scanner Nov 20" / "SHOP_OCR.ps1"
CATALOG = ROOT / "checkpoints" / "2026-12-02-black-friday-all-50-market-audit.csv"
HOME = Path.home() / "MapleResearch" / "Database"
DB = HOME / "nx_manual_observations.sqlite3"
PRICE = re.compile(r"(?:[0-9]{1,3}(?:,[0-9]{3})+|[0-9]+)(?:\s*mesos?)?", re.I)

def price(text):
    text = text.strip()
    if not PRICE.fullmatch(text):
        raise ValueError("Enter one positive integer meso price, without abbreviations.")
    n = int(re.sub(r"\s*mesos?$", "", text, flags=re.I).replace(",", ""))
    if not 0 < n <= 2**63-1:
        raise ValueError("Price outside positive SQLite integer range.")
    return n

def catalog_names(path=CATALOG):
    # Read only existing item names, not market history or prices.
    with open(path, encoding="utf-8-sig", newline="") as f:
        names = {row["Item"].strip() for row in csv.DictReader(f) if row.get("Item")}
    if not names:
        raise ValueError("Catalog is empty.")
    return sorted(names)

def suggestions(lines, names):
    # Deliberately conservative: single manually supplied item image; never pair rows automatically.
    lines = [x.strip() for x in lines if isinstance(x, str) and x.strip()]
    hits = sorted({name for name in names if any(name.casefold() == x.casefold() for x in lines)})
    amounts = set()
    for x in lines:
        try:
            amounts.add(price(x))
        except ValueError:
            pass
    return hits, sorted(amounts)

def ocr(path):
    if os.name != "nt":
        raise RuntimeError("Windows is required for the existing WinRT OCR helper.")
    if not HELPER.is_file():
        raise FileNotFoundError(HELPER)
    p = Path(path).resolve(strict=True)
    if not p.is_file() or p.suffix.lower() not in (".png", ".jpg", ".jpeg", ".bmp"):
        raise ValueError("Select one saved PNG, JPEG or BMP image.")
    result = subprocess.run(
        ["powershell.exe", "-NoProfile", "-File", str(HELPER)],
        input=json.dumps(str(p)) + "\n", encoding="utf-8", capture_output=True,
        timeout=45, check=True,
    )
    reply = json.loads(result.stdout.strip())
    if not reply.get("ok"):
        raise RuntimeError(reply.get("error", "OCR failed"))
    return [x["text"] for x in reply.get("lines", []) if isinstance(x, dict) and isinstance(x.get("text"), str)]

def store(dbpath, image_hash, name, amount, names, captured_at):
    # Use explicit connection lifetime for Windows file handles.
    if name not in names:
        raise ValueError("Select an exact name in the current NX catalog.")
    if type(amount) is not int or not 0 < amount <= 2**63-1:
        raise ValueError("Invalid integer price.")
    if dt.datetime.fromisoformat(captured_at).tzinfo is None:
        raise ValueError("Observation timestamp requires a timezone.")
    conn = sqlite3.connect(dbpath)
    try:
        with conn:
            conn.execute("""CREATE TABLE IF NOT EXISTS manual_observation (
              image_sha TEXT NOT NULL, item TEXT NOT NULL, price INTEGER NOT NULL CHECK(price>0),
              observed_at TEXT NOT NULL, kind TEXT NOT NULL CHECK(kind='asking'),
              PRIMARY KEY(image_sha,item,price))""")
            result = conn.execute("INSERT OR IGNORE INTO manual_observation VALUES (?,?,?,?, 'asking')",
                                  (image_hash, name, amount, captured_at))
            return result.rowcount == 1
    finally:
        conn.close()

def main():
    import tkinter as tk
    from tkinter import filedialog
    root = tk.Tk()
    root.withdraw()
    try:
        filename = filedialog.askopenfilename(
            title="Select one saved screenshot or manually cropped NX item image",
            filetypes=[("Saved images", "*.png *.jpg *.jpeg *.bmp")])
    finally:
        root.destroy()
    if not filename:
        print("Cancelled; nothing saved.")
        return
    names = catalog_names()
    image_hash = hashlib.sha256(Path(filename).read_bytes()).hexdigest()
    lines = ocr(filename)
    hits, amounts = suggestions(lines, names)
    print("\nOCR text (verify against the original image):")
    for line in lines:
        print(" ", line)
    print("\nExact catalog matches:", ", ".join(hits) or "none")
    print("Standalone number candidates:", ", ".join(f"{n:,}" for n in amounts) or "none")
    print("These numbers are not automatically associated with an item.")
    print("Catalog: existing 50-item Black Friday reward list only. Other items are not covered.")
    name = input("Exact NX name (blank cancels): ").strip()
    if not name:
        return
    if name not in names:
        print("Name outside catalog; not saved.")
        return
    amount = price(input("Confirm displayed asking price in mesos: "))
    if input(f"Save {name} at {amount:,} mesos as a manual asking-price observation? [y/N] ").strip().lower() != "y":
        return
    HOME.mkdir(parents=True, exist_ok=True)
    timestamp = dt.datetime.now(dt.timezone.utc).isoformat()
    inserted = store(DB, image_hash, name, amount, names, timestamp)
    print("Saved." if inserted else "Exact duplicate; not saved again.")
    print("Local database:", DB)

class Tests(unittest.TestCase):
    def test_prices(self):
        self.assertEqual(price("1,250,000 mesos"), 1250000)
        for bad in ("0", "-2", "1.2m", "12,34", "12 34", "100k", "2.0"):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                price(bad)
    def test_candidates(self):
        self.assertEqual(suggestions(["Example Ribbon", "150,000", "Example Ribbon Blue", "Stats +5"], ["Example Ribbon"]),
                         (["Example Ribbon"], [150000]))
    def test_ambiguous(self):
        self.assertEqual(suggestions(["Ribbon", "100", "200"], ["Ribbon Blue"]), ([], [100, 200]))
    def test_storage(self):
        with tempfile.TemporaryDirectory() as directory:
            p = Path(directory) / "test.db"
            args = (p, "fake-image", "Example Ribbon", 150000, ["Example Ribbon"], "2026-12-06T03:00:00+00:00")
            self.assertTrue(store(*args))
            self.assertFalse(store(*args))
            conn = sqlite3.connect(p)
            try:
                self.assertEqual(conn.execute("SELECT item,price,kind FROM manual_observation").fetchall(),
                                 [("Example Ribbon",150000,"asking")])
            finally:
                conn.close()
            p.unlink()
    def test_reject_non_catalog(self):
        with tempfile.TemporaryDirectory() as directory:
            with self.assertRaises(ValueError):
                store(Path(directory)/"x.db", "fake-image", "Unknown", 100, ["Example Ribbon"], "2026-12-06T03:00:00+00:00")

if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--test", action="store_true")
    args = ap.parse_args()
    if args.test:
        unittest.main(argv=["nx_manual_snapshot", "-v"])
    else:
        main()
