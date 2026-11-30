"""Research-only endpoint accounting. Not integrated into the scanner."""
from dataclasses import dataclass
from math import isfinite
import unittest


@dataclass(frozen=True)
class Reading:
    at: float
    value: int
    evidence: str
    verified: bool = False


def endpoint_rate(readings, start, end, tolerance=2.0):
    """Use independently verified endpoints; intermediate errors cannot veto them.
    Caller must supply one session/epoch and independently verified timestamps.
    No inference about spending, transfers or gross pickups.
    """
    if not (isfinite(start) and isfinite(end) and end-start >= 60
            and 0 <= tolerance <= 5):
        return {"status": "invalid_window"}
    groups = {}
    for r in readings:
        if (r.verified and r.evidence and isfinite(r.at)
                and type(r.value) is int and r.value >= 0):
            groups.setdefault(r.at, set()).add(r.value)
    def pick(target):
        candidates = sorted((abs(t-target), t, v) for t,v in groups.items()
                            if abs(t-target) <= tolerance)
        if not candidates:
            return None
        distance = candidates[0][0]
        tied = [(t,v) for d,t,v in candidates if d == distance]
        if len(tied) != 1 or len(tied[0][1]) != 1:
            return None
        t,v = tied[0]
        return t,next(iter(v))
    a,b = pick(start),pick(end)
    if a is None or b is None or b[0]-a[0] < 60:
        return {"status": "missing_or_conflicting_endpoint"}
    delta = b[1]-a[1]
    return {"status": "verified_endpoints", "start": a[0], "end": b[0],
            "delta": delta, "per_hour": delta*3600/(b[0]-a[0])}


def inventory_delta(opening, closing, opening_complete=False,
                    closing_complete=False):
    """Inputs are verified totals per item, across all visible stacks/pages.
    Missing item is zero only for a caller-verified complete snapshot.
    Negative net changes remain visible; this is not a gross pickup count.
    """
    if any(type(v) is not int or v < 0
           for counts in (opening, closing) for v in counts.values()):
        raise ValueError("invalid inventory count")
    out = {}
    for item in sorted(opening.keys() | closing.keys()):
        a = opening.get(item, 0 if opening_complete else None)
        b = closing.get(item, 0 if closing_complete else None)
        out[item] = None if a is None or b is None else b-a
    return out


class Tests(unittest.TestCase):
    def test_bad_intermediate(self):
        r = [Reading(0,986613,"open",True),
             Reading(120,1005,"ocr",False),
             Reading(2476.0317204,1007012,"close",True)]
        x = endpoint_rate(r,0,2476.0317204)
        self.assertEqual(x["delta"],20399)
        self.assertAlmostEqual(x["per_hour"],29658.91,places=2)

    def test_missing_boundary(self):
        self.assertEqual(endpoint_rate([Reading(0,10,"a",True),
            Reading(120,20,"b")],0,120)["status"],
            "missing_or_conflicting_endpoint")

    def test_conflicting_boundary(self):
        r = [Reading(0,10,"a",True),Reading(0,11,"b",True),
             Reading(120,20,"c",True)]
        self.assertEqual(endpoint_rate(r,0,120)["status"],
                         "missing_or_conflicting_endpoint")

    def test_negative_delta(self):
        r = [Reading(0,1000,"a",True),Reading(120,500,"b",True)]
        self.assertEqual(endpoint_rate(r,0,120)["delta"],-500)

    def test_missing_page(self):
        self.assertEqual(inventory_delta({"skin":2},{"skin":22,"doll":175}),
                         {"doll":None,"skin":20})

    def test_complete_page_set(self):
        self.assertEqual(inventory_delta({"skin":2},{"skin":22,"doll":175},
                                         True,True),
                         {"doll":175,"skin":20})

    def test_disappeared_item(self):
        self.assertEqual(inventory_delta({"skin":2},{},True,True),
                         {"skin":-2})

    def test_invalid_count(self):
        with self.assertRaises(ValueError):
            inventory_delta({"skin":-1},{})


if __name__ == "__main__":
    unittest.main()
