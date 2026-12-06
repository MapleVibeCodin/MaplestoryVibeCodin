# Movement & input lab v3 — provenance and results (2026-12-06)

An original, offline test level and physics. It does not use or reproduce any game's maps, coordinates, art or data, and it sends no input to any other application. It builds on `tools/movement_input_lab_v2.html`, which is unchanged.

## Reference values
| Value | Used | Source | Status |
|---|---|---|---|
| Walk speed | 1.25 × (Speed + 20) px/s; 150 at Speed 100 | MeowDB model cited in `level-50-equipment-upgrades/transcripts/2026-11-27-speed-boots-value.md` | Published formula, not measured by us |
| Jump airtime | 0.642 s | `research/2026-11-24-viewport-and-input-observations.md` (jump repeat interval in one recording) | Prior estimate, **not validated** |
| Jump height | 60 px placeholder (`apexMeasured: false`) | none | **Unmeasured** |
| Rope climb speed | 100 px/s placeholder (`climbMeasured: false`) | none | **Unmeasured** |
| Jump stat effect | scales launch speed | assumption | **Unverified** |

## Discrepancy found
- The recording shows about **146 recorded px** of horizontal travel per jump.
- The model gives 150 px/s × 0.642 s ≈ **96 px**.
- Possible causes: recorded pixels are scaled relative to the game's own pixels, and the repeat interval includes ground time. Neither has been measured.
- Do not use either number as a confirmed game value until a calibrated measurement exists.

## Tests run (Linux, Node and headless Chromium)
- **`node tools/movement_lab_v3/test_physics.js`: 15/15 pass.**
  - Walk speed: 150.000 px/s.
  - Airtime: 0.650 s against 0.642 configured (within one 1/60 s step).
  - Jump height: 59.99 px.
  - Running-jump distance: 97.5 px.
  - Also covered: one-way platforms (land from above, pass from below), walking off an edge, rope climbing, level bounds, deterministic replay, and input handling (duplicate presses, unmatched releases, invalid actions, focus loss, two keys for one action).
- **One implementation error was found and fixed.** The first update rule lost height every step: the jump peaked at 56.9 px instead of 60. It was replaced with the exact constant-gravity update.
- **Browser check of `lab.html`:**
  - No page errors.
  - Holding right for 1 s moved 150 px.
  - A 5 ms double-click was flagged as chatter.
  - One page error was found and fixed: a helper was used before it was defined.

## Not done
- **Your 25 recordings** are private and not in this environment, so no comparison against them was run.
- **Calibrated jump height, rope speed and pixel scale** need a measurement on your PC.
- **Logitech hardware:** tests on your laptop not run. The browser sees events only; it cannot measure hardware latency or tell which device sent them.
