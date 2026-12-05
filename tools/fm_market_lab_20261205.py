"""Offline synthetic market database. No network, game, account or collector interfaces."""
import sqlite3
import unittest
from datetime import datetime, timezone

SCHEMA = """
PRAGMA foreign_keys=ON;
CREATE TABLE room(channel INTEGER CHECK(channel BETWEEN 1 AND 40),
 room INTEGER CHECK(room BETWEEN 1 AND 20), PRIMARY KEY(channel,room));
CREATE TABLE snapshot(id TEXT PRIMARY KEY, channel INTEGER NOT NULL, room INTEGER NOT NULL,
 observed TEXT NOT NULL, complete INTEGER NOT NULL CHECK(complete IN (0,1)),
 source TEXT NOT NULL CHECK(source='synthetic'), FOREIGN KEY(channel,room) REFERENCES room);
CREATE TABLE observation(snapshot_id TEXT NOT NULL REFERENCES snapshot(id),
 listing TEXT NOT NULL, shop TEXT NOT NULL, item TEXT NOT NULL, variant TEXT NOT NULL,
 price INTEGER NOT NULL CHECK(price>0), quantity INTEGER NOT NULL CHECK(quantity>=0),
 status TEXT NOT NULL CHECK(status IN ('available','sold_out')),
 CHECK((status='available' AND quantity>0) OR (status='sold_out' AND quantity=0)),
 PRIMARY KEY(snapshot_id,listing));
CREATE INDEX snapshots_room ON snapshot(channel,room,observed);
CREATE INDEX observations_item ON observation(item,variant);
"""

def database():
    db=sqlite3.connect(':memory:')
    db.executescript(SCHEMA)
    with db:
        db.executemany('INSERT INTO room VALUES (?,?)', ((c,r) for c in range(1,41) for r in range(1,21)))
    return db

def ingest(db, sid, channel, room, observed, complete, rows):
    """Atomic synthetic room snapshot; exact replay no-op, conflicting replay rejected."""
    dt=datetime.fromisoformat(observed.replace('Z','+00:00'))
    if dt.tzinfo is None or type(complete) is not bool:
        raise ValueError('timezone and boolean completeness required')
    stamp=dt.astimezone(timezone.utc).isoformat(timespec='microseconds')
    header=(sid,channel,room,stamp,int(complete),'synthetic')
    rows=list(rows)
    for row in rows:
        if len(row)!=7 or not all(isinstance(v,str) and v.startswith('synthetic-') for v in row[:4]):
            raise ValueError('synthetic identifiers required')
        if type(row[4]) is not int or type(row[5]) is not int:
            raise ValueError('integer price and quantity required')
    if not isinstance(sid,str) or not sid.startswith('synthetic-'):
        raise ValueError('synthetic snapshot ID required')
    old=db.execute('SELECT * FROM snapshot WHERE id=?',(sid,)).fetchone()
    if old:
        existing=db.execute('SELECT listing,shop,item,variant,price,quantity,status FROM observation WHERE snapshot_id=?',(sid,)).fetchall()
        if old!=header or sorted(existing)!=sorted(rows):
            raise ValueError('conflicting snapshot replay')
        return False
    with db:
        db.execute('INSERT INTO snapshot VALUES (?,?,?,?,?,?)',header)
        db.executemany('INSERT INTO observation VALUES (?,?,?,?,?,?,?,?)',((sid,*row) for row in rows))
    return True

def coverage(db):
    total=db.execute('SELECT count(*) FROM room').fetchone()[0]
    seen=db.execute('SELECT count(*) FROM (SELECT DISTINCT channel,room FROM snapshot)').fetchone()[0]
    complete=db.execute('SELECT count(*) FROM (SELECT DISTINCT channel,room FROM snapshot WHERE complete=1)').fetchone()[0]
    return {'rooms_total':total,'rooms_observed_ever':seen,'rooms_complete_ever':complete,'rooms_unobserved':total-seen}

def transitions(db, first, second):
    """Compare two room snapshots. No disappearance or stock decline is treated as a sale."""
    h1=db.execute('SELECT channel,room,observed,complete FROM snapshot WHERE id=?',(first,)).fetchone()
    h2=db.execute('SELECT channel,room,observed,complete FROM snapshot WHERE id=?',(second,)).fetchone()
    if not h1 or not h2 or h1[:2]!=h2[:2] or h1[2]>=h2[2]:
        raise ValueError('same room, increasing observation time required')
    def read(s):
        return {r[0]:r[1:] for r in db.execute('SELECT listing,shop,item,variant,price,quantity,status FROM observation WHERE snapshot_id=?',(s,))}
    a,b=read(first),read(second)
    out=dict(sold_out_transitions=0,quantity_decrease_unknown=0,disappeared_unknown=0,not_observed_partial=0,identity_conflicts=0,price_changes=0)
    for key,x in a.items():
        if x[-1]!='available':
            continue
        y=b.get(key)
        if y is None:
            out['disappeared_unknown' if h2[3] else 'not_observed_partial']+=1
        elif x[:3]!=y[:3]:
            out['identity_conflicts']+=1
        elif y[-1]=='sold_out':
            out['sold_out_transitions']+=1
        else:
            out['quantity_decrease_unknown']+=int(y[4]<x[4])
            out['price_changes']+=int(y[3]!=x[3])
    return out

def aggregate(db, sid):
    """Snapshot-only aggregate by exact synthetic item/variant; no live deal output."""
    if not db.execute('SELECT 1 FROM snapshot WHERE id=?',(sid,)).fetchone():
        raise ValueError('unknown snapshot')
    return db.execute('SELECT item,variant,count(*),sum(quantity),avg(price) FROM observation WHERE snapshot_id=? AND status=\'available\' GROUP BY item,variant ORDER BY item,variant',(sid,)).fetchall()

def fixture(key, price=100, qty=2, status='available', variant='a'):
    return ('synthetic-'+key,'synthetic-shop','synthetic-item','synthetic-'+variant,price,qty,status)

class Tests(unittest.TestCase):
    def setUp(self):
        self.db=database()
    def snap(self,n,rows=(),complete=True,channel=1,room=1):
        return ingest(self.db,'synthetic-'+str(n),channel,room,f'2026-12-05T{n:02}:00:00Z',complete,rows)
    def test_rooms(self):
        self.assertEqual(coverage(self.db)['rooms_total'],800)
        self.snap(1,complete=False); self.snap(2,channel=40,room=20)
        self.assertEqual(coverage(self.db),dict(rooms_total=800,rooms_observed_ever=2,rooms_complete_ever=1,rooms_unobserved=798))
    def test_replay(self):
        self.assertTrue(self.snap(1,[fixture('a')])); self.assertFalse(self.snap(1,[fixture('a')]))
        with self.assertRaises(ValueError): self.snap(1,[fixture('a',price=200)])
    def test_atomic(self):
        with self.assertRaises(sqlite3.IntegrityError): self.snap(1,[fixture('a'),fixture('a')])
        self.assertEqual(coverage(self.db)['rooms_observed_ever'],0)
    def test_bad_room(self):
        with self.assertRaises(sqlite3.IntegrityError): self.snap(1,channel=41)
    def test_bad_price(self):
        with self.assertRaises(sqlite3.IntegrityError): self.snap(1,[fixture('a',price=0)])
    def test_bad_status(self):
        with self.assertRaises(sqlite3.IntegrityError): self.snap(1,[fixture('a',qty=0)])
    def test_sales_and_unknown(self):
        self.snap(1,[fixture(k) for k in 'abcd'])
        self.snap(2,[fixture('a',qty=0,status='sold_out'),fixture('b',price=90,qty=1),fixture('d',variant='b')])
        t=transitions(self.db,'synthetic-1','synthetic-2')
        self.assertEqual(t,dict(sold_out_transitions=1,quantity_decrease_unknown=1,disappeared_unknown=1,not_observed_partial=0,identity_conflicts=1,price_changes=1))
        self.snap(3,[fixture('a',qty=0,status='sold_out')],complete=False)
        t=transitions(self.db,'synthetic-2','synthetic-3')
        self.assertEqual(t['sold_out_transitions'],0); self.assertEqual(t['not_observed_partial'],2)
    def test_variant(self):
        self.snap(1,[fixture('a'),fixture('b',price=200,variant='b'),fixture('c',price=300,qty=0,status='sold_out')])
        self.assertEqual(aggregate(self.db,'synthetic-1'),[('synthetic-item','synthetic-a',1,2,100.0),('synthetic-item','synthetic-b',1,2,200.0)])
    def test_wrong_room(self):
        self.snap(1); self.snap(2,room=2)
        with self.assertRaises(ValueError): transitions(self.db,'synthetic-1','synthetic-2')
    def test_private_identifier(self):
        with self.assertRaises(ValueError): self.snap(1,[('real-name',*fixture('a')[1:])])

if __name__=='__main__':
    unittest.main()
