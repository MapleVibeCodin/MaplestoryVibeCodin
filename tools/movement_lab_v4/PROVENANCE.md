# Movement lab v4 — calibration provenance (2026-12-06)

v4 is a dated replacement for `tools/movement_lab_v3/`, which is unchanged.

- **Level:** the same original test level as v3.
- **Physics:** the v3 model plus a stopping deceleration.
- **Constants:** replaced with values measured from one manual recording.
- **Scope:** no game data or coordinates are used, and nothing sends input to any application.

## How the values were measured
- **Recording:** `MapleQA v2`, a passive recorder (`tools/mapleqa_20261206/mapleqa_v2.py`). It saved the game window at 29 fps and the player's own key down/up edges on the same clock. It sends no input.
- **Trials:** the player did them by hand: taps, holds, a jump in place, a running jump, a rope climb.
- **Character position:** the player's name tag was template-matched in each frame (`track_character_v1.py`). The status-bar copy of the name was excluded. 786 of 1,688 frames were tracked, and all trials fell inside the tracked part.
- **Camera:** shift measured by block matching (`camera_motion_v2.py`); it reads 0.00 px on still frames.
  - An earlier phase-correlation method had a +0.5 px/frame bias (about 15 px/s) and was discarded.
- **Position in the map:** screen position minus the accumulated camera shift. Units are screen pixels at 1366×768.
- **Kept private:** the recording, frames and name-tag template stay local. Only numbers are published here.

## Results
| Value | v3 | v4 | Evidence |
|---|---|---|---|
| Walk speed | 150 px/s (formula at Speed 100) | **176 px/s** | 3 holds: 174.9, 178.9, 174.8. The character's Speed stat is unknown; the formula is still available via `speedStat` |
| Jump height | 60 px placeholder | **78 px** | 2 jumps: 77.9, 77.9 |
| Jump airtime | 0.642 s (unvalidated) | **0.565 s** | 2 jumps: 0.569, 0.564 (takeoff to landing) |
| Gravity / launch speed | derived | 1,955 px/s² / 552 px/s | derived from the height and airtime |
| Climb speed | 100 px/s placeholder | **80 px/s** | 1 climb, measured over 1.4 s |
| Stopping | instant | **700 px/s² deceleration** | 2 releases: settled in 190–225 ms with a 20–24 px slide. 176²/(2×22) ≈ 700 |
| Key down → first motion | not modelled | not modelled | 77–119 ms walking, 45–65 ms jumping. This can't be separated from input-hook and capture latency (±34 ms), so it is left out of the model |

## The v3 discrepancy (146 px vs 96 px per jump)
- **Measured:** the running jump covered **94.9 px** while airborne, in 564 ms.
- **Model:** v4 gives 99.7 px (+5.1%), because it keeps full walking speed in the air; the recording showed 168 px/s in the air against 180 px/s on the ground just before.
- **Conclusion:** the older 146 px figure was probably the distance between repeated jumps, which includes time on the ground, as v3 suspected.

## Limitations
- **Too few repeats** to estimate spread: 3 walks, 2 jumps, 1 climb, 2 measured stops.
- **One unexplained slide:** a 3.5 s hold slid 78 px after release, against 20–24 px after the shorter holds. It could be real (momentum) or a tracking artifact. Not modelled.
- **Not measured:** air-control speed, rope jump-off, drop-through and the Speed/Jump stat effects.

## Tests
- `node tools/movement_lab_v4/test_physics.js`: **18/18 pass** on Windows (Node v26.13.0).
  - 6 check that the model reproduces the measured constants.
  - 2 check agreement with observations that were not used to fit it.
  - 10 are v3 behaviour carried over.
- v3 still passes 15/15.
