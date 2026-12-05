import csv
import json
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import summarize_daily as sd  # noqa: E402


class SummarizeTests(unittest.TestCase):
    def test_flatten_and_missing_stay_blank(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "2026-12-05.jsonl"), "w") as fh:
                fh.write(json.dumps({"itemId": 1, "label": "A", "collectedUtc": "t",
                                     "response": {"asOf": "2026-12-05T00:00:00Z", "price": {"lowest": 100, "median": 120},
                                                  "listings": [1, 2], "flag": True}}) + "\n")
                fh.write("not json\n")
                fh.write(json.dumps({"itemId": 2, "label": "B", "response": {"price": {"lowest": 5}}}) + "\n")
            out = os.path.join(d, "s.csv")
            self.assertEqual(sd.main([d, "--out", out]), 0)
            rows = list(csv.DictReader(open(out)))
            self.assertEqual([r["itemId"] for r in rows], ["1", "2"])
            self.assertEqual(rows[0]["price.median"], "120")
            self.assertEqual(rows[1]["price.median"], "")  # missing stays blank, not 0
            self.assertEqual(rows[0]["asOf"], "2026-12-05T00:00:00Z")
            self.assertNotIn("flag", rows[0])


if __name__ == "__main__":
    unittest.main()
