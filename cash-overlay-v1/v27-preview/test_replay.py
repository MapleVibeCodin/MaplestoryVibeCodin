import unittest, collections, zipfile, io, json, hashlib, os
from replay_v27 import *
class Tests(unittest.TestCase):
    def test_wallet(self):
        t={1:{0:{100000},2:{100000},120:{1005},2474:{120399},2476.0317204:{120399}}}
        self.assertEqual(wallet_endpoints(t)[0]['per_hour'],29658.91)
    def test_bad_boundary(self):
        t={1:{0:{1,2},1:{2},3:{2},100:{4},102:{4}}}
        self.assertIsNone(wallet_endpoints(t)[0]['per_hour'])
    def test_one_reading(self):
        self.assertIsNone(wallet_endpoints({1:{0:{1},100:{4}}})[0]['per_hour'])
    def test_negative(self):
        self.assertLess(wallet_endpoints({1:{0:{10},2:{10},100:{4},102:{4}}})[0]['delta'],0)
    def test_levelup(self):
        self.assertIsNone(endpoints({1:{0:{(49,1)},100:{(50,1)}}})[0]['per_hour'])
    def test_exp_conflict(self):
        self.assertEqual(endpoints({1:{0:{(49,1),(49,2)},100:{(49,3)}}}),[])
    def test_dedup(self):
        t=collections.defaultdict(lambda:collections.defaultdict(set)); add(t,1,0,(49,1));add(t,1,0,(49,1));add(t,1,100,(49,101));self.assertEqual(endpoints(t)[0]['observations'],2)
    def test_path(self):
        buf=io.BytesIO()
        with zipfile.ZipFile(buf,'w') as z:z.writestr('../bad','x')
        with zipfile.ZipFile(buf) as z:self.assertRaises(ValueError,index,z)
    def test_duplicate_path(self):
        buf=io.BytesIO()
        with zipfile.ZipFile(buf,'w') as z:z.writestr('a/b','x');z.writestr('a\\b','y')
        with zipfile.ZipFile(buf) as z:self.assertRaises(ValueError,index,z)
    def test_journal(self):
        r={'sequence':1,'previous_sha256':None,'monotonic':1,'kind':'launch'};r['sha256']=digest(json.dumps(r,sort_keys=True,separators=(',',':')).encode());self.assertEqual(len(journal(json.dumps(r).encode())),1);r['kind']='close';self.assertRaises(ValueError,journal,json.dumps(r).encode())
    @unittest.skipUnless(all(os.getenv(k) for k in ('MAPLE_SWAMP_ZIP','MAPLE_PD_ZIP','MAPLE_CORE_ZIP')), 'private replay fixtures not supplied')
    def test_real(self):
        with zipfile.ZipFile(os.environ['MAPLE_SWAMP_ZIP']) as z:
            a=analyze(z);self.assertEqual(a['exp'][-1]['per_hour'],115651.28);self.assertEqual(a['wallet'][0]['per_hour'],29658.91)
        with zipfile.ZipFile(os.environ['MAPLE_PD_ZIP']) as z:
            a=analyze(z);self.assertEqual(a['exp'][0]['per_hour'],93161.88);self.assertEqual(a['verified_sidecars'],0)
        with zipfile.ZipFile(os.environ['MAPLE_CORE_ZIP']) as z:
            a=analyze(z);self.assertEqual(a['exp'][-1]['per_hour'],115651.28);self.assertEqual(a['wallet'][0]['per_hour'],29658.91)
if __name__=='__main__':unittest.main()
