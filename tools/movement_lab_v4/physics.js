"use strict";
// Movement lab v4 — v3 physics calibrated with MEASURED values from one manual recording (2026-12-06).
// Original test level only. No game data, no game coordinates, no input to any other application.
// v3 (tools/movement_lab_v3/) is unchanged; this file is a dated replacement.
//
// Measured (MapleQA v2 session 20261205_210649; name-tag tracking + block-matched camera; see PROVENANCE.md):
//   walk speed        176 px/s   (3 holds: 174.9, 178.9, 174.8)            character's own Speed stat unknown
//   jump apex          78 px     (2 jumps: 77.9, 77.9)
//   jump airtime     0.565 s     (2 jumps: 0.569, 0.564; takeoff to landing)
//   climb speed        80 px/s   (1 climb, 1.4 s)
//   stop deceleration 700 px/s2  (derived: 176^2 / (2 x 22 px slide); settle 190-225 ms observed)
// Units are screen px at 1366x768. Resolution ~34 ms (29 fps). Few repetitions: provisional.
(function (root) {
  const STEP = 1 / 60;
  const MEASURED = { walkPxS: 176, apexPx: 78, airtimeS: 0.565, climbPxS: 80, stopDecel: 700 };

  function config(over = {}) {
    const c = Object.assign({ walkPxS: MEASURED.walkPxS, speedStat: null, jumpStat: 100,
      airtimeS: MEASURED.airtimeS, apexPx: MEASURED.apexPx, climbPxS: MEASURED.climbPxS,
      stopDecel: MEASURED.stopDecel }, over);
    if (c.speedStat !== null) c.walkPxS = 1.25 * (c.speedStat + 20);  // v3 published formula, optional
    if (!(c.airtimeS > 0 && c.apexPx > 0 && c.walkPxS >= 0 && c.climbPxS > 0 && c.stopDecel > 0)) throw new Error("invalid config");
    const s = c.jumpStat / 100;           // jump stat scales launch speed only (assumption, unverified)
    c.gravity = 8 * c.apexPx / (c.airtimeS ** 2);
    c.jumpV = (4 * c.apexPx / c.airtimeS) * s;
    return c;
  }

  // Original test level (same as v3): ground, three one-way platforms, one rope. Invented coordinates.
  function level() {
    return {
      width: 960, groundY: 0,
      platforms: [ { x1: 120, x2: 320, y: 55 }, { x1: 380, x2: 600, y: 110 }, { x1: 660, x2: 900, y: 55 } ],
      ropes: [ { x: 480, y1: 0, y2: 110 } ],
    };
  }

  function create(cfg = config(), lvl = level()) {
    const s = { x: 40, y: 0, vx: 0, vy: 0, ground: true, rope: null, t: 0, jumps: 0, landings: 0 };
    const held = new Map(); let jumpQueued = false;
    const log = { accepted: 0, duplicate: 0, unmatched: 0, invalid: 0 };
    const ACTIONS = ["left", "right", "up", "down", "jump"];

    function input(id, action, down) {
      if (!ACTIONS.includes(action)) { log.invalid++; return "invalid"; }
      if (down) {
        if (held.has(id)) { log.duplicate++; return "duplicate"; }
        held.set(id, action); if (action === "jump") jumpQueued = true;
      } else {
        if (!held.has(id)) { log.unmatched++; return "unmatched"; }
        held.delete(id);
      }
      log.accepted++; return "accepted";
    }
    function releaseAll() { held.clear(); jumpQueued = false; }
    const has = a => [...held.values()].includes(a);

    function supportAt(x, y) {
      if (y <= lvl.groundY) return lvl.groundY;
      for (const p of lvl.platforms) if (x >= p.x1 && x <= p.x2 && Math.abs(y - p.y) < 1e-6) return p.y;
      return null;
    }

    function step() {
      const dir = Number(has("right")) - Number(has("left"));
      if (s.rope) {
        const r = s.rope, v = (Number(has("up")) - Number(has("down"))) * cfg.climbPxS;
        s.y = Math.max(r.y1, Math.min(r.y2, s.y + v * STEP));
        if (jumpQueued && dir !== 0) { s.rope = null; s.vy = cfg.jumpV * 0.5; s.ground = false; s.vx = dir * cfg.walkPxS; }
        else if (s.y === r.y1 && has("down")) { s.rope = null; s.ground = true; }
        else if (s.y === r.y2 && has("up")) { s.rope = null; s.ground = true; }
        jumpQueued = false; s.t += STEP; return;
      }
      if (s.ground) {
        if (dir !== 0) s.vx = dir * cfg.walkPxS;     // start: immediate (start-up delay not separable from input latency)
        else {                                       // stop: constant deceleration (v4 change; v3 stopped instantly)
          const dv = cfg.stopDecel * STEP;
          s.vx = Math.abs(s.vx) <= dv ? 0 : s.vx - Math.sign(s.vx) * dv;
        }
        const r = lvl.ropes.find(r => Math.abs(r.x - s.x) <= 8 && ((has("up") && s.y < r.y2 && s.y >= r.y1) || (has("down") && s.y > r.y1 && s.y <= r.y2)));
        if (r) { s.rope = r; s.x = r.x; s.vx = 0; jumpQueued = false; s.t += STEP; return; }
        if (jumpQueued) { s.vy = cfg.jumpV; s.ground = false; s.jumps++; }
      }
      jumpQueued = false;
      const oldY = s.y;
      s.x = Math.max(0, Math.min(lvl.width, s.x + s.vx * STEP));
      if (s.x === 0 || s.x === lvl.width) s.vx = 0;
      if (!s.ground) {
        s.y += s.vy * STEP - 0.5 * cfg.gravity * STEP * STEP;
        s.vy -= cfg.gravity * STEP;
        if (s.vy <= 0) {
          const tops = [lvl.groundY, ...lvl.platforms.filter(p => s.x >= p.x1 && s.x <= p.x2).map(p => p.y)];
          const hit = tops.filter(y => oldY >= y && s.y <= y).sort((a, b) => b - a)[0];
          if (hit !== undefined) { s.y = hit; s.vy = 0; s.ground = true; s.landings++; }
        }
      } else if (supportAt(s.x, s.y) === null) {
        s.ground = false; s.vy = 0;
      }
      s.t += STEP;
    }
    return { state: s, input, releaseAll, step, log, cfg, lvl };
  }

  const api = { STEP, MEASURED, config, level, create };
  if (typeof module !== "undefined") module.exports = api; else root.MovementLab = api;
})(typeof window !== "undefined" ? window : globalThis);
