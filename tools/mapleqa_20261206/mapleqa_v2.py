"""MapleQA v2: passive movement-learning recorder and offline reviewer.

Records the selected game window and YOUR OWN manual key/mouse input on one clock, so movement can be
learned offline as input -> observed output. It never sends input to the game, never reads game memory,
and stops when the window loses focus. Everything stays under %USERPROFILE%\\MapleQA.

Run:  & "$env:USERPROFILE\\MapleQA\\venv\\Scripts\\python.exe" "$env:USERPROFILE\\MapleQA\\src\\mapleqa_v2.py"
Test: same command with --selftest
"""
import ctypes
import csv
import json
import queue
import shutil
import sys
import threading
import time
import winsound


def beep(freq, ms):
    threading.Thread(target=winsound.Beep, args=(freq, ms), daemon=True).start()
from datetime import datetime
from pathlib import Path

import cv2
import numpy as np

ROOT = Path.home() / "MapleQA"
CONFIG_PATH = ROOT / "config" / "mapleqa_v2.json"
DEFAULT_CONFIG = {
    "target_fps": 30,
    "jpeg_quality": 90,
    "max_seconds": 600,
    # Keys recorded while the game window is focused. Letters/digits are excluded by default so chat and
    # passwords are never logged. Add your own movement/skill keys here if you rebound them.
    "record_keys": ["left", "right", "up", "down", "alt_l", "alt_r", "alt_gr", "ctrl_l", "ctrl_r",
                    "shift", "shift_r", "space"],
    # Recorder controls (not sent to the game). Change them if these are bound in your keymap;
    # a Logitech G-key can be mapped to them in G HUB.
    "marker_key": "f11",
    "stop_key": "f12",
    "dark_threshold": 20,
    "dark_fraction": 0.96,
}
STATES = ["Unknown", "Loading", "FM Entrance", "FM Room", "Shop Open", "Inventory", "Dialogue", "Other"]


def write_json(path, data):
    path.write_text(json.dumps(data, indent=2), encoding="utf-8")


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8-sig"))


def load_config():
    cfg = dict(DEFAULT_CONFIG)
    if CONFIG_PATH.exists():
        cfg.update(read_json(CONFIG_PATH))
    else:
        CONFIG_PATH.parent.mkdir(parents=True, exist_ok=True)
        write_json(CONFIG_PATH, cfg)
    return cfg


# ---------------------------------------------------------------- pure analysis (self-tested)
def is_dark(image, threshold=20, fraction=0.96):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    return float(np.mean(gray < threshold)) > fraction


def signature(image):
    return cv2.resize(cv2.cvtColor(image, cv2.COLOR_BGR2GRAY), (48, 27), interpolation=cv2.INTER_AREA).astype(np.float32)


def distance(a, b):
    return float(np.mean(np.abs(a - b)))


def classify(image, references, threshold=12.0, cfg=DEFAULT_CONFIG):
    if is_dark(image, cfg["dark_threshold"], cfg["dark_fraction"]):
        return "Loading", 0.0
    if not references:
        return "Unknown", None
    sig = signature(image)
    score, label = min((distance(sig, ref), lab) for lab, ref in references)
    return (label if score <= threshold else "Unknown"), round(score, 2)


class KeyState:
    """Turns raw hook callbacks into clean down/up edges: OS auto-repeat while a key is held is dropped."""
    def __init__(self):
        self.held = {}

    def down(self, key, t):
        if key in self.held:
            return None  # auto-repeat
        self.held[key] = t
        return {"time_ms": t, "type": "key_down", "key": key}

    def up(self, key, t):
        start = self.held.pop(key, None)
        if start is None:
            return None  # release of a key pressed before recording/focus
        return {"time_ms": t, "type": "key_up", "key": key, "held_ms": round(t - start, 2)}

    def release_all(self, t):
        return [dict(self.up(k, t), type="key_up_at_stop") for k in list(self.held)]


def held_at(events, t):
    """Keys held at time t (ms), from clean down/up edges."""
    held = set()
    for e in events:
        if e["time_ms"] > t:
            break
        if e["type"] == "key_down":
            held.add(e["key"])
        elif e["type"] in ("key_up", "key_up_at_stop"):
            held.discard(e["key"])
    return sorted(held)


def dark_spans(frames):
    spans, start = [], None
    for f in frames:
        if f["dark"] and start is None:
            start = f["time_ms"]
        elif not f["dark"] and start is not None:
            spans.append({"start_ms": start, "end_ms": f["time_ms"], "duration_ms": round(f["time_ms"] - start, 2)})
            start = None
    if start is not None:
        spans.append({"start_ms": start, "end_ms": None, "duration_ms": None})
    return spans


def trials(events, end_ms):
    """Split the session at marker presses; summarise key holds per trial."""
    marks = [e["time_ms"] for e in events if e["type"] == "marker"]
    bounds = list(zip([0.0] + marks, marks + [end_ms]))
    out = []
    for n, (a, b) in enumerate(bounds):
        ups = [e for e in events if e["type"] in ("key_up", "key_up_at_stop") and a <= e["time_ms"] - e["held_ms"] < b]
        out.append({"trial": n, "start_ms": a, "end_ms": b,
                    "presses": [{"key": e["key"], "down_ms": round(e["time_ms"] - e["held_ms"] - a, 2),
                                 "held_ms": e["held_ms"]} for e in sorted(ups, key=lambda e: e["time_ms"] - e["held_ms"])]})
    return out


def timing_stats(frames):
    t = [f["time_ms"] for f in frames]
    gaps = sorted(b - a for a, b in zip(t, t[1:]))
    if not gaps:
        return {}
    pick = lambda q: round(gaps[min(len(gaps) - 1, int(q * len(gaps)))], 2)
    return {"interval_ms_p50": pick(0.5), "interval_ms_p95": pick(0.95), "interval_ms_max": round(gaps[-1], 2)}


def selftest():
    black, white = np.zeros((90, 160, 3), np.uint8), np.full((90, 160, 3), 255, np.uint8)
    assert is_dark(black) and not is_dark(white)
    assert classify(white, [("Ref", signature(white))])[0] == "Ref"
    assert classify(white, [])[0] == "Unknown" and classify(black, [])[0] == "Loading"
    ks = KeyState()
    ev = [ks.down("right", 100), ks.down("right", 130), ks.down("right", 160), ks.down("alt_l", 400),
          ks.up("alt_l", 480), ks.up("right", 900), ks.up("left", 950)]
    ev = [e for e in ev if e]
    assert [e["type"] for e in ev] == ["key_down", "key_down", "key_up", "key_up"], ev  # repeats dropped
    assert ev[3]["held_ms"] == 800 and ev[2]["held_ms"] == 80
    assert held_at(ev, 450) == ["alt_l", "right"] and held_at(ev, 950) == []
    ks.down("up", 1000); assert ks.release_all(1200)[0]["held_ms"] == 200
    fr = [{"time_ms": t, "dark": d} for t, d in [(0, 0), (33, 1), (66, 1), (100, 0), (133, 1)]]
    assert dark_spans(fr) == [{"start_ms": 33, "end_ms": 100, "duration_ms": 67}, {"start_ms": 133, "end_ms": None, "duration_ms": None}]
    tr = trials(sorted(ev + [{"time_ms": 300, "type": "marker"}], key=lambda e: e["time_ms"]), 1000)
    assert [len(t["presses"]) for t in tr] == [1, 1] and tr[1]["presses"][0] == {"key": "alt_l", "down_ms": 100, "held_ms": 80}
    assert timing_stats([{"time_ms": x} for x in (0, 33, 66, 120)])["interval_ms_max"] == 54
    print("MapleQA v2 self-tests: PASS (13 checks)")


# ---------------------------------------------------------------- recording
def select_window():
    import win32gui
    wins = []
    win32gui.EnumWindows(lambda h, _: wins.append((h, win32gui.GetWindowText(h)))
                         if win32gui.IsWindowVisible(h) and win32gui.GetWindowText(h) else None, None)
    likely = [w for w in wins if "maple" in w[1].lower()]
    for i, (_, title) in enumerate(wins):
        print(f"[{i}] {title}{'   <- likely' if (_, title) in likely else ''}")
    default = wins.index(likely[0]) if len(likely) == 1 else None
    raw = input(f"Game window number{f' [{default}]' if default is not None else ''}: ").strip()
    return wins[int(raw) if raw else default]


def client_box(hwnd):
    import win32gui
    l, t, r, b = win32gui.GetClientRect(hwnd)
    x, y = win32gui.ClientToScreen(hwnd, (0, 0))
    return {"left": x, "top": y, "width": r - l, "height": b - t}


def find_window(match):
    import win32gui
    wins = []
    win32gui.EnumWindows(lambda h, _: wins.append((h, win32gui.GetWindowText(h)))
                         if win32gui.IsWindowVisible(h) and win32gui.GetWindowText(h) == match else None, None)
    if len(wins) != 1:
        raise SystemExit(f"Expected exactly one window titled {match!r}, found {len(wins)}")
    return wins[0]


def record_session(cfg, window=None, seconds=None, wait_focus=5):
    import mss
    import win32gui
    from pynput import keyboard, mouse

    hwnd, title = find_window(window) if window else select_window()
    if seconds is None:
        seconds = int(input(f"Max seconds [120, up to {cfg['max_seconds']}]: ") or "120")
    seconds = max(5, min(seconds, cfg["max_seconds"]))
    out = ROOT / "recordings" / datetime.now().strftime("%Y%m%d_%H%M%S")
    out.mkdir(parents=True)
    keys = set(cfg["record_keys"])
    marker_key, stop_key = cfg["marker_key"], cfg["stop_key"]

    print(f"\nClick into the game within {wait_focus} s; recording starts when it has focus. Play manually. {marker_key.upper()} = mark next trial, "
          f"{stop_key.upper()} = stop. Don't type in chat while recording.")
    deadline = time.time() + wait_focus
    while win32gui.GetForegroundWindow() != hwnd and time.time() < deadline:
        time.sleep(0.1)
    if win32gui.GetForegroundWindow() != hwnd:
        print("Cancelled: the game window is not focused.")
        shutil.rmtree(out)
        return None

    t0 = time.perf_counter()
    now = lambda: round((time.perf_counter() - t0) * 1000, 2)
    focused = lambda: win32gui.GetForegroundWindow() == hwnd
    events, lock, stop = [], threading.Lock(), threading.Event()
    ks = KeyState()
    marker_n = [0]

    def add(e):
        if e:
            with lock:
                events.append(e)

    def name(k):
        return str(getattr(k, "char", None) or getattr(k, "name", "")).lower()

    def on_press(k):
        t, n = now(), name(k)
        if not focused():
            return
        if n == stop_key:
            stop.set()
        elif n == marker_key:
            marker_n[0] += 1
            beep(1200, 120)
            add({"time_ms": t, "type": "marker", "label": f"trial {marker_n[0]}"})
            print(f"  marker {marker_n[0]} at {t / 1000:.2f}s")
        elif n in keys:
            with lock:
                e = ks.down(n, t)
            add(e)

    def on_release(k):
        t, n = now(), name(k)
        if n in keys:
            with lock:
                e = ks.up(n, t)
            add(e)

    def on_click(x, y, button, pressed):
        t = now()
        if focused():
            b = client_box(hwnd)
            add({"time_ms": t, "type": "mouse_down" if pressed else "mouse_up",
                 "position": [x - b["left"], y - b["top"]], "button": str(button).split(".")[-1]})

    # Writer thread: JPEG encoding off the capture loop so capture timing stays steady.
    q, frames, dropped = queue.Queue(maxsize=120), [], [0]

    def writer():
        while True:
            item = q.get()
            if item is None:
                return
            i, img, meta = item
            ok, buf = cv2.imencode(".jpg", img, [cv2.IMWRITE_JPEG_QUALITY, cfg["jpeg_quality"]])
            if ok:
                (out / meta["file"]).write_bytes(buf.tobytes())

    wt = threading.Thread(target=writer, daemon=True)
    wt.start()
    kl, ml = keyboard.Listener(on_press=on_press, on_release=on_release), mouse.Listener(on_click=on_click)
    kl.start(); ml.start()
    status, period = "completed", 1.0 / cfg["target_fps"]
    was_focused = True
    beep(900, 100); time.sleep(0.15); beep(900, 100)
    try:
        with mss.MSS() as sct:
            next_t = time.perf_counter()
            while not stop.is_set():
                if (time.perf_counter() - t0) >= seconds:
                    break
                if not focused():  # pause, do not stop: resume when the game is focused again
                    if was_focused:
                        was_focused = False; beep(400, 250)
                        add({"time_ms": now(), "type": "focus_lost"})
                        with lock:
                            events.extend(ks.release_all(now()))
                    time.sleep(0.05); next_t = time.perf_counter(); continue
                if not was_focused:
                    was_focused = True; beep(900, 100)
                    add({"time_ms": now(), "type": "focus_gained"})
                box = client_box(hwnd)
                if box["width"] <= 0 or box["height"] <= 0:
                    status = "stopped_window_minimized"; break
                g0 = now()
                img = cv2.cvtColor(np.asarray(sct.grab(box)), cv2.COLOR_BGRA2BGR)
                g1 = now()
                meta = {"file": f"{len(frames):06d}.jpg", "time_ms": round((g0 + g1) / 2, 2), "grab_ms": round(g1 - g0, 2),
                        "dark": int(is_dark(img, cfg["dark_threshold"], cfg["dark_fraction"])), "size": [box["width"], box["height"]]}
                try:
                    q.put_nowait((len(frames), img, meta)); frames.append(meta)
                except queue.Full:
                    dropped[0] += 1
                next_t += period
                time.sleep(max(0.0, next_t - time.perf_counter()))
                if time.perf_counter() - next_t > 0.5:
                    next_t = time.perf_counter()  # fell far behind; resync instead of bursting
    except KeyboardInterrupt:
        status = "stopped_by_user"
    except Exception as exc:  # recorded, not hidden
        status = f"error: {type(exc).__name__}: {exc}"
    finally:
        kl.stop(); ml.stop()
        end = now()
        with lock:
            events.extend(ks.release_all(end))
        q.put(None); wt.join(timeout=60)

    events.sort(key=lambda e: e["time_ms"])
    dur_s = max(end / 1000, 0.001)
    report = {"version": "2.1", "window": title, "status": status, "duration_ms": end,
              "target_fps": cfg["target_fps"], "achieved_fps": round(len(frames) / dur_s, 2),
              "frames_dropped": dropped[0], **timing_stats(frames),
              "clock": "time.perf_counter, shared by capture and input hooks; input times are hook callback times",
              "recorded_keys": sorted(keys), "frames": frames, "input_events": events,
              "dark_spans": dark_spans(frames), "trials": trials(events, end)}
    write_json(out / "report.json", report)
    with (out / "events.csv").open("w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["time_ms", "type", "key", "held_ms", "label", "position", "button"])
        w.writeheader(); w.writerows(events)
    print(f"\n{status}: {len(frames)} frames, {report['achieved_fps']} fps (target {cfg['target_fps']}), "
          f"{dropped[0]} dropped, frame gap p95 {report.get('interval_ms_p95')} ms")
    print(f"{sum(e['type'] == 'key_down' for e in events)} key presses, {marker_n[0]} markers, "
          f"{len(report['dark_spans'])} dark spans\nSession: {out}")
    return out


# ---------------------------------------------------------------- offline review
def review_session(folder, cfg):
    import tkinter as tk
    from tkinter import ttk
    from PIL import Image, ImageTk

    report = read_json(folder / "report.json")
    frames, events = report.get("frames", []), report.get("input_events", [])
    if not frames:
        print("No recorded frames."); return
    ann_path = folder / "annotations.json"
    ann = read_json(ann_path) if ann_path.exists() else {}
    labels, points = ann.setdefault("labels", {}), ann.setdefault("character_points", {})
    load = lambda i: cv2.imdecode(np.fromfile(str(folder / frames[i]["file"]), np.uint8), cv2.IMREAD_COLOR)

    win = tk.Tk(); win.title(f"MapleQA v2 review - {folder.name}"); win.geometry("1100x800")
    canvas = tk.Canvas(win, width=1000, height=560, bg="black"); canvas.pack(fill="both", expand=True)
    info = tk.StringVar(); tk.Label(win, textvariable=info, font=("Consolas", 10), justify="left").pack()
    idx, playing, shown, refs = tk.IntVar(value=0), [False], {}, []

    def rebuild_refs():
        refs.clear()
        for k, lab in labels.items():
            if lab not in ("Unknown", "Loading"):
                im = load(int(k))
                if im is not None:
                    refs.append((lab, signature(im)))

    def draw(*_):
        i = int(float(idx.get())); f = frames[i]; im = load(i)
        if im is None:
            return
        cand, score = classify(im, refs, cfg=cfg)
        h, w = im.shape[:2]; cw, ch = max(canvas.winfo_width(), 2), max(canvas.winfo_height(), 2)
        s = min(cw / w, ch / h); dw, dh = max(1, int(w * s)), max(1, int(h * s)); ox, oy = (cw - dw) // 2, (ch - dh) // 2
        photo = ImageTk.PhotoImage(Image.fromarray(cv2.cvtColor(cv2.resize(im, (dw, dh)), cv2.COLOR_BGR2RGB)))
        canvas.delete("all"); canvas.create_image(ox, oy, anchor="nw", image=photo); canvas.image = photo
        shown.update(s=s, ox=ox, oy=oy, w=w, h=h)
        p = points.get(str(i))
        if p:
            x, y = ox + p[0] * s, oy + p[1] * s
            canvas.create_oval(x - 7, y - 7, x + 7, y + 7, outline="yellow", width=2)
        info.set(f"Frame {i + 1}/{len(frames)}  t={f['time_ms'] / 1000:.3f}s  keys held: {', '.join(held_at(events, f['time_ms'])) or '-'}\n"
                 f"Label: {labels.get(str(i), '-')}   candidate: {cand} (distance {score})   dark: {bool(f.get('dark'))}")

    def step(d):
        idx.set(max(0, min(len(frames) - 1, int(float(idx.get())) + d))); draw()

    def mark(ev):
        if shown:
            x, y = (ev.x - shown["ox"]) / shown["s"], (ev.y - shown["oy"]) / shown["s"]
            if 0 <= x < shown["w"] and 0 <= y < shown["h"]:
                points[str(int(float(idx.get())))] = [round(x, 1), round(y, 1)]; write_json(ann_path, ann); draw()

    def label(lab):
        labels[str(int(float(idx.get())))] = lab; write_json(ann_path, ann); rebuild_refs(); draw()

    def tick():
        if playing[0] and int(float(idx.get())) < len(frames) - 1:
            i = int(float(idx.get()))
            step(1); win.after(max(10, int(frames[i + 1]["time_ms"] - frames[i]["time_ms"])), tick)
        else:
            playing[0] = False

    def export():
        marked = sorted((int(k), v) for k, v in points.items())
        moves = [{"from_frame": a, "to_frame": b, "dt_ms": round(frames[b]["time_ms"] - frames[a]["time_ms"], 2),
                  "dx_px": round(q[0] - p[0], 1), "dy_px": round(q[1] - p[1], 1),
                  "keys_held_from": held_at(events, frames[a]["time_ms"]), "camera_compensated": False}
                 for (a, p), (b, q) in zip(marked, marked[1:])]
        write_json(folder / "analysis.json", {"screen_relative_moves": moves, "trials": report.get("trials"),
                                              "dark_spans": report.get("dark_spans"), "labels": labels,
                                              "note": "Screen pixels, not world units; camera scroll not removed."})
        z = shutil.make_archive(str(ROOT / "reports" / f"MapleQA_v2_{folder.name}"), "zip", folder)
        info.set(f"Exported {z}\nContains screenshots (names, chat): review before sharing.")

    canvas.bind("<Button-1>", mark); canvas.bind("<Configure>", draw)
    ttk.Scale(win, from_=0, to=len(frames) - 1, variable=idx, command=draw).pack(fill="x", padx=15)
    bar = tk.Frame(win); bar.pack()
    for t, fn in [("< Prev", lambda: step(-1)), ("Next >", lambda: step(1)),
                  ("Play", lambda: (playing.__setitem__(0, True), tick())), ("Pause", lambda: playing.__setitem__(0, False))]:
        tk.Button(bar, text=t, command=fn).pack(side="left")
    sb = tk.Frame(win); sb.pack(pady=4)
    for st in STATES:
        tk.Button(sb, text=st, command=lambda s=st: label(s)).pack(side="left")
    tk.Button(win, text="EXPORT", command=export, bg="#226644", fg="white").pack(pady=4)
    win.bind("<Left>", lambda _: step(-1)); win.bind("<Right>", lambda _: step(1))
    rebuild_refs(); win.after(100, draw); win.mainloop()


def main():
    ctypes.windll.user32.SetProcessDPIAware()
    selftest()
    if "--selftest" in sys.argv:
        return
    cfg = load_config()
    print(f"\n=== MAPLEQA v2 (passive) ===  config: {CONFIG_PATH}\n[1] Record  [2] Review")
    if "--record" in sys.argv:  # non-interactive start: --record "Window Title" seconds wait_focus
        a = sys.argv[sys.argv.index("--record") + 1:]
        folder = record_session(cfg, window=a[0], seconds=int(a[1]), wait_focus=int(a[2]))
        if folder:
            review_session(folder, cfg)
        return
    choice = input("Select [1]: ").strip() or "1"
    if choice == "1":
        folder = record_session(cfg)
        if folder:
            review_session(folder, cfg)
    elif choice == "2":
        sessions = sorted((p.parent for p in (ROOT / "recordings").glob("*/report.json")), reverse=True)
        for i, s in enumerate(sessions):
            print(f"[{i}] {s.name}")
        if sessions:
            review_session(sessions[int(input("Session [0]: ") or 0)], cfg)


if __name__ == "__main__":
    main()
