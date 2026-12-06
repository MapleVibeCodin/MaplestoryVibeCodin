"use strict";
// Movement lab v3 — deterministic physics for an ORIGINAL test level.
// No game data, no game coordinates, no input to any other application.
//
// Reference values (see PROVENANCE.md):
//   walk speed  = 1.25 * (speed + 20) px/s   (MeowDB published model; 150 px/s at Speed 100)
//   jump cycle  = 0.642 s                    (prior estimate from one recording; NOT validated)
//   jump apex   = UNMEASURED                 (setting; default is a labeled placeholder)
(function (root) {
  const STEP = 1 / 60;

  function config(over = {}) {
    const c = Object.assign({ speedStat: 100, jumpStat: 100, airtimeS: 0.642, apexPx: 60, apexMeasured: false,
      climbPxS: 100, climbMeasured: false }, over);
    if (!(c.airtimeS > 0 && c.apexPx > 0 && c.speedStat >= 0)) throw new Error("invalid config");
    c.walkPxS = 1.25 * (c.speedStat + 20);
    const s = c.jumpStat / 100;           // jump stat scales launch speed only (assumption, labeled)
    const g = 8 * c.apexPx / (c.airtimeS ** 2);
    c.gravity = g;
    c.jumpV = (4 * c.apexPx / c.airtimeS) * s;
    return c;
  }

  // Original test level: ground, three one-way platforms, one rope. Invented coordinates.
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
        s.vx = dir * cfg.walkPxS;
        const r = lvl.ropes.find(r => Math.abs(r.x - s.x) <= 8 && ((has("up") && s.y < r.y2 && s.y >= r.y1) || (has("down") && s.y > r.y1 && s.y <= r.y2)));
        if (r) { s.rope = r; s.x = r.x; s.vx = 0; jumpQueued = false; s.t += STEP; return; }
        if (jumpQueued) { s.vy = cfg.jumpV; s.ground = false; s.jumps++; }
        else if (has("down") && s.y > lvl.groundY && jumpQueued) { /* drop-through not modeled */ }
      }
      jumpQueued = false;
      const oldY = s.y;
      s.x = Math.max(0, Math.min(lvl.width, s.x + s.vx * STEP));
      if (!s.ground) {
        // exact constant-gravity update (no per-step energy loss)
        s.y += s.vy * STEP - 0.5 * cfg.gravity * STEP * STEP;
        s.vy -= cfg.gravity * STEP;
        // one-way landing: only when crossing a platform top while falling
        if (s.vy <= 0) {
          const tops = [lvl.groundY, ...lvl.platforms.filter(p => s.x >= p.x1 && s.x <= p.x2).map(p => p.y)];
          const hit = tops.filter(y => oldY >= y && s.y <= y).sort((a, b) => b - a)[0];
          if (hit !== undefined) { s.y = hit; s.vy = 0; s.ground = true; s.landings++; }
        }
      } else if (supportAt(s.x, s.y) === null) {
        s.ground = false; s.vy = 0;       // walked off a platform edge
      }
      s.t += STEP;
    }
    return { state: s, input, releaseAll, step, log, cfg, lvl };
  }

  const api = { STEP, config, level, create };
  if (typeof module !== "undefined") module.exports = api; else root.MovementLab = api;
})(typeof window !== "undefined" ? window : globalThis);
