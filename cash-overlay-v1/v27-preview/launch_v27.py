"""Additive launcher: existing passive scanner, automatic offline recovery on exit."""
import argparse, hashlib, io, json, os, re, shutil, subprocess, sys, zipfile
from datetime import datetime
from pathlib import Path
from replay_v27 import analyze, index, journal, digest, rate


def balance(raw, tess):
    from PIL import Image, ImageOps
    im=Image.open(io.BytesIO(raw)).convert('RGB')
    if im.size != (213,298): return None
    # Require the light balance field and blue-grey border in native geometry.
    field=im.crop((30,273,110,284)).convert('L')
    if sum(v>=235 for v in field.getdata()) < .9*field.width*field.height: return None
    line=im.crop((29,273,170,284)).convert('L')
    answers=[]
    for threshold in (None,160,200):
        crop=line if threshold is None else line.point(lambda p: 255 if p>=threshold else 0)
        crop=ImageOps.expand(crop.resize((846,66),Image.Resampling.NEAREST),border=12,fill=255)
        buf=io.BytesIO(); crop.save(buf,format='PNG')
        p=subprocess.run([str(tess),'stdin','stdout','--psm','7','-c','tessedit_char_whitelist=0123456789,'],input=buf.getvalue(),capture_output=True,timeout=15)
        s=p.stdout.decode(errors='replace').strip()
        if p.returncode or not re.fullmatch(r'(?:0|[1-9]\d{0,2}(?:,\d{3})*)',s): return None
        answers.append(int(s.replace(',','')))
    return answers[0] if len(set(answers))==1 else None


def inventory_wallet(z,tess,exp):
    if not tess or not exp: return None
    idx=index(z)
    def read(n): return z.read(idx[n])
    records=journal(read('evidence_journal.jsonl'))
    e=exp['epoch']; start,end=exp['start'],exp['end']; candidates=[]
    for r in records:
        if r['kind']!='frame': continue
        t=r['monotonic']
        if not (abs(t-start)<=30 or abs(t-end)<=30): continue
        try:
            n=r['file']; raw=read(n.rsplit('.',1)[0]+'.json')
            if digest(raw)!=r.get('sidecar_sha256'): continue
            m=json.loads(raw)
            if m.get('image')!=n or m.get('monotonic')!=t or (m.get('context') or {}).get('recording_epoch')!=e: continue
            for c in m.get('ui',[]):
                if c.get('kind') != 'inventory_etc': continue
                path=c['file']
                if not re.fullmatch(r'ui/[a-f0-9]{64}\.(?:png|webp)',path): continue
                b=read(path)
                if digest(b)==c.get('sha256'): candidates.append((t,path,b))
        except (KeyError,ValueError,TypeError): continue
    def pick(target):
        # Prefer the closest readable native crop, limit attempts and keep disagreements explicit.
        for t,path,b in sorted(candidates,key=lambda row:abs(row[0]-target))[:8]:
            if abs(t-target)>30: continue
            try: v=balance(b,tess)
            except (OSError,ValueError,subprocess.SubprocessError): continue
            if v is not None: return t,path,v
        return None
    a,b=pick(start),pick(end)
    if not a or not b or b[0]-a[0]<60: return None
    return dict(start=a[0],end=b[0],opening=a[2],closing=b[2],delta=b[2]-a[2],per_hour=rate(b[2]-a[2],b[0]-a[0]),opening_crop=a[1],closing_crop=b[1],status='inventory_crop_OCR_candidate_not_independently_verified')


def make_core(folder,target):
    omitted=[]
    with zipfile.ZipFile(target,'x',zipfile.ZIP_DEFLATED,compresslevel=3,allowZip64=True) as out:
        for p in sorted(folder.rglob('*')):
            if not p.is_file() or p.is_symlink(): continue
            n=p.relative_to(folder).as_posix()
            scene='/' not in n and re.fullmatch(r'\d{8}T\d{6}_\d+Z_\d+\.(png|jpg|jpeg|webp)',n,re.I)
            video=n.startswith('combat_video/') and n!='combat_video/manifest.json'
            if scene or video: omitted.append(n); continue
            out.write(p,n)
        out.writestr('V27_CORE_OMISSIONS.json',json.dumps(dict(source=folder.name,omitted=omitted,note='Original local session unchanged. Omitted scene/video evidence is unavailable.'),indent=2))
    with zipfile.ZipFile(target) as z:
        index(z)
        if z.testzip(): raise ValueError('core CRC failed')
    return len(omitted)


def report(z,tess):
    result=analyze(z)
    result['inventory_wallet_candidates']=[v for e in result['exp'] if (v:=inventory_wallet(z,tess,e)) is not None]
    return result


def find_tess():
    candidates=[os.environ.get('MAPLE_TESSERACT'),shutil.which('tesseract'),str(Path(os.environ.get('ProgramFiles','C:/Program Files'))/'Tesseract-OCR'/'tesseract.exe'),str(Path(os.environ.get('LOCALAPPDATA',''))/'Programs'/'Tesseract-OCR'/'tesseract.exe')]
    return next((p for p in candidates if p and Path(p).is_file()),None)


def main():
    p=argparse.ArgumentParser(); p.add_argument('--scanner',type=Path);p.add_argument('--sessions',type=Path);p.add_argument('--downloads',type=Path);p.add_argument('--archive',type=Path);a=p.parse_args()
    tess=find_tess()
    if a.archive:
        with zipfile.ZipFile(a.archive) as z: print(json.dumps(report(z,tess),indent=2,allow_nan=False))
        return
    if not all((a.scanner,a.sessions,a.downloads)): p.error('scanner, sessions and downloads required')
    a.sessions.mkdir(parents=True,exist_ok=True);a.downloads.mkdir(parents=True,exist_ok=True)
    before={q.name for q in a.sessions.iterdir() if q.is_dir()}
    rc=subprocess.call([sys.executable,str(a.scanner/'cash_overlay.py')],cwd=a.scanner)
    new=sorted((q for q in a.sessions.iterdir() if q.is_dir() and q.name not in before),key=lambda q:q.name)
    if not new: print('No new session found; original files unchanged.')
    failed=False
    for q in new:
        if not (q/'evidence_journal.jsonl').is_file(): continue
        tag=datetime.now().strftime('%Y%m%d_%H%M%S_%f')
        target=a.downloads/('Maple_Core_'+q.name+'_'+tag+'.zip')
        try:
            make_core(q,target)
            with zipfile.ZipFile(target) as z: result=report(z,tess)
            report_path=target.with_suffix('.json')
            with report_path.open('x',encoding='utf-8') as f: json.dump(result,f,indent=2,allow_nan=False)
            print('Core ZIP:',target,'\nReport:',report_path,flush=True)
            if os.name=='nt': subprocess.Popen(['explorer.exe','/select,',str(target)])
        except Exception as exc:
            failed=True; print('Recovery incomplete:',q.name,repr(exc),file=sys.stderr,flush=True)
    if rc or failed: raise SystemExit(1)


if __name__=='__main__': main()
