"""Portal/map transition timing from frames of saved, user-permitted recordings. Offline, stdlib only.
Input: a folder of 24-bit BMP frames f00000.bmp... written by tools/video_frames_20261206.ps1 at a known rate.
Measures per-frame mean luma (BT.601) and reports dark runs (mean luma <= dark), with the fade frames on each side
(luma between dark and the median of the clip's bright frames). No game, capture, input or network interface.
Timing resolution is one sample period (1/hz); thumbnail extraction uses NearestFrame, so this is an observation
of the recording, not of client internals."""
import json, struct, sys, unittest
from pathlib import Path

def read_bmp_luma(path):
    b = Path(path).read_bytes()
    if b[:2] != b'BM':
        raise ValueError('not a BMP')
    off, = struct.unpack_from('<I', b, 10)
    w, h, _, bpp, comp = struct.unpack_from('<iiHHI', b, 18)
    if bpp != 24 or comp != 0:
        raise ValueError('24-bit uncompressed BMP required')
    stride = (w * 3 + 3) & ~3
    total = 0
    for y in range(abs(h)):
        row = b[off + y * stride: off + y * stride + w * 3]
        bs, gs, rs = sum(row[0::3]), sum(row[1::3]), sum(row[2::3])
        total += 0.299 * rs + 0.587 * gs + 0.114 * bs
    return total / (w * abs(h))

def runs(luma, hz, dark=None, min_frames=2, dark_frac=0.25):
    """Dark runs of >= min_frames samples. Each run reports fade-out and fade-in lengths: contiguous samples
    adjacent to the run whose luma is below half of the clip's bright median. HUD elements stay visible during
    a transition, so the default dark threshold is relative: dark_frac x the clip's 75th-percentile luma (robust when much of a clip is dark)."""
    if dark is None:
        dark = dark_frac * sorted(luma)[(3 * len(luma)) // 4]
    bright = sorted(v for v in luma if v > dark)
    ref = bright[len(bright) // 2] if bright else 0.0
    half = ref / 2
    out, i, n = [], 0, len(luma)
    while i < n:
        if luma[i] <= dark:
            j = i
            while j + 1 < n and luma[j + 1] <= dark:
                j += 1
            if j - i + 1 >= min_frames:
                a = i
                while a - 1 >= 0 and dark < luma[a - 1] < half:
                    a -= 1
                z = j
                while z + 1 < n and dark < luma[z + 1] < half:
                    z += 1
                out.append(dict(start_s=round(i / hz, 3), dark_frames=j - i + 1, dark_s=round((j - i + 1) / hz, 3),
                                fade_out_frames=i - a, fade_in_frames=z - j,
                                total_s=round((z - a + 1) / hz, 3), at_clip_edge=(a == 0 or z == n - 1)))
            i = j + 1
        else:
            i += 1
    return dict(bright_median=round(ref, 1), dark_threshold=round(dark, 1), runs=out)

def analyze(folder, hz):
    files = sorted(Path(folder).glob('f*.bmp'))
    luma = [read_bmp_luma(f) for f in files]
    return dict(frames=len(luma), hz=hz, **runs(luma, hz))

def _bmp(path, w, h, rgb):
    stride = (w * 3 + 3) & ~3
    row = bytes([rgb[2], rgb[1], rgb[0]]) * w + b'\0' * (stride - w * 3)
    data = row * h
    hdr = b'BM' + struct.pack('<IHHI', 54 + len(data), 0, 0, 54) + struct.pack('<IiiHHIIiiII', 40, w, h, 1, 24, 0, len(data), 0, 0, 0, 0)
    Path(path).write_bytes(hdr + data)

class Tests(unittest.TestCase):
    def test_bmp_luma(self):
        import tempfile, os
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'f00000.bmp'); _bmp(p, 5, 3, (200, 100, 50))  # odd width exercises row padding
            self.assertAlmostEqual(read_bmp_luma(p), 0.299 * 200 + 0.587 * 100 + 0.114 * 50, places=6)
    def test_runs(self):
        luma = [120] * 10 + [60, 30] + [2] * 9 + [40] + [120] * 10 + [3] + [120] * 3
        r = runs(luma, 30, dark=16)
        self.assertEqual(r['bright_median'], 120)
        self.assertEqual(len(r['runs']), 1)  # single dark frame ignored
        x = r['runs'][0]
        self.assertEqual((x['dark_frames'], x['fade_out_frames'], x['fade_in_frames']), (9, 1, 1))  # 60 is not < 60
        self.assertEqual((x['start_s'], x['dark_s'], x['total_s'], x['at_clip_edge']), (0.4, 0.3, 0.367, False))
    def test_relative_threshold(self):
        r = runs([100] * 20 + [60, 20, 19, 19, 20, 70] + [100] * 20, 30)  # HUD keeps luma near 20
        self.assertEqual((r['dark_threshold'], len(r['runs']), r['runs'][0]['dark_frames']), (25.0, 1, 4))
    def test_edge(self):
        self.assertTrue(runs([1, 1, 1, 100, 100], 10)['runs'][0]['at_clip_edge'])
    def test_folder(self):
        import tempfile, os
        with tempfile.TemporaryDirectory() as d:
            for i, v in enumerate([100, 100, 0, 0, 0, 100]):
                _bmp(os.path.join(d, f'f{i:05d}.bmp'), 4, 2, (v, v, v))
            r = analyze(d, 10)
            self.assertEqual((r['frames'], len(r['runs']), r['runs'][0]['dark_frames']), (6, 1, 3))

if __name__ == '__main__':
    if sys.argv[1:2] == ['--test']:
        unittest.main(argv=[sys.argv[0], '-v'])
    else:
        print(json.dumps(analyze(sys.argv[1], float(sys.argv[2])), indent=1))
