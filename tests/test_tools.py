import csv, io, json, os, sys, unittest
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import crate_ev_v2 as C, grade_frozen_forecasts_v2 as G
FROZEN = json.load(open(os.path.join(ROOT, "nx-economics/frozen-forecasts/2026-12-05-black-friday-frozen-forecasts.json")))
CAT = G.load_catalog(os.path.join(ROOT, "checkpoints/2026-12-02-black-friday-all-50-market-audit.csv"))

def price_rows(names, exit_mult=1.0):
    return [dict(item=n, entry_mesos="100", exit_mesos=str(100*exit_mult), entry_coupon="5000", exit_coupon="5000") for n in names]

class Crate(unittest.TestCase):
    rows = [dict(reward_id="a", pull_rate="60", price_nx="10"), dict(reward_id="b", pull_rate="40", price_nx="20")]
    def test_full(self):
        r = C.evaluate(self.rows, "percent"); self.assertTrue(r["complete"]); self.assertAlmostEqual(r["ev_priced"], 14)
    def test_unpriced_partial(self):
        rows = [self.rows[0], dict(reward_id="b", pull_rate="40", price_nx="")]
        self.assertFalse(C.evaluate(rows, "percent")["complete"])
    def test_missing_mass_partial(self):
        self.assertFalse(C.evaluate(self.rows[:1], "percent")["complete"])
    def test_empty(self):
        with self.assertRaises(ValueError): C.evaluate([], "percent", 1e-4)
    def test_bad_units(self):
        with self.assertRaises(ValueError): C.evaluate(self.rows, "pct")
    def test_bad_tolerance(self):
        for t in (0, -1, float("nan"), float("inf"), 0.5, "x"):
            with self.assertRaises(ValueError): C.evaluate(self.rows[:1], "percent", t)
    def test_rate_range(self):
        with self.assertRaises(ValueError): C.evaluate([dict(reward_id="a", pull_rate="101", price_nx="1")], "percent")
        with self.assertRaises(ValueError): C.evaluate([dict(reward_id="a", pull_rate="1.5", price_nx="1")], "fraction")
    def test_duplicate_and_nan(self):
        with self.assertRaises(ValueError): C.evaluate([self.rows[0], self.rows[0]], "percent")
        with self.assertRaises(ValueError): C.evaluate([dict(reward_id="a", pull_rate="nan", price_nx="1")], "percent")

class Grader(unittest.TestCase):
    def test_catalog(self): self.assertEqual(len(CAT), 50)
    def test_frozen_in_catalog(self): G.grade(FROZEN, [], CAT)
    def test_provisional_when_incomplete(self):
        r = G.grade(FROZEN, price_rows(list(CAT)[:10]), CAT); self.assertTrue(r["provisional"])
    def test_final_when_complete(self):
        r = G.grade(FROZEN, price_rows(list(CAT)), CAT); self.assertFalse(r["provisional"])
    def test_missing_reported(self):
        names = [n for n in CAT if n != "Love Gloves"]
        r = G.grade(FROZEN, price_rows(names), CAT)
        self.assertIn("Love Gloves", r["lists"]["primary_volume_baseline"]["missing"])
    def test_unexpected_item(self):
        with self.assertRaises(ValueError): G.grade(FROZEN, price_rows(["Not An Item"]), CAT)
    def test_duplicate_row(self):
        n = list(CAT)[0]
        with self.assertRaises(ValueError): G.grade(FROZEN, price_rows([n, n]), CAT)
    def test_name_and_id_duplicate(self):
        n = list(CAT)[0]
        with self.assertRaises(ValueError): G.grade(FROZEN, price_rows([n, CAT[n]]), CAT)
    def test_nonpositive_nonfinite(self):
        for v in ("0", "-5", "nan", "inf"):
            row = price_rows([list(CAT)[0]])[0]; row["entry_mesos"] = v
            with self.assertRaises(ValueError): G.grade(FROZEN, [row], CAT)
    def test_bad_fee(self):
        for f in (-0.1, 1, float("nan")):
            with self.assertRaises(ValueError): G.grade(FROZEN, [], CAT, f)
    def test_wrong_universe(self):
        f = json.loads(json.dumps(FROZEN)); f["lists"]["x"] = {"items": ["Bogus"]}
        with self.assertRaises(ValueError): G.grade(f, [], CAT)
    def test_fee_math(self):
        r = G.grade(FROZEN, price_rows(list(CAT), 1.0), CAT)
        self.assertAlmostEqual(r["lists"]["primary_volume_baseline"]["mean"], -0.03)
    def test_frozen_unchanged(self):
        before = open(os.path.join(ROOT, "nx-economics/frozen-forecasts/2026-12-05-black-friday-frozen-forecasts.json"), "rb").read()
        G.grade(FROZEN, [], CAT)
        self.assertEqual(before, open(os.path.join(ROOT, "nx-economics/frozen-forecasts/2026-12-05-black-friday-frozen-forecasts.json"), "rb").read())

if __name__ == "__main__":
    unittest.main()
