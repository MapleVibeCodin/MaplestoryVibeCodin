import tempfile,unittest,json,time
from pathlib import Path
import numpy as np
import cv2
from combat_evidence import CombatRecorder,hotspot_report,sha

class Tests(unittest.TestCase):
    def test_video(self):
        with tempfile.TemporaryDirectory() as d:
            r=CombatRecorder(d,chunk_frames=3)
            for i in range(7):
                r.offer(np.full((120,160,3),i*25,np.uint8),i*.25,{'map':'A','recording_epoch':1},[0,0,160,120],i)
                time.sleep(.04)
            p=r.close();m=json.loads(p.read_text())
            self.assertIsNone(m['error']);self.assertEqual(m['written'],7)
            self.assertEqual(m['missing'],0)
            self.assertEqual(len(m['chunks']),3)
            timestamps=[]
            for c in m['chunks']:
                v=p.parent/c['video'];idx=p.parent/c['index']
                self.assertEqual(sha(v),c['video_sha256']);self.assertEqual(sha(idx),c['index_sha256'])
                cap=cv2.VideoCapture(str(v));n=0
                while cap.read()[0]:n+=1
                cap.release();self.assertEqual(n,c['frames'])
                timestamps.extend(json.loads(l)['monotonic'] for l in idx.read_text().splitlines())
            self.assertEqual(timestamps,[i*.25 for i in range(7)])
    def test_cap(self):
        with tempfile.TemporaryDirectory() as d:
            r=CombatRecorder(d,max_bytes=1,chunk_frames=1)
            for i in range(4):
                r.offer(np.zeros((120,160,3),np.uint8),i*.25,{},[0,0,160,120],i);time.sleep(.05)
            m=json.loads(r.close().read_text());self.assertTrue(m['capped']);self.assertEqual(m['written'],1);self.assertEqual(m['missing'],3)
    def test_hotspots(self):
        def row(t,x=9,epoch=1):return dict(monotonic=t,status='candidate',map='A',epoch=epoch,segment=1,level=1,rect=[0,0,100,100],box=[0,0,40,40],self_xy=[x,9])
        def ev(i,t,epoch=1,amount=93):return dict(index=i,born=t,map='A',epoch=epoch,status='accepted',tracking_enabled=True,event=['own_exp',amount])
        m=hotspot_report([row(0),row(.25),row(.5),row(3),row(3.25),row(3.5,epoch=2)],[ev(1,.1),ev(1,.1),ev(2,1),ev(3,3.1,2),ev(4,.2,amount=99)],{'A':('x',[('Stirge',93)])},min_seconds=.5)
        self.assertEqual(len(m['rows']),1);self.assertEqual(m['rows'][0]['awards'],1);self.assertEqual(m['rows'][0]['observed_seconds'],.75);self.assertEqual(m['rows'][0]['awards_hr'],4800)
        self.assertEqual(m['unassigned'],{'position_gap':1,'scope_mismatch':1,'ambiguous_amount':1})
if __name__=='__main__':unittest.main()
