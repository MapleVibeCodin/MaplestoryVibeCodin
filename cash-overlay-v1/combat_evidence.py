"""Bounded passive scene video and observed EXP-award location report."""
import bisect
import csv
import hashlib
import json
import math
import queue
import threading
from collections import defaultdict, Counter
from pathlib import Path
import cv2


def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for b in iter(lambda: f.read(1024*1024), b''):
            h.update(b)
    return h.hexdigest()


class CombatRecorder:
    """No new screen grabs. Bounded worker queue; frame timestamps are authoritative."""
    def __init__(self, folder, max_bytes=192*1024**2, chunk_frames=60):
        self.folder = Path(folder)/'combat_video'
        self.folder.mkdir(exist_ok=False)
        self.max_bytes = max_bytes
        self.chunk_frames = chunk_frames
        self.q = queue.Queue(4)
        self.stop = threading.Event()
        self.disabled = threading.Event()
        self.offered = self.dropped = self.written = self.bytes = 0
        self.error = None
        self.chunks = []
        self.thread = threading.Thread(target=self._run, daemon=True, name='combat-video')
        self.thread.start()

    def offer(self, img, at, context, rect, sequence):
        if self.stop.is_set():
            return
        self.offered += 1
        if self.disabled.is_set():
            self.dropped += 1
            return
        c = context or {}
        meta = dict(monotonic=float(at), sequence=int(sequence), rect=list(rect),
                    map=c.get('map'), epoch=c.get('recording_epoch'),
                    segment=c.get('segment'), level=c.get('level'),
                    context_at=c.get('monotonic'), map_uncertain=c.get('map_uncertain'))
        try:
            self.q.put_nowait((img.copy(), meta))
        except queue.Full:
            self.dropped += 1

    def _run(self):
        writer = None
        path = None
        rows = []
        key = None
        def finish():
            nonlocal writer, rows, path
            if writer is None:
                return
            writer.release()
            writer = None
            index = path.with_suffix('.jsonl')
            index.write_text(''.join(json.dumps(r, separators=(',', ':'))+'\n' for r in rows), encoding='utf-8')
            size = path.stat().st_size + index.stat().st_size
            self.bytes += size
            self.chunks.append(dict(video=path.name, index=index.name, frames=len(rows),
                                    bytes=size, video_sha256=sha(path), index_sha256=sha(index)))
            rows = []
            if self.bytes >= self.max_bytes:
                self.disabled.set()
        try:
            while not self.stop.is_set() or not self.q.empty():
                try:
                    img, meta = self.q.get(timeout=.1)
                except queue.Empty:
                    continue
                if self.disabled.is_set():
                    self.dropped += 1
                    continue
                h, w = img.shape[:2]
                w, h = w-w%2, h-h%2
                k = (w, h, tuple(meta['rect']), meta['map'], meta['epoch'], meta['segment'])
                if writer is not None and (k != key or len(rows) >= self.chunk_frames or meta['monotonic']-rows[-1]['monotonic'] > 1):
                    finish()
                if self.disabled.is_set():
                    self.dropped += 1
                    continue
                if writer is None:
                    path = self.folder/('scene_%06d.mp4' % len(self.chunks))
                    writer = cv2.VideoWriter(str(path), cv2.VideoWriter_fourcc(*'mp4v'), 4.0, (w,h))
                    if not writer.isOpened():
                        writer.release()
                        writer = None
                        raise RuntimeError('MP4 encoder unavailable')
                    key = k
                writer.write(img[:h,:w,:3])
                meta.update(frame=len(rows), width=w, height=h)
                rows.append(meta)
                self.written += 1
            finish()
        except Exception as exc:
            self.error = repr(exc)
            self.disabled.set()
            if writer is not None:
                writer.release()
        finally:
            self._manifest()

    def _manifest(self):
        data = dict(schema=1, nominal_fps=4, time_basis='index monotonic, not playback time',
                    offered=self.offered, written=self.written, dropped=self.dropped,
                    missing=self.offered-sum(c['frames'] for c in self.chunks),
                    max_bytes=self.max_bytes, bytes=self.bytes, capped=self.bytes>=self.max_bytes,
                    error=self.error, chunks=self.chunks)
        tmp = self.folder/'manifest.tmp'
        tmp.write_text(json.dumps(data, indent=2), encoding='utf-8')
        tmp.replace(self.folder/'manifest.json')

    def close(self, timeout=15):
        self.stop.set()
        self.thread.join(timeout)
        if self.thread.is_alive():
            raise RuntimeError('combat video worker did not finish; evidence incomplete')
        return self.folder/'manifest.json'


def hotspot_report(minimap, events, maps, cell=8, min_seconds=60):
    """Disjoint local minimap cells. Count awards, not kills. Never bridge gaps."""
    groups = defaultdict(lambda: {'seconds':0., 'near_seconds':0., 'awards':Counter()})
    intervals = []
    last = None
    for r in minimap:
        if last is not None:
            a,b = last,r
            dt = b['monotonic']-a['monotonic']
            scope = ('map','epoch','segment','level','rect','box')
            if (0 < dt <= .35 and a.get('status')==b.get('status')=='candidate'
                    and a.get('map') in maps and a.get('epoch') is not None
                    and all(a.get(k)==b.get(k) for k in scope)
                    and a.get('self_xy') is not None and b.get('self_xy') is not None):
                x,y = a['self_xy']
                key = (a['map'],a['epoch'],a['level'],tuple(a['rect']),tuple(a['box']),math.floor(x/cell),math.floor(y/cell))
                g = groups[key]
                g['seconds'] += dt
                near = a.get('nearest_red_px')
                if near is not None and near<=18:
                    g['near_seconds'] += dt
                intervals.append((a['monotonic'],b['monotonic'],key))
        last = r
    intervals.sort()
    starts = [i[0] for i in intervals]
    unassigned = Counter()
    seen = set()
    for e in events:
        if e.get('status')!='accepted' or not e.get('tracking_enabled'):
            continue
        v = e.get('event') or []
        if len(v)!=2 or v[0]!='own_exp' or e.get('map') not in maps:
            continue
        t=e.get('born')
        if not isinstance(t,(int,float)):
            continue
        uid=e.get('index')
        if uid is not None:
            if uid in seen:
                continue
            seen.add(uid)
        species = [s[0] for s in maps[e['map']][1] if s[1]==v[1]]
        if len(species)!=1:
            unassigned['ambiguous_amount']+=1
            continue
        j=bisect.bisect_right(starts,t)-1
        if j<0 or not intervals[j][0]<=t<intervals[j][1]:
            unassigned['position_gap']+=1
            continue
        k=intervals[j][2]
        if k[:2]!=(e['map'],e.get('epoch')):
            unassigned['scope_mismatch']+=1
            continue
        groups[k]['awards'][species[0]]+=1
    rows=[]
    for k,g in groups.items():
        m,epoch,level,rect,box,x,y=k
        for s in maps[m][1]:
            n=g['awards'][s[0]]
            rows.append(dict(map=m,epoch=epoch,level=level,rect=list(rect),box=list(box),
                             cell_x=x*cell,cell_y=y*cell,cell_size=cell,species=s[0],
                             observed_seconds=round(g['seconds'],3),awards=n,
                             awards_hr=round(n*3600/g['seconds'],1) if g['seconds']>=min_seconds else None,
                             near_player_seconds=round(g['near_seconds'],3)))
    return dict(schema=1,method='own EXP awards at preceding valid minimap position; not personal kills',
                minimum_seconds=min_seconds,unassigned=dict(unassigned),rows=rows)


def save_hotspots(folder):
    from species_report import MAPS
    folder=Path(folder)
    def rows(name):
        with (folder/name).open(encoding='utf-8') as f:
            return [json.loads(line) for line in f if line.strip()]
    report=hotspot_report(rows('minimap_observations.jsonl'),rows('notification_events.jsonl'),MAPS)
    (folder/'species_hotspots.json').write_text(json.dumps(report,indent=2),encoding='utf-8')
    with (folder/'species_hotspots.csv').open('w',encoding='utf-8',newline='') as f:
        if report['rows']:
            w=csv.DictWriter(f,fieldnames=list(report['rows'][0]));w.writeheader();w.writerows(report['rows'])
    return report
