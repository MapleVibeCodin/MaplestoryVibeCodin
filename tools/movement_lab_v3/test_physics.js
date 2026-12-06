"use strict";
// Run: node tools/movement_lab_v3/test_physics.js
const L = require("./physics.js");
const results = [];
function test(name, fn) {
  try { const detail = fn(); results.push({ name, pass: true, detail }); }
  catch (e) { results.push({ name, pass: false, detail: e.message }); }
}
const ok = (c, m) => { if (!c) throw new Error(m); };
const run = (m, n) => { for (let i = 0; i < n; i++) m.step(); };
const near = (a, b, tol) => Math.abs(a - b) <= tol;

test("walk speed at Speed 100 is 150 px/s (1 s = 60 steps)", () => {
  const m = L.create(); m.input("k", "right", true); run(m, 60);
  ok(near(m.state.x - 40, 150, 1e-6), `moved ${m.state.x - 40}`); return `${(m.state.x - 40).toFixed(3)} px`;
});
test("walk speed formula across stats", () => {
  for (const [sp, want] of [[100, 150], [140, 200], [130, 187.5]]) ok(L.config({ speedStat: sp }).walkPxS === want, `speed ${sp}`);
  return "100->150, 130->187.5, 140->200";
});
test("airtime matches configured 0.642 s within one step", () => {
  const m = L.create(); m.input("j", "jump", true); let steps = 0;
  do { m.step(); steps++; } while (!m.state.ground && steps < 200);
  const t = steps * L.STEP; ok(near(t, 0.642, L.STEP), `airtime ${t}`); return `${t.toFixed(4)} s`;
});
test("apex height matches configured value within 1 px", () => {
  const m = L.create(); m.input("j", "jump", true); let top = 0;
  for (let i = 0; i < 60; i++) { m.step(); top = Math.max(top, m.state.y); }
  ok(near(top, 60, 1), `apex ${top}`); return `${top.toFixed(2)} px`;
});
test("running jump horizontal distance = walk speed x airtime", () => {
  const m = L.create(); m.input("r", "right", true); m.input("j", "jump", true);
  const x0 = m.state.x; let n = 0; do { m.step(); n++; } while (!m.state.ground && n < 200);
  const d = m.state.x - x0; ok(near(d, 150 * 0.642, 150 * L.STEP), `dist ${d}`); return `${d.toFixed(2)} px`;
});
test("one-way platform: lands from above", () => {
  const m = L.create(); m.state.x = 200; m.state.y = 80; m.state.ground = false; run(m, 60);
  ok(m.state.ground && m.state.y === 55, `y ${m.state.y}`); return "landed at 55";
});
test("one-way platform: passes through from below", () => {
  const m = L.create(L.config({ apexPx: 80 })); m.state.x = 200; m.input("j", "jump", true);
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
test("level bounds clamp position", () => {
  const m = L.create(); m.input("l", "left", true); run(m, 120); ok(m.state.x === 0, `x ${m.state.x}`); return "x=0";
});
test("deterministic replay", () => {
  const a = L.create(), b = L.create();
  for (const m of [a, b]) { m.input("r", "right", true); run(m, 13); m.input("j", "jump", true); run(m, 50); }
  ok(JSON.stringify(a.state) === JSON.stringify(b.state), "differs"); return "identical";
});
test("input: duplicate down, unmatched up, invalid action rejected", () => {
  const m = L.create();
  ok(m.input("a", "left", true) === "accepted" && m.input("a", "left", true) === "duplicate", "dup");
  ok(m.input("b", "left", false) === "unmatched" && m.input("c", "fly", true) === "invalid", "unmatched/invalid");
  return JSON.stringify(m.log);
});
test("input: focus loss releases held keys", () => {
  const m = L.create(); m.input("a", "right", true); m.releaseAll(); run(m, 30);
  ok(m.state.x === 40, `x ${m.state.x}`); return "no drift after release";
});
test("input: two keys for one action release independently", () => {
  const m = L.create(); m.input("k1", "right", true); m.input("k2", "right", true); m.input("k1", "right", false); run(m, 60);
  ok(near(m.state.x - 40, 150, 1e-6), "stopped early"); return "still moving on second key";
});
test("jump stat scales launch speed", () => {
  ok(L.config({ jumpStat: 120 }).jumpV > L.config().jumpV, "no scaling"); return "120% > 100%";
});

const failed = results.filter(r => !r.pass);
for (const r of results) console.log(`${r.pass ? "PASS" : "FAIL"}  ${r.name}  (${r.detail})`);
console.log(`${results.length - failed.length}/${results.length} passed`);
process.exit(failed.length ? 1 : 0);
