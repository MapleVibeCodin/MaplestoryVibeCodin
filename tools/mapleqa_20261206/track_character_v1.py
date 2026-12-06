"""Offline: track the player's own name tag in a MapleQA v2 session, combine with camera shift to get map-space
position, and measure response to each recorded key press. Passive: reads saved files only.
Usage: python track_character_v1.py <session_folder> <template_png>"""
import json, sys, statistics as st
from pathlib import Path
import cv2
import numpy as np

folder, tpl_path = Path(sys.argv[1]), sys.argv[2]
rep = json.loads((folder / "report.json").read_text(encoding="utf-8"))
cam = json.loads((folder / "camera_motion.json").read_text(encoding="utf-8"))
frames, ev = rep["frames"], rep["input_events"]
tpl = cv2.cvtColor(cv2.imdecode(np.fromfile(tpl_path, np.uint8), cv2.IMREAD_COLOR), cv2.COLOR_BGR2GRAY)
th, tw = tpl.shape
MIN_SCORE = 0.70
HUD_TOP = 700  # px; status bar occupies y >= ~700 at 1366x768 when visible

track, prev = [], None
cx = cy = 0.0
for f, c in zip(frames, cam):
    cx += c["dx"]; cy += c["dy"]  # cumulative content shift; map position = screen - shift
    g = cv2.cvtColor(cv2.imdecode(np.fromfile(str(folder / f["file"]), np.uint8), cv2.IMREAD_COLOR), cv2.COLOR_BGR2GRAY)
    g = g[:HUD_TOP]  # the status bar repeats the character name; never search it
    x0 = y0 = 0
    if prev is not None:  # search near the last hit first
        x0, y0 = max(0, int(prev[0]) - 220), max(0, int(prev[1]) - 220)
        sub = g[y0:int(prev[1]) + 220 + th, x0:int(prev[0]) + 220 + tw]
    else:
        sub = g
    r = cv2.matchTemplate(sub, tpl, cv2.TM_CCOEFF_NORMED)
    _, score, _, loc = cv2.minMaxLoc(r)
    if score < MIN_SCORE and prev is not None:  # fall back to the full frame
        r = cv2.matchTemplate(g, tpl, cv2.TM_CCOEFF_NORMED); _, score, _, loc = cv2.minMaxLoc(r); x0 = y0 = 0
    if score >= MIN_SCORE:
        sx, sy = loc[0] + x0 + tw / 2, loc[1] + y0 + th / 2
        prev = (sx - tw / 2, sy - th / 2)
        track.append(dict(t=f["time_ms"], sx=round(sx, 1), sy=round(sy, 1), wx=round(sx - cx, 1), wy=round(sy - cy, 1), score=round(score, 3)))
    else:
        track.append(dict(t=f["time_ms"], sx=None, sy=None, wx=None, wy=None, score=round(score, 3)))
(folder / "character_track.json").write_text(json.dumps(track), encoding="utf-8")
ok = [p for p in track if p["wx"] is not None]
print(f"tracked {len(ok)}/{len(track)} frames (score>={MIN_SCORE}); median score {st.median(p['score'] for p in ok):.3f}")

def seg(a, b):
    return [p for p in ok if a <= p["t"] <= b]

MOVE = 1.5  # px per frame
res = []
for e in ev:
    if e["type"] not in ("key_up", "key_up_at_stop"):
        continue
    d, u = e["time_ms"] - e["held_ms"], e["time_ms"]
    nxt = min((x["time_ms"] for x in ev if x["type"] == "key_down" and x["time_ms"] > d + 1), default=u + 1500)
    base = seg(d - 300, d)
    win = seg(d, min(u + 1500, max(nxt, u)))
    if len(base) < 2 or len(win) < 5:
        res.append(dict(key=e["key"], down_s=round(d / 1000, 2), note="not enough tracked frames")); continue
    x0b, y0b = st.median(p["wx"] for p in base), st.median(p["wy"] for p in base)
    onset = next((p["t"] - d for p in win if abs(p["wx"] - x0b) > 2 or abs(p["wy"] - y0b) > 2), None)
    hold = [p for p in win if d + 400 <= p["t"] <= u]
    speed = None
    if len(hold) >= 3:
        speed = (hold[-1]["wx"] - hold[0]["wx"]) / ((hold[-1]["t"] - hold[0]["t"]) / 1000)
    after = [p for p in win if p["t"] >= u]
    stop_t = None
    for a, b in zip(after, after[1:]):
        if abs(b["wx"] - a["wx"]) <= MOVE and abs(b["wy"] - a["wy"]) <= MOVE:
            stop_t = a["t"] - u; break
    x_at_up = min(after, key=lambda p: abs(p["t"] - u))["wx"] if after else None
    x_end = after[-1]["wx"] if after else None
    rise = min(p["wy"] for p in win) - y0b
    land = next((p["t"] - d for p in win if p["t"] > d + 100 and abs(p["wy"] - y0b) <= 2 and p["t"] > d + (onset or 0) + 100), None)
    res.append(dict(key=e["key"], down_s=round(d / 1000, 2), held_ms=round(e["held_ms"]),
                    onset_ms=None if onset is None else round(onset),
                    hold_speed_px_s=None if speed is None else round(speed, 1),
                    stop_after_release_ms=None if stop_t is None else round(stop_t),
                    slide_after_release_px=None if x_at_up is None else round(x_end - x_at_up, 1),
                    net_dx_px=round(win[-1]["wx"] - x0b, 1), max_rise_px=round(-rise, 1),
                    tracked=f"{len(win)}", window_end_s=round(min(u + 1500, max(nxt, u)) / 1000, 2)))
for r in res:
    print(r)
(folder / "press_response_tracked.json").write_text(json.dumps(res, indent=1), encoding="utf-8")
