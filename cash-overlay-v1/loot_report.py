"""Reconcile local ETC receipts and inventory with map-scoped wallet evidence."""

import argparse
import bisect
import hashlib
import json
import re
from subprocess import TimeoutExpired
from collections import Counter, defaultdict
from pathlib import Path
from zipfile import ZipFile

from evidence_journal import canonical, parse_journal
from quick_report import absolute_exp, number, rate

SOURCE = "message_evidence/lines.jsonl"
RESULT = "notification_events.jsonl"
CROP = re.compile(r"ui/[0-9a-f]{64}\.(png|webp)")
EXTRA_MAPS = {
    "Another Path": {"Cold Eye Tail"},
    "Dangerous Croko I": {"Croco Skin", "Ligator Skin", "Jr. Necki Skin", "Squishy Liquid"},
    "Forgotten Entrance II": {"Lupin's Banana", "Lupin Doll", "Glowing Mushroom Spore", "Raffle Petal"},
    "Forgotten Entrance III": {"Glowing Mushroom Spore", "Raffle Petal", "Curse Eye Tail"},
    "Monkey Forest II": {"Lupin Doll", "Lupin's Banana", "Cursed Doll"},
    "Remains <Tomb> II": {"Skeledog's Bone", "Dirty Bandage", "Rib"},
    "Remains <Tomb> III": {"Skeledog's Bone", "Dirty Bandage", "Rib"},
}
GENERAL = {"Pumpkin Piece", "Pie Flour", "Milk Jug", "Iron Ore", "Gold Ore", "Emerald Ore"}


def digest(data):
    return hashlib.sha256(data).hexdigest()


def etc_item(event):
    if (isinstance(event, (list, tuple)) and len(event) == 4 and event[0] == "item"
            and isinstance(event[1], str) and type(event[2]) is int and event[2] > 0
            and isinstance(event[3], str) and event[3].casefold() == "etc"):
        return event[1].casefold(), event[2]
    return None


def secondary_rows(read, exists, records):
    """A bad or incomplete secondary export cannot invalidate primary evidence."""
    if any(r.get("kind") == "notification_export_deferred" for r in records):
        return [], "deferred", 0
    if not exists(RESULT):
        return [], "missing", 0
    try:
        seals = {r["file"]: r["file_sha256"] for r in records
                 if r.get("file") in (SOURCE, RESULT) and r.get("file_sha256")}
        sources, results = read(SOURCE), read(RESULT)
        if digest(sources) != seals.get(SOURCE) or digest(results) != seals.get(RESULT):
            return [], "unverified", 0
        raw = [json.loads(line) for line in sources.splitlines()]
        rows = [json.loads(line) for line in results.splitlines()]
        for i, row in enumerate(rows):
            if row["index"] != i or digest(canonical(raw[i])) != row["source_sha256"]:
                return [], "source_mismatch", len(raw)
        status = "verified" if len(raw) == len(rows) else "partial"
        return rows, status, len(raw)
    except (OSError, ValueError, TypeError, KeyError, IndexError):
        return [], "invalid", 0


def retry_receipts(read, rows, prices, tess):
    """Re-read receipt-looking rejects with bounded work and keep the original rows."""
    if not tess or not rows:
        return [], 0, None
    try:
        from notification_report import BATCH, decode_line, receipt_retry
        sources = [json.loads(line) for line in read(SOURCE).splitlines()]
    except (ImportError, OSError, KeyError, ValueError) as exc:
        return [], 0, type(exc).__name__
    candidates = [
        row for row in rows if row.get("status") == "unreadable" and row.get("colour") == "white"
        and not row.get("conflicting_parse") and row.get("map")
        and row.get("tracking_enabled") is not False
        and any(re.search(r"etc|earned|\bx\s*[0-9]", str(s), re.I) for s in row.get("reads", []))
    ]
    recovered = []
    try:
        for offset in range(0, min(len(candidates), 240), BATCH):
            batch = candidates[offset:min(offset+BATCH, 240)]
            entries = [(row["index"], source, image) for row in batch
                       for source in [sources[row["index"]]]
                       if (image := decode_line(read, source)) is not None]
            retry = receipt_retry(entries, tess, prices)
            recovered.extend(dict(row, status="accepted", event=retry[row["index"]], receipt_retry=True)
                             for row in batch if row["index"] in retry)
    except (OSError, TimeoutExpired, RuntimeError) as exc:
        return recovered, len(candidates), type(exc).__name__
    return recovered, len(candidates), None


def frames_from(read, records):
    frames = []
    unavailable = 0
    for rec in records:
        if rec["kind"] != "frame":
            continue
        name = rec.get("file")
        if not isinstance(name, str) or "/" in name or "\\" in name or "." not in name:
            unavailable += 1
            continue
        try:
            raw = read(name.rsplit(".", 1)[0] + ".json")
            if digest(raw) != rec.get("sidecar_sha256"):
                raise ValueError("sidecar hash")
            frame = json.loads(raw)
            if frame.get("image") != name or frame.get("monotonic") != rec["monotonic"]:
                raise ValueError("sidecar identity")
            frames.append(frame)
        except (OSError, KeyError, ValueError):
            unavailable += 1
    return sorted(frames, key=lambda frame: frame["monotonic"]), unavailable


def map_runs(frames):
    """Split on observed map changes, resets, or a gap in map observations."""
    run = []
    key = None
    for frame in frames:
        ctx = frame.get("context") or {}
        name = ctx.get("map")
        if not isinstance(name, str) or not name.strip() or ctx.get("in_town"):
            if run:
                yield key, run
                run, key = [], None
            continue
        at = frame["monotonic"]
        ctx_at = ctx.get("monotonic")
        if not number(ctx_at) or not 0 <= at - ctx_at <= 3:
            continue
        observed = (name, ctx.get("recording_epoch", 0))
        if run and (observed != key or at - run[-1]["monotonic"] > 60):
            yield key, run
            run = []
        run.append(frame)
        key = observed
    if run:
        yield key, run


def wallet_window(frames):
    by_time = defaultdict(set)
    for frame in frames:
        ctx = frame["context"]
        at, value = ctx.get("wallet_observed_at"), ctx.get("wallet")
        if number(at) and 0 <= frame["monotonic"] - at <= 1 and type(value) is int and value >= 0:
            by_time[at].add(value)
    readings = sorted((t, next(iter(values))) for t, values in by_time.items() if len(values) == 1)
    if len(readings) < 2:
        return None
    high = max(v for _, v in readings)
    if high >= 100_000 and any(v < high / 100 for _, v in readings):
        return None
    start, opening = readings[0]
    end, closing = readings[-1]
    return start, end, closing - opening


def earn_rate(frames):
    xp = {}
    for frame in frames:
        ctx = frame["context"]
        if ctx.get("exp_confident") and not ctx.get("exp_estimated"):
            value = absolute_exp(ctx.get("level"), ctx.get("exp"))
            if value is not None:
                xp[ctx["monotonic"]] = value
    if len(xp) < 2:
        return None
    a, b = min(xp), max(xp)
    return rate(xp[b] - xp[a], b - a) if xp[b] >= xp[a] else None


def receipt_series(records, rows, frames, name, epoch, start, end, expected):
    times = [frame["monotonic"] for frame in frames]
    segments = {frame["context"].get("segment") for frame in frames}
    primary = defaultdict(list)
    secondary = defaultdict(list)
    for rec in records:
        t = rec["monotonic"]
        if not start <= t <= end or rec["kind"] not in ("accepted_pickups", "unassigned_pickups"):
            continue
        scoped = rec.get("scope") or {}
        direct = (scoped.get("map") == name and (scoped.get("segment") in segments
                  or segments == {None} or scoped.get("segment") is None))
        i = bisect.bisect_left(times, t)
        adjacent = (not scoped and rec.get("reason") != "delayed" and 0 < i < len(times)
                    and max(t - times[i-1], times[i] - t) <= 2.5)
        if direct or adjacent:
            for event in rec.get("messages", []):
                item = etc_item(event)
                if item and (direct or item[0] in expected):
                    primary[item[0]].append((t, item[1], "scoped" if direct else "map_frames"))
    for row in rows:
        t = row.get("born")
        if (row.get("map") != name or row.get("epoch") != epoch or row.get("tracking_enabled") is False
                or row.get("status") != "accepted" or not number(t) or not start <= t <= end):
            continue
        item = etc_item(row.get("event"))
        if item:
            secondary[item[0]].append((t, item[1], "secondary"))
    return primary, secondary


def inventory_series(read, frames, start, end, inventory, cache):
    readings = defaultdict(lambda: defaultdict(list))
    captured = 0
    problems = 0
    for frame in frames:
        t = frame["monotonic"]
        if not start <= t <= end:
            continue
        for crop in frame.get("ui", []):
            if crop.get("kind") != "inventory_etc":
                continue
            name, seal = crop.get("file"), crop.get("sha256")
            if not isinstance(name, str) or not CROP.fullmatch(name) or not isinstance(seal, str):
                problems += 1
                continue
            key = (name, seal)
            if key not in cache:
                try:
                    data = read(name)
                    cache[key] = inventory.read(data) if digest(data) == seal else None
                except (OSError, KeyError, ValueError):
                    cache[key] = None
            items = cache[key]
            if items is None:
                problems += 1
                continue
            captured += 1
            for item, (count, anchors) in items.items():
                for anchor in anchors:
                    readings[item.casefold()][anchor].append((t, count, name))
    return readings, captured, problems


def combine(primary, secondary, inventory, prices):
    """Take a stronger witness per item. Receipt streams see overlapping pickups."""
    lines = []
    for item in sorted(primary.keys() | secondary.keys() | inventory.keys()):
        p = primary.get(item, [])
        s = secondary.get(item, [])
        p_total = sum(q for _, q, _ in p)
        s_total = sum(q for _, q, _ in s)
        intervals = []
        for series in inventory.get(item, {}).values():
            a, before, first = series[0]
            b, after, last = series[-1]
            if b - a >= 3 and first != last:
                intervals.append((a, b, before, after, first, last))
        pair = max(intervals, key=lambda row: row[1] - row[0], default=None)
        # The independently verified receipt is preferred when both readers saw
        # the item. A larger primary tally alone is not evidence of more pickups.
        total = s_total or p_total
        choice = "secondary_notifications" if s_total else "primary_journal"
        bound = None
        if pair:
            a, b, before, after, first, last = pair
            bound = dict(start=a, end=b, opening=before, closing=after, first_crop=first, last_crop=last)
            if after > before:
                # All receipts outside the measured inventory span are disjoint.
                # Select one reader for the outer window, never sum the readers.
                p_out = sum(q for t, q, _ in p if t < a or t > b)
                s_out = sum(q for t, q, _ in s if t < a or t > b)
                recovered = after - before + (s_out if s_total else p_out)
                if recovered > total:
                    total, choice = recovered, "inventory_and_disjoint_receipts"
        if total:
            price = prices.get(item)
            lines.append(dict(item=item, units=total, source=choice, primary_units=p_total,
                              primary_map_frame_units=sum(q for _, q, how in p if how == "map_frames"),
                              secondary_units=s_total, inventory=bound, npc_price=price,
                              npc_value=total * price if price is not None else None))
    return lines


def analyze(read, exists, maps, tess=None):
    from cash_core import NPC
    inventory_status = "ready"
    try:
        from etc_inventory import EtcInventory
        inventory = EtcInventory()
    except (ImportError, OSError, ValueError, TypeError, KeyError) as exc:
        inventory = None
        inventory_status = type(exc).__name__
    prices = {item.casefold(): price for item, price in NPC.items()}
    catalog = {name: {s[2] for s in specs if s[2]} for name, (_, specs) in maps.items()}
    catalog.update(EXTRA_MAPS)
    intrinsic = {item.casefold() for items in catalog.values() for item in items}
    records, errors = parse_journal(read("evidence_journal.jsonl").splitlines(), lambda: read("minimap_observations.jsonl")) if exists("evidence_journal.jsonl") else ([], ["journal_missing"])
    report = dict(schema=1, status="journal_unverified" if errors else "no_matched_wallet",
                  journal_errors=errors, windows=[], receipts_without_wallet=[],
                  inventory_reader_status=inventory_status, potion_cost_excluded=True)
    if errors:
        return report
    frames, unavailable = frames_from(read, records)
    pickups = [r for r in records if r["kind"] in ("accepted_pickups", "unassigned_pickups")]
    secondary, state, delivered = secondary_rows(read, exists, records)
    rescued, candidates, retry_error = retry_receipts(read, secondary, prices, tess)
    report.update(secondary_status=state, secondary_delivered=delivered,
                  secondary_accepted=sum(row.get("status") == "accepted" for row in secondary),
                  retried_receipts=len(rescued), receipt_retry_candidates=candidates, receipt_retry_error=retry_error,
                  verified_frame_count=len(frames), invalid_frame_count=unavailable)
    cache = {}
    alternate_rows = secondary + rescued
    for (name, epoch), run in map_runs(frames):
        expected = {i.casefold() for i in (catalog.get(name, set()) | GENERAL)}
        wallet = wallet_window(run)
        if not wallet or wallet[1] - wallet[0] < 60:
            start, end = run[0]["monotonic"], run[-1]["monotonic"]
            primary, alternate = receipt_series(pickups, alternate_rows, run, name, epoch, start, end, expected)
            if name in catalog:
                for stream in (primary, alternate):
                    for item in (stream.keys() & intrinsic) - expected:
                        del stream[item]
            items = combine(primary, alternate, {}, prices)
            if items:
                report["receipts_without_wallet"].append(dict(map=name, epoch=epoch, items=items))
            continue
        start, end, change = wallet
        primary, alternate = receipt_series(pickups, alternate_rows, run, name, epoch, start, end, expected)
        etc, crops, bad_crops = inventory_series(read, run, start, end, inventory, cache) if inventory else ({}, 0, 0)
        if name in catalog:
            for stream in (primary, alternate, etc):
                for item in (stream.keys() & intrinsic) - expected:
                    del stream[item]
        items = combine(primary, alternate, etc, prices)
        vals = [line["npc_value"] for line in items if line["npc_value"] is not None]
        npc = sum(vals) if vals else None
        coverage = []
        if not crops:
            coverage.append("no_readable_etc_crops")
        elif not any(line["inventory"] for line in items):
            coverage.append("no_paired_inventory_gain")
        if npc is None:
            coverage.append("no_priced_receipts_or_inventory_gain")
        if name not in catalog:
            coverage.append("map_loot_catalog_unavailable")
        report["windows"].append(dict(map=name, epoch=epoch, start=start, end=end,
            seconds=end-start, exp_hr=earn_rate(run), wallet_change=change, wallet_hr=rate(change, end-start),
            known_npc_value=npc, wallet_plus_known_npc_hr=rate(change+npc, end-start) if npc is not None else None,
            status="known_loot_lower_bound" if npc is not None else "npc_unavailable",
            evidence_gaps=coverage,
            inventory_crop_observations=crops, unreadable_inventory_crops=bad_crops,
            inventory_recovered_units=sum(i["units"] for i in items if i["source"] == "inventory_and_disjoint_receipts"),
            map_has_uncertain_frames=any(f["context"].get("map_uncertain") for f in run), items=items))
    report["windows"].sort(key=lambda row: (bool((row["exp_hr"] or 0) > 0 or row["wallet_change"] or row["known_npc_value"]),
                                            row["seconds"]), reverse=True)
    if report["windows"]:
        report["status"] = report["windows"][0]["status"]
    return report


def headline_lines(report, exp=None, wallet=None):
    def val(value):
        return "Unavailable" if value is None else f"{value:,.0f}"

    windows = report["windows"]
    lead = windows[0] if windows else {}
    return ["EXP/hour: "+val(lead.get("exp_hr", exp) if lead.get("exp_hr") is not None else exp),
            "Mesos/hour (wallet): "+val(lead.get("wallet_hr", wallet)),
            "Wallet + known NPC/hour: "+val(lead.get("wallet_plus_known_npc_hr")),
            "Potion costs excluded.",
            f"ETC status: {report['status']}. Secondary reader: {report.get('secondary_status','unavailable')}.",
            ("Map: {}; wallet seconds: {:.1f}; known NPC loot: {} mesos."
             .format(lead["map"], lead["seconds"], val(lead["known_npc_value"]))) if lead
            else "No wallet interval of at least 60 seconds was matched to a map.",
            "ETC figures cover verified receipts and readable stack changes. See loot_reconciliation.json for each map and source."]


def report_folder(folder, tess=None):
    from species_report import MAPS
    folder = Path(folder)
    report = analyze(lambda n: (folder/n).read_bytes(), lambda n: (folder/n).is_file(), MAPS, tess)
    temp = folder/"loot_reconciliation.json.part"
    temp.write_text(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False), encoding="utf-8")
    temp.replace(folder/"loot_reconciliation.json")
    (folder/"ETC_LOOT_SUMMARY.txt").write_text("\n".join(headline_lines(report))+"\n", encoding="utf-8")
    return report


def replay_zip(path, tess=None):
    """Read an existing research export without extracting or changing it."""
    from species_report import MAPS
    with ZipFile(path) as archive:
        entries = {}
        names = archive.namelist()
        journals = [n.replace("\\", "/") for n in names if n.replace("\\", "/").split("/")[-1] == "evidence_journal.jsonl"]
        if len(journals) > 1:
            raise ValueError("multiple session journals in ZIP")
        prefix = journals[0].removesuffix("evidence_journal.jsonl") if journals else ""
        for source in names:
            name = source.replace("\\", "/")
            if not name.startswith(prefix) or source.endswith(("/", "\\")):
                continue
            name = name[len(prefix):]
            if name in entries:
                raise ValueError("duplicate ZIP entry")
            entries[name] = source
        return analyze(lambda name: archive.read(entries[name]), entries.__contains__, MAPS, tess)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("session", type=Path)
    parser.add_argument("--tesseract", type=Path)
    args = parser.parse_args()
    result = replay_zip(args.session, args.tesseract) if args.session.suffix.lower() == ".zip" else report_folder(args.session, args.tesseract)
    print(json.dumps(result, ensure_ascii=True, indent=2, allow_nan=False))
