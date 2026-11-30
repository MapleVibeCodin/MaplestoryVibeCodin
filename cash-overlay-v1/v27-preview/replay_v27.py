"""Passive offline replay for Cash 2.6 ZIPs. No game access or source mutation."""
import argparse, collections, hashlib, json, math, re, zipfile
from pathlib import Path, PurePosixPath


def digest(b):
    return hashlib.sha256(b).hexdigest()


def finite(x):
    return type(x) in (float, int) and math.isfinite(x)


def rate(delta, seconds):
    return round(delta * 3600 / seconds, 2) if seconds >= 60 else None


def index(z):
    out = {}
    for info in z.infolist():
        if info.is_dir():
            continue
        n = info.filename.replace('\\', '/')
        p = PurePosixPath(n)
        if p.is_absolute() or '..' in p.parts or ':' in n or n in out or str(p) != n:
            raise ValueError('unsafe or duplicate archive path: ' + n)
        out[n] = info
    return out


def journal(raw):
    result, prev = [], None
    for i, line in enumerate(raw.splitlines(), 1):
        r = json.loads(line)
        h = r.pop('sha256')
        b = json.dumps(r, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()
        if h != digest(b) or r['sequence'] != i or r['previous_sha256'] != prev or not finite(r['monotonic']):
            raise ValueError('journal verification failed at line ' + str(i))
        result.append(r)
        prev = h
    if not result:
        raise ValueError('empty journal')
    return result


def add(table, epoch, t, value):
    if epoch is not None and finite(t):
        table[epoch][t].add(value)


def endpoints(table):
    out = []
    for epoch, observations in table.items():
        rows = sorted((t, next(iter(v))) for t, v in observations.items() if len(v) == 1)
        if not rows or len(observations[min(observations)])!=1 or len(observations[max(observations)])!=1:
            continue
        a, b = rows[0], rows[-1]
        levels = {v[0] for _, v in rows}
        delta = b[1][1] - a[1][1] if len(levels) == 1 else None
        out.append(dict(epoch=epoch, start=a[0], end=b[0], opening=a[1], closing=b[1],
                        observations=len(rows), conflicts=sum(len(v)>1 for v in observations.values()),
                        delta=delta, per_hour=rate(delta,b[0]-a[0]) if delta is not None else None,
                        status='cached_OCR_same_level' if delta is not None else 'level_change_requires_review'))
    return out


def wallet_endpoints(table):
    out = []
    for epoch, observations in table.items():
        rows = sorted((t, next(iter(v))) for t,v in observations.items() if len(v)==1)
        if len(rows)<2:
            continue
        a,b=rows[0],rows[-1]
        # Require a second independent OCR timestamp near each boundary with same value.
        stable = (any(v==a[1] and 0<t-a[0]<=30 for t,v in rows[1:]) and
                  any(v==b[1] and 0<b[0]-t<=30 for t,v in rows[:-1]))
        if len(observations[min(observations)])!=1 or len(observations[max(observations)])!=1:
            stable=False
        delta=b[1]-a[1] if stable else None
        out.append(dict(epoch=epoch,start=a[0],end=b[0],opening=a[1],closing=b[1],
                        observations=len(rows),conflicts=sum(len(v)>1 for v in observations.values()),
                        delta=delta,per_hour=rate(delta,b[0]-a[0]) if stable else None,
                        status='repeated_OCR_candidate_not_pixel_verified' if stable else 'boundary_review_required'))
    return out


def analyze(z):
    idx=index(z)
    def read(n): return z.read(idx[n])
    records=journal(read('evidence_journal.jsonl'))
    frames=collections.defaultdict(lambda:collections.defaultdict(set))
    mini=collections.defaultdict(lambda:collections.defaultdict(set))
    wallet=collections.defaultdict(lambda:collections.defaultdict(set))
    maps=collections.defaultdict(collections.Counter)
    good=bad=0
    for r in records:
        if r['kind']!='frame': continue
        try:
            n=r['file']; raw=read(n.rsplit('.',1)[0]+'.json')
            if digest(raw)!=r.get('sidecar_sha256'): raise ValueError('sidecar digest')
            m=json.loads(raw)
            if m.get('image')!=n or m.get('monotonic')!=r['monotonic']: raise ValueError('sidecar identity')
            c=m.get('context') or {}; at=c.get('monotonic'); t=m['monotonic']; e=c.get('recording_epoch')
            good+=1
            if finite(at) and 0<=t-at<=3:
                name=c.get('map') if not c.get('map_uncertain') else None
                if name and e is not None: maps[e][name]+=1
                if c.get('exp_confident') and not c.get('exp_estimated') and type(c.get('level')) is int and type(c.get('exp')) is int and c['exp']>=0:
                    add(frames,e,at,(c['level'],c['exp']))
            w=c.get('wallet_observed_at'); v=c.get('wallet')
            if finite(w) and 0<=t-w<=3 and type(v) is int and v>=0: add(wallet,e,w,v)
        except (KeyError,ValueError,TypeError): bad+=1
    n='minimap_observations.jsonl'; seals=[r for r in records if r.get('kind')=='minimap_file' and r.get('file')==n]
    mini_ok=bool(seals and n in idx and digest(read(n))==seals[-1].get('file_sha256'))
    if mini_ok:
        for line in read(n).splitlines():
            r=json.loads(line); t=r.get('monotonic'); at=r.get('context_at'); e=r.get('epoch')
            if finite(t) and finite(at) and 0<=t-at<=1 and type(r.get('level')) is int and type(r.get('exp')) is int and r['exp']>=0:
                add(mini,e,at,(r['level'],r['exp']))
                if not good and r.get('map') and e is not None: maps[e][r['map']]+=1
    f=endpoints(frames); m=endpoints(mini); selected=[]
    for e in dict.fromkeys([r['epoch'] for r in f+m]):
        a=next((r for r in f if r['epoch']==e and r['per_hour'] is not None),None)
        b=next((r for r in m if r['epoch']==e and r['per_hour'] is not None),None)
        r=a or b
        if r: selected.append(dict(r,source='sealed_sidecars' if a else 'sealed_minimap_cache',map_observations=dict(maps[e])))
    return dict(schema='2.7-offline-preview',journal_records=len(records),clean_close=records[-1]['kind']=='close',verified_sidecars=good,invalid_sidecars=bad,minimap_seal_verified=mini_ok,exp=selected,frame_exp=f,minimap_exp=m,wallet=wallet_endpoints(wallet),npc_inclusive=None,limitations=['Rates are per epoch, not map-specific; map observations are counts, not exposure.','Cached OCR is not independent pixel verification. No level rollover calculation.','Wallet is net change, not gross pickup. NPC requires verified inventory and matching interval.','No potion valuation, no inferred kill count.'])


def core(z, target):
    idx=index(z); omitted=[]
    if 'V27_CORE_OMISSIONS.json' in idx: raise ValueError('already a core bundle')
    with zipfile.ZipFile(target,'x',zipfile.ZIP_DEFLATED,compresslevel=3,allowZip64=True) as out:
        for n,info in idx.items():
            scene = '/' not in n and re.fullmatch(r'\d{8}T\d{6}_\d+Z_\d+\.(png|jpg|jpeg|webp)',n,re.I)
            video = n.startswith('combat_video/') and n!='combat_video/manifest.json'
            if scene or video:
                omitted.append(n); continue
            out.writestr(n,z.read(info))
        out.writestr('V27_CORE_OMISSIONS.json',json.dumps({'source':Path(z.filename).name,'omitted':omitted,'note':'Original ZIP unchanged. Omitted pixels and video are unavailable, not corruption.'},indent=2))
    with zipfile.ZipFile(target) as out:
        if out.testzip(): raise ValueError('core CRC failure')
    return len(omitted)


def main():
    p=argparse.ArgumentParser(); p.add_argument('archive',type=Path); p.add_argument('--core',type=Path); a=p.parse_args()
    with zipfile.ZipFile(a.archive) as z:
        result=analyze(z)
        if a.core: result['core_omitted']=core(z,a.core)
    print(json.dumps(result,indent=2,allow_nan=False))


if __name__=='__main__': main()
