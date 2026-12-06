"""Offline WinRT OCR agreement check on saved, user-permitted FM crops whose filenames carry a label.
Reuses tools/nx_manual_snapshot_20261206.py (price grammar) and Scanner Nov 20/SHOP_OCR.ps1 (persistent worker).
No capture, input, network or game interface. Per-image results (names, sellers, text) stay local under
%USERPROFILE%/MapleResearch/Tests; only aggregate counts are printed for the public repository.
Filename label: <date>_<time>_<usec>_CH<c>-FM<r>_<item>_<seller>_<price>_<hash8>.png ('_' inside <item>
stands for a character that cannot appear in a filename, e.g. an apostrophe or colon).
Agreement with a filename label is NOT accuracy against independent ground truth: the labels were written by an
earlier scanner and the crop may not be the row it names."""
import json, os, re, subprocess, sys, time, unittest
from pathlib import Path
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import nx_manual_snapshot_20261206 as nx

LABEL = re.compile(r'^\d{4}-\d{2}-\d{2}_\d{2}-\d{2}-\d{2}_\d+_CH(\d+)-FM(\d+)_(.+)_([^_]+)_(\d+)_([0-9a-f]{8})$')
NUM = re.compile(r'\d{1,3}(?:,\d{3})+|\d+')

def parse_label(stem):
    m = LABEL.match(stem)
    if not m:
        return None
    return dict(channel=int(m[1]), room=int(m[2]), item=m[3], price=int(m[5]))

def name_pattern(item):
    # '_' = one unknown filename-illegal character; whole-line, case-sensitive exact match otherwise.
    return re.compile('^' + ''.join('.' if ch == '_' else re.escape(ch) for ch in item) + '$')

def score(label, lines):
    pat = name_pattern(label['item'])
    name_exact = any(pat.match(x.strip()) for x in lines)
    name_ci = name_exact or any(pat.pattern and re.match(pat.pattern, x.strip(), re.I) for x in lines)
    standalone = set()
    for x in lines:
        try:
            standalone.add(nx.price(x))
        except ValueError:
            pass
    tokens = {int(t.replace(',', '')) for x in lines for t in NUM.findall(x)}
    return dict(name_exact=name_exact, name_casefold=bool(name_ci),
                price_standalone=label['price'] in standalone, price_token=label['price'] in tokens)

class Worker:
    """One warmed PowerShell WinRT OCR process for many images (same protocol as nx.ocr)."""
    def __init__(self):
        if os.name != 'nt':
            raise RuntimeError('Windows required')
        self.p = subprocess.Popen(['powershell.exe', '-NoProfile', '-File', str(nx.HELPER)], stdin=subprocess.PIPE,
                                  stdout=subprocess.PIPE, encoding='utf-8')
    def ocr(self, path):
        self.p.stdin.write(json.dumps(str(Path(path).resolve(strict=True))) + '\n'); self.p.stdin.flush()
        reply = json.loads(self.p.stdout.readline())
        if not reply.get('ok'):
            raise RuntimeError(reply.get('error'))
        return [x['text'] for x in reply.get('lines', []) if isinstance(x, dict) and isinstance(x.get('text'), str)]
    def close(self):
        self.p.stdin.close(); self.p.wait(timeout=30)

def run(folder, out_dir):
    files = sorted(Path(folder).glob('*.png'))
    w, rows, t0 = Worker(), [], time.perf_counter()
    try:
        for f in files:
            lab = parse_label(f.stem)
            t = time.perf_counter()
            try:
                lines, err = w.ocr(f), None
            except Exception as e:  # recorded, not hidden
                lines, err = [], str(e)
            ms = (time.perf_counter() - t) * 1000
            rows.append(dict(file=f.name, label=lab, error=err, ms=round(ms, 1), lines=lines,
                             **(score(lab, lines) if lab and not err else {})))
    finally:
        w.close()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / f'ocr_label_eval_{time.strftime("%Y%m%d_%H%M%S")}.json').write_text(json.dumps(rows, indent=1), encoding='utf-8')
    lab = [r for r in rows if r['label'] and not r['error']]
    ms = sorted(r['ms'] for r in rows if not r['error'])
    agg = dict(images=len(rows), labelled=len([r for r in rows if r['label']]), ocr_errors=len([r for r in rows if r['error']]),
               name_exact=sum(r['name_exact'] for r in lab), name_casefold=sum(r['name_casefold'] for r in lab),
               price_standalone=sum(r['price_standalone'] for r in lab), price_token=sum(r['price_token'] for r in lab),
               name_and_price=sum(r['name_casefold'] and r['price_token'] for r in lab),
               neither=sum(not r['name_casefold'] and not r['price_token'] for r in lab),
               ms_median=ms[len(ms) // 2] if ms else None, ms_max=ms[-1] if ms else None,
               total_s=round(time.perf_counter() - t0, 2))
    return agg

class Tests(unittest.TestCase):
    def test_label(self):
        self.assertEqual(parse_label("2026-12-03_20-12-45_641817_CH12-FM11_Cat_s Eye_Seller1_119999_d2159535"),
                         dict(channel=12, room=11, item="Cat_s Eye", price=119999))
        self.assertEqual(parse_label("2026-12-03_20-13-59_935818_CH18-FM7_Shoes Evasion Scroll_ Intermediate_S2_1999_77fcdd5b")['item'],
                         "Shoes Evasion Scroll_ Intermediate")
        self.assertIsNone(parse_label("Screenshot (1)"))
    def test_score(self):
        lab = dict(item="Cat_s Eye", price=119999)
        self.assertEqual(score(lab, ["Cat's Eye", "119,999"]), dict(name_exact=True, name_casefold=True, price_standalone=True, price_token=True))
        self.assertEqual(score(lab, ["cat's eye 119,999 mesos x2"]), dict(name_exact=False, name_casefold=False, price_standalone=False, price_token=True))
        self.assertTrue(score(lab, ["CAT'S EYE"])['name_casefold'])
        self.assertEqual(score(lab, ["Cat's Eyes", "11,999"]), dict(name_exact=False, name_casefold=False, price_standalone=False, price_token=False))

if __name__ == '__main__':
    if sys.argv[1:2] == ['--test']:
        unittest.main(argv=[sys.argv[0], '-v'])
    else:
        print(json.dumps(run(sys.argv[1], Path.home() / 'MapleResearch' / 'Tests'), indent=1))
