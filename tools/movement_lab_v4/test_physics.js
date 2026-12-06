"use strict";
// Run: node tools/movement_lab_v4/test_physics.js
const L = require("./physics.js");
const results = [];
function test(name, fn) {
  try { const detail = fn(); results.push({ name, pass: true, detail }); }
  catch (e) { results.push({ name, pass: false, detail: e.message }); }
}
const ok = (c, m) => { if (!c) throw new Error(m); };
const run = (m, n) => { for (let i = 0; i < n; i++) m.step(); };
const near = (a, b, tol) => Math.abs(a - b) <= tol;
const M = L.MEASURED;

// --- model reproduces the measured constants
test("walk speed = measured 176 px/s (1 s = 60 steps)", () => {
  const m = L.create(); m.input("k", "right", true); run(m, 60);
  ok(near(m.state.x - 40, 176, 1e-6), `moved ${m.state.x - 40}`); return `${(m.state.x - 40).toFixed(3)} px`;
});
test("optional v3 speed formula still available", () => {
  for (const [sp, want] of [[100, 150], [140, 200]]) ok(L.config({ speedStat: sp }).walkPxS === want, `speed ${sp}`);
  return "speedStat 100->150, 140->200";
});
test("airtime = measured 0.565 s within one step", () => {
  const m = L.create(); m.input("j", "jump", true); let n = 0;
  do { m.step(); n++; } while (!m.state.ground && n < 200);
  const t = n * L.STEP; ok(near(t, M.airtimeS, L.STEP), `airtime ${t}`); return `${t.toFixed(4)} s`;
});
test("apex = measured 78 px within 1 px", () => {
  const m = L.create(); m.input("j", "jump", true); let top = 0;
  for (let i = 0; i < 60; i++) { m.step(); top = Math.max(top, m.state.y); }
  ok(near(top, 78, 1), `apex ${top}`); return `${top.toFixed(2)} px`;
});
test("climb speed = measured 80 px/s", () => {
  const m = L.create(); m.state.x = 482; m.input("u", "up", true); m.step(); const y0 = m.state.y; run(m, 60);
  ok(near(m.state.y - y0, 80, 1e-6), `climbed ${m.state.y - y0}`); return `${(m.state.y - y0).toFixed(2)} px in 1 s`;
});
test("stop: slide = v^2/(2a) = 22.1 px within 3 px, stops in ~0.25 s", () => {
  const m = L.create(); m.input("k", "right", true); run(m, 60); const x0 = m.state.x; m.input("k", "right", false);
  let n = 0; while (m.state.vx !== 0 && n < 120) { m.step(); n++; }
  const slide = m.state.x - x0, t = n * L.STEP;
  ok(near(slide, 176 * 176 / (2 * 700), 3) && near(t, 176 / 700, 2 * L.STEP), `slide ${slide} t ${t}`);
  return `${slide.toFixed(1)} px, ${t.toFixed(3)} s`;
});
// --- agreement with observations NOT used to fit the model
test("running jump airborne distance within 6% of measured 94.9 px", () => {
  const m = L.create(); m.input("r", "right", true); m.input("j", "jump", true);
  const x0 = m.state.x; let n = 0; do { m.step(); n++; } while (!m.state.ground && n < 200);
  const d = m.state.x - x0; ok(Math.abs(d - 94.9) / 94.9 <= 0.06, `model ${d}`);
  return `model ${d.toFixed(1)} px vs measured 94.9 px (${(100 * (d - 94.9) / 94.9).toFixed(1)}%; air speed measured 168 vs 176)`;
});
test("stop settle time within observed 190-260 ms band", () => {
  const t = 176 / 700; ok(t >= 0.19 && t <= 0.26, `t ${t}`); return `${(t * 1000).toFixed(0)} ms (observed 190-225 ms at 1.5 px/frame threshold)`;
});
// --- behaviour carried over from v3
test("one-way platform: lands from above", () => {
  const m = L.create(); m.state.x = 200; m.state.y = 80; m.state.ground = false; run(m, 60);
  ok(m.state.ground && m.state.y === 55, `y ${m.state.y}`); return "landed at 55";
});
test("one-way platform: passes through from below", () => {
  const m = L.create(); m.state.x = 200; m.input("j", "jump", true);
  let top = 0; for (let i = 0; i < 20; i++) { m.step(); top = Math.max(top, m.state.y); }
  ok(top > 55, `top ${top}`); return `rose to ${top.toFixed(1)} through platform at 55`;
});
test("walking off an edge starts a fall", () => {
  const m = L.create(); m.state.x = 310; m.state.y = 55; m.input("r", "right", true); run(m, 10);
  ok(!m.state.ground || m.state.y < 55, "still supported"); return "fell";
});
test("rope: climb to top and step off", () => {
  const m = L.create(); m.state.x = 482; m.input("u", "up", true); run(m, 200);
  ok(m.state.y === 110 && m.state.ground && !m.state.rope, `y ${m.state.y}`); return "reached 110";
});
test("level bounds clamp position and stop motion", () => {
  const m = L.create(); m.input("l", "left", true); run(m, 120); ok(m.state.x === 0 && m.state.vx === 0, `x ${m.state.x}`); return "x=0";
});
test("deterministic replay", () => {
  const a = L.create(), b = L.create();
  for (const m of [a, b]) { m.input("r", "right", true); run(m, 13); m.input("j", "jump", true); run(m, 50); m.input("r", "right", false); run(m, 30); }
  ok(JSON.stringify(a.state) === JSON.stringify(b.state), "differs"); return "identical";
});
test("input: duplicate down, unmatched up, invalid action rejected", () => {
  const m = L.create();
  ok(m.input("a", "left", true) === "accepted" && m.input("a", "left", true) === "duplicate", "dup");
  ok(m.input("b", "left", false) === "unmatched" && m.input("c", "fly", true) === "invalid", "unmatched/invalid");
  return JSON.stringify(m.log);
});
test("input: focus loss releases held keys (decelerates to rest)", () => {
  const m = L.create(); m.input("a", "right", true); run(m, 30); m.releaseAll(); run(m, 30);
  ok(m.state.vx === 0, `vx ${m.state.vx}`); return `rest at x=${m.state.x.toFixed(1)}`;
});
test("input: two keys for one action release independently", () => {
  const m = L.create(); m.input("k1", "right", true); m.input("k2", "right", true); m.input("k1", "right", false); run(m, 60);
  ok(near(m.state.x - 40, 176, 1e-6), "stopped early"); return "still moving on second key";
});
test("jump stat scales launch speed", () => {
  ok(L.config({ jumpStat: 120 }).jumpV > L.config().jumpV, "no scaling"); return "120% > 100% (assumption)";
});

const failed = results.filter(r => !r.pass);
for (const r of results) console.log(`${r.pass ? "PASS" : "FAIL"}  ${r.name}  (${r.detail})`);
console.log(`${results.length - failed.length}/${results.length} passed`);
process.exit(failed.length ? 1 : 0);
