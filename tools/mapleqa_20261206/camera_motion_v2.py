"""Offline camera shift v2: block matching (normalized cross-correlation) of a large central patch of the previous
frame inside the current frame, with parabolic sub-pixel refinement. Replaces v1 phase correlation, which showed a
constant ~+0.5 px/frame bias on still footage. Writes camera_motion.json (same format as v1).
Usage: python camera_motion_v2.py <session_folder> [--selftest]"""
import json, sys
from pathlib import Path
import cv2
import numpy as np

M = 48  # search margin, px per frame

def load(path):
    g = cv2.imdecode(np.fromfile(str(path), np.uint8), cv2.IMREAD_GRAYSCALE)
    return g[:700].astype(np.float32)  # exclude status bar rows

def sub(v, i):
    if 0 < i < len(v) - 1:
        a, b, c = v[i - 1], v[i], v[i + 1]
        d = a - 2 * b + c
        return i + (0.5 * (a - c) / d if d != 0 else 0.0)
    return float(i)

def shift(prev, cur):
    h, w = prev.shape
    y0, y1, x0, x1 = int(h * 0.15), int(h * 0.85), int(w * 0.18), int(w * 0.92)
    patch = prev[y0 + M:y1 - M, x0 + M:x1 - M]
    region = cur[y0:y1, x0:x1]
    r = cv2.matchTemplate(region, patch, cv2.TM_CCOEFF_NORMED)
    _, score, _, (lx, ly) = cv2.minMaxLoc(r)
    fx, fy = sub(r[ly, :], lx), sub(r[:, lx], ly)
    return round(float(fx) - M, 2), round(float(fy) - M, 2), round(float(score), 3)  # content displacement prev -> cur

def selftest():
    rng = np.random.default_rng(1)
    base = cv2.GaussianBlur(rng.random((760, 1400)).astype(np.float32) * 255, (0, 0), 3)
    a = base[30:730, 20:1386]
    for dx, dy in [(0, 0), (5, -3), (-17, 8)]:
        b = base[30 - dy:730 - dy, 20 - dx:1386 - dx]
        got = shift(a, b)
        assert abs(got[0] - dx) < 0.3 and abs(got[1] - dy) < 0.3, (dx, dy, got)
    print("camera_motion_v2 self-test: PASS")

def main(folder):
    folder = Path(folder)
    rep = json.loads((folder / "report.json").read_text(encoding="utf-8"))
    rows, prev = [], None
    for f in rep["frames"]:
        g = load(folder / f["file"])
        d = (0.0, 0.0, 1.0) if prev is None else shift(prev, g)
        rows.append({"t_ms": f["time_ms"], "dx": d[0], "dy": d[1], "resp": d[2]})
        prev = g
    (folder / "camera_motion.json").write_text(json.dumps(rows), encoding="utf-8")
    print(f"{len(rows)} frames -> camera_motion.json (block matching)")

if __name__ == "__main__":
    selftest()
    if "--selftest" not in sys.argv:
        main(sys.argv[1])
