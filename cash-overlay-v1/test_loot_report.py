import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
from zipfile import ZipFile

import cv2
import numpy as np

from compact_capture import export_session
from etc_inventory import EtcInventory, ITEMS, SLOTS, STACK_COLORS
from evidence_journal import Journal, canonical
from hybrid_capture import Reminders
from inventory_ui import etc_view_marker
from loot_report import analyze, combine, digest, headline_lines, replay_zip
from notification_report import receipt_retry
from species_report import MAPS, analyze as species_analyze


MAP = "Remains <Tomb> I"
BONE = "Skeledog's Bone"
ITEM = BONE.casefold()


def fake_image(reader, quantity, item="04000154", scroll=52):
    image = np.full((298,213,3), (247,246,245), dtype=np.uint8)
    image[26:45,109:137] = (0,0,220)
    image[65+scroll:75+scroll,198] = (190,100,0)
    for x,y in SLOTS:
        image[y:y+32,x:x+32] = (213,223,225)
    index = list(ITEMS).index(item)
    x,y = SLOTS[0]
    slot = image[y:y+32,x:x+32]
    slot[reader.y[index],reader.x[index]] = reader.color[index]
    offset = 0
    for digit in str(quantity):
        width = 5 if digit=="1" else 8
        tile = slot[21:30,offset:offset+width]
        ink = reader.digits[digit][:,:width].astype(bool)
        tile[ink] = np.broadcast_to(STACK_COLORS, tile.shape)[ink]
        offset += width
    return image


class LootTests(unittest.TestCase):
    def test_read_stack_digits_separately_from_sprite(self):
        reader = EtcInventory()
        for quantity in (1, 18, 117, 946, 203, 45):
            image = fake_image(reader, quantity)
            content = cv2.imencode(".png", image)[1].tobytes()
            self.assertEqual(reader.read(content)[BONE][0], quantity)
        # A repaired or broadened template must not interpret missing stack text as one.
        image[74:83,11:43] = (213,223,225)
        self.assertNotIn(BONE, reader.read(cv2.imencode(".png", image)[1].tobytes()))
        self.assertIsNone(reader.read(cv2.imencode(".png", image[:-1])[1].tobytes()))

    def test_scroll_and_close_checkpoint(self):
        reader = EtcInventory()
        box = [dict(page="etc", box=(0,0,213,298))]
        self.assertNotEqual(etc_view_marker(fake_image(reader, 5, scroll=52), box),
                            etc_view_marker(fake_image(reader, 5, scroll=80), box))
        reminder = Reminders(0)
        self.assertIn("etc", reminder.due(6))
        reminder.observe(10,["etc"],MAP)
        self.assertFalse(reminder.etc_endpoints_seen(11))
        reminder.observe(80,["etc"],MAP)
        self.assertTrue(reminder.etc_endpoints_seen(81))
        reminder.observe(82,[],"Other Map")
        self.assertFalse(reminder.etc_endpoints_seen(83))

    def test_overlap_and_incomplete_secondary(self):
        primary = {ITEM:[(2,4,"scoped"), (20,82,"scoped"), (90,3,"scoped")]}
        secondary = {ITEM:[(20,1,"secondary"), (90,2,"secondary")]}
        self.assertEqual(combine(primary, secondary, {}, {ITEM:44})[0]["units"], 3)
        del secondary[ITEM]
        primary[ITEM].extend([(10,1,"scoped"),(85,1,"scoped")])
        inv = {ITEM:{"same stack":[(10,25,"old"),(85,125,"new")]}}
        result = combine(primary, secondary, inv, {ITEM:44})[0]
        self.assertEqual(result["units"], 107)
        self.assertEqual(result["source"], "inventory_and_disjoint_receipts")

    def test_receipt_requires_matching_count_and_etc_marker(self):
        entries = [(2, {}, None), (3, {}, None), (4, {}, None)]
        readings = [
            {2:"Aqumander Tail x1 garbled (Etc)",3:"Aqumander Tail x1 (Etc)",4:"Aqumander Tail x1 blurred"},
            {2:"Aqumander Tail x1 earned",3:"Aqumander Tail x2 (Etc)",4:"Aqumander Tail x1 earned"},
            {2:"",3:"Aqumander Tail x1 (Etc)",4:"Aqumander Tail x1 earned"},
        ]
        with patch("notification_report.ocr_batch", side_effect=readings):
            self.assertEqual(receipt_retry(entries, "tess", {"aqumander tail":43}),
                             {2:("item","aqumander tail",1,"etc")})

    def fixture(self, root, good=True, pickup=True):
        journal = Journal(root/"evidence_journal.jsonl")
        source = root/"message_evidence"/"lines.jsonl"
        source.parent.mkdir()
        incoming = {"born":50, "map":MAP}
        source.write_bytes(canonical(incoming)+b"\n")
        row = {"index":0, "source_sha256":digest(canonical(incoming)), "status":"unreadable"}
        target = root/"notification_events.jsonl"
        target.write_bytes(canonical(row)+b"\n")
        journal.append("notification_source_file", 1, file="message_evidence/lines.jsonl",
                       file_sha256=digest(source.read_bytes()))
        journal.append("notification_result_file", 1, file=target.name,
                       file_sha256=digest(target.read_bytes()) if good else "wrong")
        for i, t in enumerate((10, 50, 100)):
            name = f"frame{i}.jpg"
            ctx = dict(monotonic=t, map=MAP, recording_epoch=0, tracking_enabled=True,
                       wallet=1000+i*100, wallet_observed_at=t, segment="one",
                       exp_confident=True, exp=100+i*100, level=45)
            raw = canonical(dict(monotonic=t, image=name, context=ctx, context_age_seconds=0))
            (root/f"frame{i}.json").write_bytes(raw)
            journal.append("frame", t, file=name, sidecar_sha256=digest(raw))
        if pickup:
            journal.append("accepted_pickups",50,scope=dict(map=MAP,segment="one"),
                           messages=[["item",BONE,3,"etc"]])

    def test_zero_accepted_rows_preserve_journal_in_both_reports(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.fixture(root)
            read = lambda n: (root/n).read_bytes()
            exists = lambda n: (root/n).is_file()
            result = analyze(read, exists, MAPS)
            self.assertEqual(result["secondary_accepted"],0)
            self.assertEqual(result["windows"][0]["known_npc_value"],132)
            self.assertEqual(result["windows"][0]["wallet_plus_known_npc_hr"],13280)
            species = species_analyze(read,exists)
            self.assertEqual(species[0]["species"][0]["observed_drop_units"],3)

    def test_inventory_reader_failure_keeps_verified_journal_results(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.fixture(root)
            with patch("etc_inventory.EtcInventory", side_effect=ValueError("bad signatures")):
                report = analyze(lambda n:(root/n).read_bytes(),lambda n:(root/n).is_file(),MAPS)
            self.assertEqual(report["inventory_reader_status"],"ValueError")
            self.assertEqual(report["windows"][0]["known_npc_value"],132)

    def test_missing_and_corrupt_receipts_are_reported_independently(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            self.fixture(root,good=False,pickup=False)
            r = analyze(lambda n:(root/n).read_bytes(),lambda n:(root/n).is_file(),MAPS)
            self.assertEqual(r["secondary_status"],"unverified")
            self.assertEqual(r["status"],"npc_unavailable")
            self.assertIsNone(r["windows"][0]["known_npc_value"])
            self.assertIn("Unavailable",headline_lines(r)[2])

    def test_busy_secondary_exclusion_retains_local_bytes_and_nested_zip(self):
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)/"session"
            root.mkdir()
            self.fixture(root,good=False)
            archive = export_session(root, Path(d)/"out", exclude=("notification_events.jsonl",))
            self.assertTrue((root/"notification_events.jsonl").is_file())
            with ZipFile(archive) as z:
                self.assertNotIn("notification_events.jsonl",z.namelist())
            nested = Path(d)/"nested.zip"
            with ZipFile(archive) as source, ZipFile(nested,"w") as target:
                for name in source.namelist():
                    target.writestr("session/"+name, source.read(name))
            result = replay_zip(nested)
            self.assertEqual(result["secondary_status"],"missing")
            self.assertEqual(result["windows"][0]["known_npc_value"],132)


if __name__ == "__main__":
    unittest.main()
