"""W04-FM-LAB extension. Offline, stdlib only, invented fixtures only.
Adds on top of fm_market_lab_20261205: file persistence, schema version, validation,
provenance, stale/partial coverage, per-listing transition classes, deterministic stats,
and a synthetic accounting exercise. No network, game, account or collector interfaces."""
import os, sqlite3, statistics, sys, tempfile, unittest
from datetime import datetime, timezone
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fm_market_lab_20261205 as base

SCHEMA_VERSION = 2
EXTRA = """
CREATE TABLE provenance(snapshot_id TEXT PRIMARY KEY REFERENCES snapshot(id),
 fixture_set TEXT NOT NULL CHECK(fixture_set LIKE 'synthetic-%'), ingested_seq INTEGER NOT NULL);
"""

def open_db(path):
    """Create or reopen a durable synthetic DB; refuse foreign or wrong-version files."""
    new = not os.path.exists(path) or os.path.getsize(path) == 0
    db = sqlite3.connect(path)
    db.execute('PRAGMA foreign_keys=ON')
    if new:
        db.executescript(base.SCHEMA + EXTRA)
        with db:
            db.executemany('INSERT INTO room VALUES (?,?)', ((c, r) for c in range(1, 41) for r in range(1, 21)))
        db.execute(f'PRAGMA user_version={SCHEMA_VERSION}')
        db.commit()
    validate(db)
    return db

def validate(db):
    v = db.execute('PRAGMA user_version').fetchone()[0]
    if v != SCHEMA_VERSION:
        raise ValueError(f'schema version {v} != {SCHEMA_VERSION}')
    tabs = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type='table'")}
    if not {'room', 'snapshot', 'observation', 'provenance'} <= tabs:
        raise ValueError('missing tables')
    if db.execute('PRAGMA integrity_check').fetchone()[0] != 'ok' or db.execute('PRAGMA foreign_key_check').fetchall():
        raise ValueError('integrity failure')
    if db.execute("SELECT count(*) FROM snapshot WHERE source!='synthetic'").fetchone()[0]:
        raise ValueError('non-synthetic snapshot')
    if db.execute('SELECT count(*) FROM room').fetchone()[0] != 800:
        raise ValueError('room table incomplete')
    return True

def ingest(db, sid, channel, room, observed, complete, rows, fixture_set='synthetic-set-1'):
    """Idempotent ingest plus provenance; replay does not add a second provenance row."""
    if not fixture_set.startswith('synthetic-'):
        raise ValueError('synthetic fixture set required')
    created = base.ingest(db, sid, channel, room, observed, complete, rows)
    if created:
        with db:
            n = db.execute('SELECT coalesce(max(ingested_seq),0)+1 FROM provenance').fetchone()[0]
            db.execute('INSERT INTO provenance VALUES (?,?,?)', (sid, fixture_set, n))
    return created

def room_status(db, now, stale_after_s):
    """Per-room classes at a synthetic 'now': never, partial_only, stale, fresh (latest COMPLETE snapshot decides)."""
    now_dt = datetime.fromisoformat(now.replace('Z', '+00:00'))
    if now_dt.tzinfo is None or stale_after_s <= 0:
        raise ValueError('timezone-aware now and positive threshold required')
    out = dict(never=0, partial_only=0, stale=0, fresh=0)
    for ch, rm in db.execute('SELECT channel,room FROM room ORDER BY 1,2').fetchall():
        last = db.execute('SELECT max(observed) FROM snapshot WHERE channel=? AND room=? AND complete=1', (ch, rm)).fetchone()[0]
        if last is None:
            any_ = db.execute('SELECT 1 FROM snapshot WHERE channel=? AND room=?', (ch, rm)).fetchone()
            out['partial_only' if any_ else 'never'] += 1
        else:
            age = (now_dt - datetime.fromisoformat(last)).total_seconds()
            out['stale' if age > stale_after_s else 'fresh'] += 1
    return out

def classify(db, first, second):
    """Per-listing class: confirmed_sold_out | quantity_down_unknown | disappeared_unknown | not_observed_partial | identity_conflict | unchanged."""
    h2 = db.execute('SELECT complete FROM snapshot WHERE id=?', (second,)).fetchone()
    base.transitions(db, first, second)  # validates same room / ordering
    read = lambda s: {r[0]: r[1:] for r in db.execute('SELECT listing,shop,item,variant,price,quantity,status FROM observation WHERE snapshot_id=?', (s,))}
    a, b = read(first), read(second)
    res = {}
    for k, x in sorted(a.items()):
        if x[-1] != 'available':
            continue
        y = b.get(k)
        if y is None:
            res[k] = 'disappeared_unknown' if h2[0] else 'not_observed_partial'
        elif x[:3] != y[:3] or x[3] != y[3]:
            res[k] = 'identity_conflict'
        elif y[-1] == 'sold_out':
            res[k] = 'confirmed_sold_out'
        elif y[4] < x[4]:
            res[k] = 'quantity_down_unknown'
        else:
            res[k] = 'unchanged'
    return res

def stats(db, item, variant, min_n=5):
    """Deterministic price stats over available listings across snapshots (exact variant only)."""
    prices = sorted(r[0] for r in db.execute("SELECT price FROM observation WHERE item=? AND variant=? AND status='available'", (item, variant)))
    n = len(prices)
    if n == 0:
        return dict(n=0, warning='no samples')
    return dict(n=n, min=prices[0], max=prices[-1], median=statistics.median(prices), mean=round(sum(prices) / n, 6),
                warning=None if n >= min_n else f'small sample (n={n} < {min_n})')

def accounting(start=1_000_000, fee_bps=100, buys=(), sells=(), mark=None):
    """Synthetic ledger. buys/sells: (qty, unit_price). Fee charged on sell proceeds only (hypothetical).
    Integer mesos. Returns cash, inventory, realized (average cost), unrealized (at mark), total, cash-only baseline, turnover."""
    cash, qty, cost = start, 0, 0
    realized = fees = sold_cost = 0
    for q, p in buys:
        if q <= 0 or p <= 0 or q * p > cash:
            raise ValueError('invalid or unaffordable buy')
        cash -= q * p; qty += q; cost += q * p
    for q, p in sells:
        if q <= 0 or p <= 0 or q > qty:
            raise ValueError('invalid sell')
        fee = q * p * fee_bps // 10000
        avg = cost // qty if qty else 0
        cash += q * p - fee; fees += fee
        realized += q * p - fee - q * avg
        cost -= q * avg; sold_cost += q * avg; qty -= q
    unreal = (qty * mark - cost) if (qty and mark is not None) else 0
    if qty and mark is None:
        raise ValueError('mark price required while inventory is held')
    total = cash + (qty * mark if qty else 0)
    return dict(cash=cash, inventory_qty=qty, inventory_cost=cost, realized=realized, unrealized=unreal, fees=fees,
                total_value=total, cash_only_baseline=start, net_vs_baseline=total - start,
                turnover=round(sold_cost / start, 6))

def fx(key, price=100, qty=2, status='available', variant='a'):
    return base.fixture(key, price, qty, status, variant)

class Tests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory(); self.path = os.path.join(self.dir.name, 'synthetic.db')
    def tearDown(self):
        self.dir.cleanup()
    def test_restart_persistence(self):
        db = open_db(self.path); ingest(db, 'synthetic-1', 1, 1, '2026-12-05T01:00:00Z', True, [fx('a')]); db.close()
        db = open_db(self.path)
        self.assertEqual(db.execute('SELECT count(*) FROM observation').fetchone()[0], 1)
        self.assertEqual(db.execute('SELECT ingested_seq FROM provenance').fetchall(), [(1,)])
    def test_replay_idempotent_provenance(self):
        db = open_db(self.path)
        self.assertTrue(ingest(db, 'synthetic-1', 1, 1, '2026-12-05T01:00:00Z', True, [fx('a')]))
        self.assertFalse(ingest(db, 'synthetic-1', 1, 1, '2026-12-05T01:00:00Z', True, [fx('a')]))
        self.assertEqual(db.execute('SELECT count(*) FROM provenance').fetchone()[0], 1)
        with self.assertRaises(ValueError): ingest(db, 'synthetic-1', 1, 1, '2026-12-05T01:00:00Z', True, [fx('a', price=5)])
    def test_schema_version_and_foreign_file(self):
        db = open_db(self.path); db.execute('PRAGMA user_version=1'); db.commit(); db.close()
        with self.assertRaises(ValueError): open_db(self.path)
        other = os.path.join(self.dir.name, 'o.db'); c = sqlite3.connect(other); c.execute('CREATE TABLE x(a)'); c.execute(f'PRAGMA user_version={SCHEMA_VERSION}'); c.commit(); c.close()
        with self.assertRaises(ValueError): open_db(other)
    def test_non_synthetic_rejected(self):
        db = open_db(self.path)
        with self.assertRaises(ValueError): ingest(db, 'synthetic-1', 1, 1, '2026-12-05T01:00:00Z', True, [fx('a')], fixture_set='real-set')
        ingest(db, 'synthetic-1', 1, 1, '2026-12-05T01:00:00Z', True, [])
        with self.assertRaises(sqlite3.IntegrityError): db.execute("UPDATE snapshot SET source='x'")
    def test_stale_partial_coverage(self):
        db = open_db(self.path)
        ingest(db, 's-fresh'.replace('s-', 'synthetic-'), 1, 1, '2026-12-05T10:00:00Z', True, [])
        ingest(db, 'synthetic-old', 1, 2, '2026-12-05T01:00:00Z', True, [])
        ingest(db, 'synthetic-part', 1, 3, '2026-12-05T10:00:00Z', False, [])
        self.assertEqual(room_status(db, '2026-12-05T11:00:00Z', 3600 * 2), dict(never=797, partial_only=1, stale=1, fresh=1))
        with self.assertRaises(ValueError): room_status(db, '2026-12-05T11:00:00', 60)
    def test_classify_sale_vs_ambiguous(self):
        db = open_db(self.path)
        ingest(db, 'synthetic-1', 1, 1, '2026-12-05T01:00:00Z', True, [fx(k) for k in 'abcde'])
        ingest(db, 'synthetic-2', 1, 1, '2026-12-05T02:00:00Z', True, [fx('a', qty=0, status='sold_out'), fx('b', qty=1), fx('c'), fx('e', variant='b')])
        self.assertEqual(classify(db, 'synthetic-1', 'synthetic-2'), {'synthetic-a': 'confirmed_sold_out', 'synthetic-b': 'quantity_down_unknown',
            'synthetic-c': 'unchanged', 'synthetic-d': 'disappeared_unknown', 'synthetic-e': 'identity_conflict'})
        ingest(db, 'synthetic-3', 1, 1, '2026-12-05T03:00:00Z', False, [])
        self.assertEqual(set(classify(db, 'synthetic-2', 'synthetic-3').values()), {'not_observed_partial'})
    def test_stats_exact_variant_and_warning(self):
        db = open_db(self.path)
        ingest(db, 'synthetic-1', 1, 1, '2026-12-05T01:00:00Z', True, [fx(k, price=p) for k, p in zip('abcde', (10, 20, 30, 40, 100))] + [fx('z', price=999, variant='b')])
        s = stats(db, 'synthetic-item', 'synthetic-a')
        self.assertEqual((s['n'], s['min'], s['max'], s['median'], s['mean'], s['warning']), (5, 10, 100, 30, 40.0, None))
        self.assertIn('small sample', stats(db, 'synthetic-item', 'synthetic-b')['warning'])
        self.assertEqual(stats(db, 'synthetic-item', 'synthetic-q'), dict(n=0, warning='no samples'))
        self.assertEqual(stats(db, 'synthetic-item', 'synthetic-a'), s)
    def test_accounting(self):
        r = accounting(buys=[(100, 5000)], sells=[(40, 6000)], mark=5500)
        self.assertEqual(r['cash'], 1_000_000 - 500_000 + 240_000 - 2_400)
        self.assertEqual((r['inventory_qty'], r['inventory_cost'], r['fees']), (60, 300_000, 2_400))
        self.assertEqual(r['realized'], 240_000 - 2_400 - 200_000)
        self.assertEqual(r['unrealized'], 60 * 5500 - 300_000)
        self.assertEqual(r['total_value'], r['cash'] + 330_000)
        self.assertEqual(r['net_vs_baseline'], r['realized'] + r['unrealized'])
        self.assertEqual(r['turnover'], 0.2)
        self.assertEqual(accounting()['net_vs_baseline'], 0)
    def test_accounting_rejects(self):
        for kw in (dict(buys=[(1, 2_000_000)]), dict(sells=[(1, 5)]), dict(buys=[(1, 5)])):
            with self.assertRaises(ValueError): accounting(**kw)

if __name__ == '__main__':
    unittest.main()
