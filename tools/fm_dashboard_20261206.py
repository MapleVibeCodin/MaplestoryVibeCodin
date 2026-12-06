"""MVP-FM-01: local, synthetic-only FM research dashboard. Offline, stdlib only, loopback only.
Reuses the accepted SQLite v2 foundation (fm_market_lab_ext_v2_20261206.py) unchanged.
Everything shown is INVENTED demo data. No scanner, no real data, no recommendations, no transactions,
no game/OS input. Not a production system.
Run:   python tools/fm_dashboard_20261206.py serve [--db PATH] [--port 8765]
Test:  python tools/fm_dashboard_20261206.py test
Stop:  Ctrl+C in the console, or the Stop button on the page (POST /api/stop), or tools/fm_dashboard_stop (see report)."""
import argparse, json, os, sys, tempfile, threading, unittest, urllib.request, urllib.error
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import fm_market_lab_ext_v2_20261206 as lab

BANNER = 'SYNTHETIC DEMO DATA ONLY - invented fixtures, not real market data, not advice, not a production system'
DEMO_NOW = '2026-12-06T00:00:00Z'   # fixed synthetic "now" so totals are deterministic
STALE_AFTER_S = 6 * 3600
START = 1_000_000
F = lab.fx

def demo_fixtures():
    """(sid, channel, room, observed, complete, rows). Fictional; fixed."""
    return [
        ('synthetic-d01', 1, 1, '2026-12-05T22:00:00Z', True,
         [F('l1', 100, 3), F('l2', 110, 2), F('l3', 120, 1), F('l4', 130, 4), F('l5', 90, 2), F('m1', 500, 1, variant='b')]),
        ('synthetic-d02', 1, 1, '2026-12-05T23:00:00Z', True,
         [F('l1', 100, 0, 'sold_out'), F('l2', 110, 1), F('l3', 125, 1), F('l4', 130, 4), F('l6', 95, 2), F('m1', 520, 1, variant='b')]),
        ('synthetic-d03', 1, 2, '2026-12-05T23:30:00Z', False, [F('p1', 105, 2), F('p2', 115, 1)]),  # partial coverage
        ('synthetic-d04', 2, 1, '2026-12-05T10:00:00Z', True, [F('q1', 98, 2), F('q2', 102, 2)]),   # stale
    ]
DEMO_BUYS = [(10, 100), (5, 110)]       # synthetic ledger
DEMO_SELLS = [(8, 120)]
DEMO_MARK = 115

def load_demo(db):
    """Idempotent: returns number of snapshots newly written."""
    return sum(1 for sid, ch, rm, ob, cp, rows in demo_fixtures()
               if lab.ingest(db, sid, ch, rm, ob, cp, rows, fixture_set='synthetic-demo-1'))

def summary(db, now=DEMO_NOW, stale_after_s=STALE_AFTER_S):
    n_snap = db.execute('SELECT count(*) FROM snapshot').fetchone()[0]
    out = dict(banner=BANNER, now=now, snapshots=n_snap, empty=(n_snap == 0), start_balance=START)
    if n_snap == 0:
        out.update(items=[], rooms=lab.room_status(db, now, stale_after_s), transitions=[], portfolio=None)
        return out
    items = []
    for item, var in db.execute('SELECT DISTINCT item,variant FROM observation ORDER BY 1,2').fetchall():
        s = lab.stats(db, item, var); s.update(item=item, variant=var); items.append(s)
    trans = []
    snaps = db.execute('SELECT id,channel,room FROM snapshot ORDER BY channel,room,observed,id').fetchall()
    for a, b in zip(snaps, snaps[1:]):
        if a[1:] == b[1:]:
            c = lab.classify(db, a[0], b[0])
            counts = {}
            for v in c.values():
                counts[v['class']] = counts.get(v['class'], 0) + 1
            trans.append(dict(first=a[0], second=b[0], counts=counts))
    out.update(items=items, rooms=lab.room_status(db, now, stale_after_s), transitions=trans,
               portfolio=lab.accounting(START, 100, DEMO_BUYS, DEMO_SELLS, DEMO_MARK))
    return out

PAGE = ("""<!doctype html><meta charset=utf-8><title>FM synthetic research dashboard</title>
<body style="font-family:sans-serif;max-width:60em;margin:1em auto"><div style="background:#fc0;padding:.6em;font-weight:bold" id=b>@@BANNER@@</div>
<p><button onclick="act('/api/load-demo')">Load demo data</button> <button onclick="act('/api/stop')">Stop server</button> <span id=m></span></p>
<div id=o></div><script>
function tbl(rows){if(!rows.length)return'<p><i>none</i></p>';var k=Object.keys(rows[0]);return'<table border=1 cellpadding=3><tr>'+k.map(x=>'<th>'+x+'</th>').join('')+'</tr>'+rows.map(r=>'<tr>'+k.map(x=>'<td>'+JSON.stringify(r[x]===undefined?null:r[x])+'</td>').join('')+'</tr>').join('')+'</table>'}
async function act(p){var r=await fetch(p,{method:'POST'});document.getElementById('m').textContent=await r.text();if(p!='/api/stop')load()}
async function load(){var s=await (await fetch('/api/summary')).json();document.getElementById('b').textContent=s.banner;var h='';
if(s.empty)h+='<p><b>No data loaded.</b> Press "Load demo data".</p>';
h+='<h3>Room coverage / freshness (synthetic now '+s.now+')</h3>'+tbl([s.rooms]);
h+='<h3>Aggregate prices (observations vs distinct listings)</h3>'+tbl(s.items);
h+='<h3>Consecutive-snapshot classes (observed_sold_out is an observed status, not a verified sale; others are unknown)</h3>'+tbl(s.transitions.map(t=>({first:t.first,second:t.second,counts:JSON.stringify(t.counts)})));
if(s.portfolio)h+='<h3>Synthetic portfolio (start '+s.start_balance+' meso, hypothetical fee on sells)</h3>'+tbl([s.portfolio]);
document.getElementById('o').innerHTML=h}load();</script>""").replace('@@BANNER@@', BANNER)

def make_server(db_path, port=0):
    """Loopback-only server. One SQLite connection per request (closed before the response is sent)."""
    class H(BaseHTTPRequestHandler):
        def log_message(self, *a): pass
        def _send(self, code, body, ctype='text/plain; charset=utf-8'):
            b = body.encode() if isinstance(body, str) else body
            self.send_response(code); self.send_header('Content-Type', ctype); self.send_header('Content-Length', str(len(b)))
            self.send_header('Cache-Control', 'no-store'); self.end_headers(); self.wfile.write(b)
        def _host_ok(self):
            return (self.headers.get('Host') or '').split(':')[0] in ('127.0.0.1', 'localhost')
        def do_GET(self):
            if not self._host_ok(): return self._send(403, 'forbidden host')
            if self.path == '/': return self._send(200, PAGE, 'text/html; charset=utf-8')
            if self.path == '/api/summary':
                db = lab.open_db(db_path)
                try: body = json.dumps(summary(db))
                finally: db.close()
                return self._send(200, body, 'application/json')
            self._send(404, 'not found')
        def do_POST(self):
            if not self._host_ok(): return self._send(403, 'forbidden host')
            if self.path == '/api/load-demo':
                db = lab.open_db(db_path)
                try: n = load_demo(db)
                finally: db.close()
                return self._send(200, f'demo loaded: {n} new snapshot(s)')
            if self.path == '/api/stop':
                self._send(200, 'stopping')
                threading.Thread(target=self.server.shutdown, daemon=True).start(); return
            self._send(404, 'not found')
    return ThreadingHTTPServer(('127.0.0.1', port), H)

def default_db():
    return os.path.join(os.path.expanduser('~'), '.fm_synthetic_demo', 'fm_demo.db')

def serve(db_path, port):
    os.makedirs(os.path.dirname(os.path.abspath(db_path)), exist_ok=True)
    lab.open_db(db_path).close()
    srv = make_server(db_path, port)
    print(BANNER); print(f'Open http://127.0.0.1:{srv.server_address[1]}/   (database: {db_path})   Stop: Ctrl+C or Stop button', flush=True)
    try: srv.serve_forever()
    except KeyboardInterrupt: pass
    finally: srv.server_close()

class Tests(unittest.TestCase):
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory(); self.path = os.path.join(self.dir.name, 'd.db')
    def tearDown(self):
        self.dir.cleanup()   # errors are NOT suppressed: proves SQLite handles were released
    def db(self):
        d = lab.open_db(self.path); self.addCleanup(d.close); return d
    def test_empty(self):
        s = summary(self.db()); self.assertTrue(s['empty']); self.assertEqual(s['items'], []); self.assertIsNone(s['portfolio'])
        self.assertEqual(s['rooms']['never'], 800)
    def test_demo_totals_and_idempotent(self):
        d = self.db(); self.assertEqual(load_demo(d), 4); self.assertEqual(load_demo(d), 0)
        self.assertEqual(d.execute('SELECT count(*) FROM snapshot').fetchone()[0], 4)
        s = summary(d); self.assertIn('SYNTHETIC', s['banner'])
        a = [i for i in s['items'] if i['variant'] == 'synthetic-a'][0]
        self.assertEqual(a['n_observations'], 13); self.assertEqual(a['n_distinct_listings'], 10)
        self.assertEqual(a['min'], 90); self.assertEqual(a['max'], 130)
        t = {(x['first'], x['second']): x['counts'] for x in s['transitions']}
        self.assertEqual(t[('synthetic-d01', 'synthetic-d02')], {'observed_sold_out': 1, 'quantity_down_unknown': 1, 'disappeared_unknown': 1, 'unchanged': 3})
    def test_coverage_partial_stale(self):
        d = self.db(); load_demo(d); r = summary(d)['rooms']
        self.assertEqual(r, dict(never=797, partial_only=1, stale=1, fresh=1))
    def test_accounting_deterministic(self):
        p = summary(self.db() and self._loaded())['portfolio']
        self.assertEqual(p['cash'], START - 1000 - 550 + 960 - 9)  # buys 10*100+5*110, sell 8*120 fee 9 (floor of 9.6)
        self.assertEqual(p['inventory_qty'], 7); self.assertEqual(p['cash_only_baseline'], START)
        self.assertEqual(p['total_value'], p['cash'] + 7 * DEMO_MARK)
    def _loaded(self):
        d = self.db(); load_demo(d); return d
    def test_invalid_fixture_rejected_atomically(self):
        d = self.db()
        with self.assertRaises(ValueError): lab.ingest(d, 'real-1', 1, 1, DEMO_NOW, True, [])
        with self.assertRaises(ValueError): lab.ingest(d, 'synthetic-x', 1, 1, '2026-12-05T00:00:00Z', True, [('real-shop', 'a', 'b', 'c', 1, 1, 'available')])
        self.assertEqual(d.execute('SELECT count(*) FROM snapshot').fetchone()[0], 0)
    def test_restart_persistence(self):
        d = lab.open_db(self.path); load_demo(d); d.close()
        d2 = self.db(); self.assertEqual(summary(d2)['snapshots'], 4); self.assertEqual(load_demo(d2), 0)
    def test_http_end_to_end(self):
        srv = make_server(self.path); port = srv.server_address[1]
        th = threading.Thread(target=srv.serve_forever); th.start()
        base = f'http://127.0.0.1:{port}'
        get = lambda p: urllib.request.urlopen(base + p).read().decode()
        post = lambda p: urllib.request.urlopen(urllib.request.Request(base + p, method='POST')).read().decode()
        try:
            self.assertEqual(srv.server_address[0], '127.0.0.1')
            self.assertIn('SYNTHETIC', get('/'))
            self.assertTrue(json.loads(get('/api/summary'))['empty'])
            self.assertEqual(post('/api/load-demo'), 'demo loaded: 4 new snapshot(s)')
            self.assertEqual(post('/api/load-demo'), 'demo loaded: 0 new snapshot(s)')
            s = json.loads(get('/api/summary')); self.assertFalse(s['empty']); self.assertEqual(s['snapshots'], 4)
            req = urllib.request.Request(base + '/api/summary', headers={'Host': 'evil.example'})
            with self.assertRaises(urllib.error.HTTPError) as e: urllib.request.urlopen(req)
            self.assertEqual(e.exception.code, 403)
            self.assertEqual(post('/api/stop'), 'stopping')
            th.join(5); self.assertFalse(th.is_alive())
        finally:
            if th.is_alive(): srv.shutdown(); th.join(5)
            srv.server_close()
        srv2 = make_server(self.path); th2 = threading.Thread(target=srv2.serve_forever); th2.start()  # restart
        try:
            s = json.loads(urllib.request.urlopen(f'http://127.0.0.1:{srv2.server_address[1]}/api/summary').read())
            self.assertEqual(s['snapshots'], 4)
        finally:
            srv2.shutdown(); th2.join(5); srv2.server_close()

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('cmd', choices=['serve', 'test'])
    ap.add_argument('--db', default=default_db()); ap.add_argument('--port', type=int, default=8765)
    a = ap.parse_args()
    if a.cmd == 'test':
        unittest.main(argv=['x', '-v'])
    else:
        serve(a.db, a.port)
