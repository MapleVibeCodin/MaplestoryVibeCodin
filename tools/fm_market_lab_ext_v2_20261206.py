"""W04-FM-LAB round-1 correction (ChatGPT review blob c4c8ea73). Offline, stdlib only, invented fixtures only.
Replaces, without editing, fm_market_lab_ext_20261206.py (kept as the historical version):
 1. connection ownership: open_db closes on any init/validation failure; every test connection is closed
    before the temporary directory is removed, and cleanup errors are NOT suppressed;
 2. provenance atomicity: snapshot, observations and provenance are written in one transaction;
    conflicting provenance on replay is rejected; a legacy snapshot without provenance is repaired on exact replay;
 3. accounting: integer/range validation, proportional cost allocation with the residual taken on final
    liquidation, conservation check (bought cost == sold cost + inventory cost);
 4. classification: a price change is not an identity change; sold_out is an observed status, not a verified
    purchase; stats count observations and distinct listings separately.
No network, game, account or collector interfaces."""
import os, sqlite3, statistics, sys, tempfile, unittest
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fm_market_lab_20261205 as base
import fm_market_lab_ext_20261206 as ext1

SCHEMA_VERSION = ext1.SCHEMA_VERSION  # schema unchanged (2)
room_status = ext1.room_status        # reviewed, unchanged
validate = ext1.validate

def open_db(path):
    """Create or reopen a durable synthetic DB; refuse foreign or wrong-version files. Never leaks a connection."""
    new = not os.path.exists(path) or os.path.getsize(path) == 0
    db = sqlite3.connect(path)
    try:
        db.execute('PRAGMA foreign_keys=ON')
        if new:
            db.executescript(base.SCHEMA + ext1.EXTRA)
            with db:
                db.executemany('INSERT INTO room VALUES (?,?)', ((c, r) for c in range(1, 41) for r in range(1, 21)))
            db.execute(f'PRAGMA user_version={SCHEMA_VERSION}')
            db.commit()
        validate(db)
    except BaseException:
        db.close()
        raise
    return db

def _normalize(sid, channel, room, observed, complete, rows, fixture_set):
    if not isinstance(fixture_set, str) or not fixture_set.startswith('synthetic-'):
        raise ValueError('synthetic fixture set required')
    if not isinstance(sid, str) or not sid.startswith('synthetic-'):
        raise ValueError('synthetic snapshot ID required')
    dt = datetime.fromisoformat(observed.replace('Z', '+00:00'))
    if dt.tzinfo is None or type(complete) is not bool:
        raise ValueError('timezone and boolean completeness required')
    rows = [tuple(r) for r in rows]
    for row in rows:
        if len(row) != 7 or not all(isinstance(v, str) and v.startswith('synthetic-') for v in row[:4]):
            raise ValueError('synthetic identifiers required')
        if type(row[4]) is not int or type(row[5]) is not int:
            raise ValueError('integer price and quantity required')
    stamp = dt.astimezone(timezone.utc).isoformat(timespec='microseconds')
    return (sid, channel, room, stamp, int(complete), 'synthetic'), rows

def ingest(db, sid, channel, room, observed, complete, rows, fixture_set='synthetic-set-1'):
    """One transaction for snapshot + observations + provenance. Returns True if anything was written."""
    header, rows = _normalize(sid, channel, room, observed, complete, rows, fixture_set)
    old = db.execute('SELECT * FROM snapshot WHERE id=?', (sid,)).fetchone()
    if old:
        existing = db.execute('SELECT listing,shop,item,variant,price,quantity,status FROM observation WHERE snapshot_id=?', (sid,)).fetchall()
        if old != header or sorted(existing) != sorted(rows):
            raise ValueError('conflicting snapshot replay')
        prov = db.execute('SELECT fixture_set FROM provenance WHERE snapshot_id=?', (sid,)).fetchone()
        if prov:
            if prov[0] != fixture_set:
                raise ValueError('conflicting provenance replay')
            return False
        with db:  # legacy orphan (written by the v1 two-commit path): repair on exact replay
            _insert_provenance(db, sid, fixture_set)
        return True
    with db:
        db.execute('INSERT INTO snapshot VALUES (?,?,?,?,?,?)', header)
        db.executemany('INSERT INTO observation VALUES (?,?,?,?,?,?,?,?)', ((sid, *r) for r in rows))
        _insert_provenance(db, sid, fixture_set)
    return True

def _insert_provenance(db, sid, fixture_set):
    n = db.execute('SELECT coalesce(max(ingested_seq),0)+1 FROM provenance').fetchone()[0]
    db.execute('INSERT INTO provenance VALUES (?,?,?)', (sid, fixture_set, n))

def orphans(db):
    """Snapshots without provenance (should be empty for data written by this version)."""
    return [r[0] for r in db.execute('SELECT id FROM snapshot WHERE id NOT IN (SELECT snapshot_id FROM provenance) ORDER BY id')]

CLASSES = ('observed_sold_out', 'quantity_down_unknown', 'disappeared_unknown', 'not_observed_partial',
           'identity_conflict', 'unchanged')

def classify(db, first, second):
    """Per-listing {'class': one of CLASSES, 'price_change': (old, new) or None}.
    Identity = (shop, item, variant). Price is not identity. 'observed_sold_out' is a status seen in the
    second snapshot, NOT a verified purchase; quantity drops and disappearances stay unknown."""
    base.transitions(db, first, second)  # validates existence, same room, increasing time
    complete2 = db.execute('SELECT complete FROM snapshot WHERE id=?', (second,)).fetchone()[0]
    read = lambda s: {r[0]: r[1:] for r in db.execute('SELECT listing,shop,item,variant,price,quantity,status FROM observation WHERE snapshot_id=?', (s,))}
    a, b = read(first), read(second)
    res = {}
    for k, x in sorted(a.items()):
        if x[5] != 'available':
            continue
        y = b.get(k)
        if y is None:
            res[k] = {'class': 'disappeared_unknown' if complete2 else 'not_observed_partial', 'price_change': None}
            continue
        if x[:3] != y[:3]:
            res[k] = {'class': 'identity_conflict', 'price_change': None}
            continue
        if y[5] == 'sold_out':
            c = 'observed_sold_out'
        elif y[4] < x[4]:
            c = 'quantity_down_unknown'
        else:
            c = 'unchanged'
        res[k] = {'class': c, 'price_change': (x[3], y[3]) if x[3] != y[3] else None}
    return res

def stats(db, item, variant, min_distinct=5):
    """Deterministic price stats over AVAILABLE OBSERVATIONS (exact variant). Repeated snapshots of the same
    listing are repeated observations, not independent listings; the warning uses distinct listings."""
    rows = db.execute("SELECT listing, price FROM observation WHERE item=? AND variant=? AND status='available'", (item, variant)).fetchall()
    prices = sorted(p for _, p in rows)
    n_obs, n_list = len(prices), len({l for l, _ in rows})
    if n_obs == 0:
        return dict(n_observations=0, n_distinct_listings=0, warning='no samples')
    return dict(n_observations=n_obs, n_distinct_listings=n_list, min=prices[0], max=prices[-1],
                median=statistics.median(prices), mean=round(sum(prices) / n_obs, 6),
                warning=None if n_list >= min_distinct else f'small sample ({n_list} distinct listings < {min_distinct})')

def _int(v, name, lo=None):
    if type(v) is not int or (lo is not None and v < lo):
        raise ValueError(f'{name} must be an integer >= {lo}')
    return v

def accounting(start=1_000_000, fee_bps=100, buys=(), sells=(), mark=None):
    """Synthetic ledger, integer mesos, all buys then all sells. Fee on sell proceeds only (hypothetical).
    Cost of a sale = floor(q * cost / qty); the final liquidation takes the whole remaining cost (no residual)."""
    _int(start, 'start', 1); _int(fee_bps, 'fee_bps', 0)
    if fee_bps >= 10000:
        raise ValueError('fee_bps must be < 10000')
    if mark is not None:
        _int(mark, 'mark', 0)
    cash, qty, cost = start, 0, 0
    bought = realized = fees = sold_cost = 0
    for q, p in buys:
        _int(q, 'buy qty', 1); _int(p, 'buy price', 1)
        if q * p > cash:
            raise ValueError('unaffordable buy')
        cash -= q * p; qty += q; cost += q * p; bought += q * p
    for q, p in sells:
        _int(q, 'sell qty', 1); _int(p, 'sell price', 1)
        if q > qty:
            raise ValueError('sell exceeds inventory')
        fee = q * p * fee_bps // 10000
        alloc = cost if q == qty else q * cost // qty
        cash += q * p - fee; fees += fee
        realized += q * p - fee - alloc
        cost -= alloc; sold_cost += alloc; qty -= q
    if qty and mark is None:
        raise ValueError('mark price required while inventory is held')
    if bought != sold_cost + cost or (qty == 0 and cost != 0):
        raise AssertionError('cost conservation violated')
    unreal = qty * mark - cost if qty else 0
    total = cash + (qty * mark if qty else 0)
    return dict(cash=cash, inventory_qty=qty, inventory_cost=cost, realized=realized, unrealized=unreal, fees=fees,
                total_value=total, cash_only_baseline=start, net_vs_baseline=total - start,
                turnover=round(sold_cost / start, 6))

def fx(key, price=100, qty=2, status='available', variant='a'):
    return base.fixture(key, price, qty, status, variant)

T1, T2, T3 = '2026-12-05T01:00:00Z', '2026-12-05T02:00:00Z', '2026-12-05T03:00:00Z'

class Tests(unittest.TestCase):
    """Cleanup order (LIFO): every connection closes, then the directory is removed WITHOUT ignore_cleanup_errors
    and checked to be gone. A leaked handle on Windows fails the test (WinError 32)."""
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        self.path = os.path.join(self.dir.name, 'synthetic.db')
        self.addCleanup(self._remove_dir)
    def _remove_dir(self):
        name = self.dir.name
        self.dir.cleanup()
        self.assertFalse(os.path.exists(name), 'temporary directory still present')
    def open(self, path=None):
        db = open_db(path or self.path)
        self.addCleanup(db.close)
        return db

    # finding 1: connection ownership
    def test_restart_persistence(self):
        db = self.open(); ingest(db, 'synthetic-1', 1, 1, T1, True, [fx('a')]); db.close()
        db = self.open()
        self.assertEqual(db.execute('SELECT count(*) FROM observation').fetchone()[0], 1)
        self.assertEqual(db.execute('SELECT snapshot_id, ingested_seq FROM provenance').fetchall(), [('synthetic-1', 1)])
    def test_failed_open_releases_file(self):
        db = self.open(); db.execute('PRAGMA user_version=1'); db.commit(); db.close()
        with self.assertRaises(ValueError): open_db(self.path)
        os.remove(self.path)  # fails on Windows if open_db leaked its connection
        other = os.path.join(self.dir.name, 'o.db'); c = sqlite3.connect(other)
        try:
            c.execute('CREATE TABLE x(a)'); c.execute(f'PRAGMA user_version={SCHEMA_VERSION}'); c.commit()
        finally:
            c.close()
        with self.assertRaises(ValueError): open_db(other)
        os.remove(other)

    # finding 2: provenance atomicity
    def test_replay_idempotent_and_conflicting_provenance(self):
        db = self.open()
        self.assertTrue(ingest(db, 'synthetic-1', 1, 1, T1, True, [fx('a')]))
        self.assertFalse(ingest(db, 'synthetic-1', 1, 1, T1, True, [fx('a')]))
        self.assertEqual(db.execute('SELECT count(*) FROM provenance').fetchone()[0], 1)
        with self.assertRaises(ValueError): ingest(db, 'synthetic-1', 1, 1, T1, True, [fx('a', price=5)])
        with self.assertRaises(ValueError): ingest(db, 'synthetic-1', 1, 1, T1, True, [fx('a')], fixture_set='synthetic-set-2')
        self.assertEqual(orphans(db), [])
    def test_failure_rolls_back_all_three_tables(self):
        db = self.open()
        db.execute("CREATE TRIGGER fail_prov BEFORE INSERT ON provenance BEGIN SELECT RAISE(ABORT,'injected'); END"); db.commit()
        with self.assertRaises(sqlite3.IntegrityError): ingest(db, 'synthetic-1', 1, 1, T1, True, [fx('a'), fx('b')])
        db.close()
        db = self.open()
        self.assertEqual([db.execute(f'SELECT count(*) FROM {t}').fetchone()[0] for t in ('snapshot', 'observation', 'provenance')], [0, 0, 0])
        db.execute('DROP TRIGGER fail_prov'); db.commit()
        self.assertTrue(ingest(db, 'synthetic-1', 1, 1, T1, True, [fx('a'), fx('b')]))
        self.assertEqual(orphans(db), [])
    def test_legacy_orphan_repaired_on_exact_replay(self):
        db = self.open()
        base.ingest(db, 'synthetic-1', 1, 1, T1, True, [fx('a')])  # v1 path: committed without provenance
        self.assertEqual(orphans(db), ['synthetic-1'])
        with self.assertRaises(ValueError): ingest(db, 'synthetic-1', 1, 1, T1, True, [fx('a', price=7)])
        self.assertEqual(orphans(db), ['synthetic-1'])
        self.assertTrue(ingest(db, 'synthetic-1', 1, 1, T1, True, [fx('a')]))
        self.assertEqual(orphans(db), [])
        self.assertFalse(ingest(db, 'synthetic-1', 1, 1, T1, True, [fx('a')]))
    def test_non_synthetic_rejected(self):
        db = self.open()
        with self.assertRaises(ValueError): ingest(db, 'synthetic-1', 1, 1, T1, True, [fx('a')], fixture_set='real-set')
        with self.assertRaises(ValueError): ingest(db, 'real-1', 1, 1, T1, True, [])
        self.assertEqual(db.execute('SELECT count(*) FROM snapshot').fetchone()[0], 0)
        ingest(db, 'synthetic-1', 1, 1, T1, True, [])
        with self.assertRaises(sqlite3.IntegrityError): db.execute("UPDATE snapshot SET source='x'")
        db.rollback()

    def test_stale_partial_coverage(self):
        db = self.open()
        ingest(db, 'synthetic-fresh', 1, 1, '2026-12-05T10:00:00Z', True, [])
        ingest(db, 'synthetic-old', 1, 2, T1, True, [])
        ingest(db, 'synthetic-part', 1, 3, '2026-12-05T10:00:00Z', False, [])
        self.assertEqual(room_status(db, '2026-12-05T11:00:00Z', 7200), dict(never=797, partial_only=1, stale=1, fresh=1))

    # finding 4: classification
    def test_classify_price_is_not_identity(self):
        db = self.open()
        ingest(db, 'synthetic-1', 1, 1, T1, True, [fx(k) for k in 'abcdefg'])
        ingest(db, 'synthetic-2', 1, 1, T2, True, [fx('a', qty=0, status='sold_out'), fx('b', qty=1), fx('c'),
            fx('e', variant='b'), fx('f', price=150), fx('g', price=80, qty=1)])
        got = classify(db, 'synthetic-1', 'synthetic-2')
        self.assertEqual({k[10:]: (v['class'], v['price_change']) for k, v in got.items()}, {
            'a': ('observed_sold_out', None), 'b': ('quantity_down_unknown', None), 'c': ('unchanged', None),
            'd': ('disappeared_unknown', None), 'e': ('identity_conflict', None),
            'f': ('unchanged', (100, 150)), 'g': ('quantity_down_unknown', (100, 80))})
        self.assertNotIn('confirmed_sold_out', {v['class'] for v in got.values()})
        ingest(db, 'synthetic-3', 1, 1, T3, False, [])
        self.assertEqual({v['class'] for v in classify(db, 'synthetic-2', 'synthetic-3').values()}, {'not_observed_partial'})
    def test_stats_observations_vs_listings(self):
        db = self.open()
        ingest(db, 'synthetic-1', 1, 1, T1, True, [fx(k, price=p) for k, p in zip('abcde', (10, 20, 30, 40, 100))] + [fx('z', price=999, variant='b')])
        s = stats(db, 'synthetic-item', 'synthetic-a')
        self.assertEqual((s['n_observations'], s['n_distinct_listings'], s['min'], s['max'], s['median'], s['mean'], s['warning']), (5, 5, 10, 100, 30, 40.0, None))
        for i, t in enumerate((T2, T3), 2):  # same listing re-observed: more observations, not more listings
            ingest(db, f'synthetic-r{i}', 1, 2, t, True, [fx('z', price=999, variant='b')])
        r = stats(db, 'synthetic-item', 'synthetic-b')
        self.assertEqual((r['n_observations'], r['n_distinct_listings']), (3, 1))
        self.assertIn('1 distinct listings', r['warning'])
        self.assertEqual(stats(db, 'synthetic-item', 'synthetic-q'), dict(n_observations=0, n_distinct_listings=0, warning='no samples'))
        self.assertEqual(stats(db, 'synthetic-item', 'synthetic-a'), s)

    # finding 3: accounting
    def test_accounting_original_case(self):
        r = accounting(buys=[(100, 5000)], sells=[(40, 6000)], mark=5500)
        self.assertEqual((r['cash'], r['inventory_qty'], r['inventory_cost'], r['fees']), (737_600, 60, 300_000, 2_400))
        self.assertEqual((r['realized'], r['unrealized'], r['turnover']), (37_600, 30_000, 0.2))
        self.assertEqual(r['net_vs_baseline'], r['realized'] + r['unrealized'])
        self.assertEqual(accounting()['net_vs_baseline'], 0)
    def test_accounting_no_residual(self):
        r = accounting(fee_bps=0, buys=[(1, 2), (1, 3)], sells=[(2, 10)])  # cost 5 over 2 units, sold at once
        self.assertEqual((r['inventory_qty'], r['inventory_cost'], r['realized']), (0, 0, 15))
        r = accounting(fee_bps=0, buys=[(3, 3), (1, 1)], sells=[(1, 5), (1, 5), (2, 5)])  # cost 10 over 4
        self.assertEqual((r['inventory_cost'], r['realized'], r['net_vs_baseline']), (0, 10, 10))
        r = accounting(fee_bps=0, buys=[(1, 2), (2, 3)], sells=[(1, 4)], mark=0)  # cost 8 over 3, partial
        self.assertEqual((r['inventory_qty'], r['inventory_cost'], r['unrealized']), (2, 6, -6))
        self.assertEqual(r['net_vs_baseline'], r['realized'] + r['unrealized'])
    def test_accounting_rejects(self):
        bad = (dict(buys=[(1, 2_000_000)]), dict(sells=[(1, 5)]), dict(buys=[(1, 5)]), dict(buys=[(1.5, 5)], mark=5),
               dict(buys=[(1, True)], mark=1), dict(buys=[(1, 5)], mark=-1), dict(fee_bps=-1), dict(fee_bps=10000),
               dict(fee_bps=0.5), dict(start=0), dict(buys=[(0, 5)]), dict(buys=[(2, 5)], sells=[(1, 0)], mark=5))
        for kw in bad:
            with self.subTest(kw=kw), self.assertRaises(ValueError): accounting(**kw)

if __name__ == '__main__':
    unittest.main()
