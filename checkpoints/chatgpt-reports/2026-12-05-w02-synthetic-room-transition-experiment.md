# W02 — synthetic 20-room transition experiment — 2026-12-05

Program MAPLE-WEEK-2026-12-05. Queued specification supplement, not a new assignment, trigger, implementation or test result. Preserve W01 as outstanding and W04-FM-LAB as next eligible assignment before W02.

## Objective
Learn movement, interaction, state validation, input/output and efficiency by implementing a fully isolated synthetic platform-game simulation with 20 fictional room identifiers. Scenario starts inside synthetic room 1, visits all twenty rooms and records twenty confirmed exits, finishing in a synthetic neutral state. This is a test of coverage and reproducibility, not a recreation of live Free Market geometry, controls or a live navigation plan. All geometry, physics constants, transitions and observation delays must be invented independently of the production client. No game-specific coordinate, portal layout, input timing or control mapping.

## Reuse prior work
Read applied-game-mechanics-learning-checkpoint (blob 37f08c7695dbaadcdf87f9ba88134bc7124c6069), daily-source-and-input-qa-addendum and FM market database foundation (blob e96646c00aa7b73c918d825f6b8188d59dc2ef06). Reuse the existing synthetic room identity and coverage conventions only if appropriate; review prior test evidence and avoid duplicate storage, replay or movement implementations. Historical recording/recognition research may inform generic data-quality lessons only; do not port live movement, navigation or control adapters.

## Public conceptual references (retrieved 2026-12-05)
- https://runescape.wiki/w/Game_square — community wiki describing discrete spatial representation and collision.
- https://runescape.wiki/w/Game_tick — community wiki describing discrete simulation time; do not reuse live timings.
- https://docs.godotengine.org/en/stable/tutorials/2d/2d_movement.html — official engine documentation for general 2D movement.
- https://docs.godotengine.org/en/stable/tutorials/physics/physics_introduction.html — general physics/collision concepts.
Sources establish conceptual comparisons, not the production MapleStory movement implementation. No source code copied, dependency installed or live test conducted.

## Requested artifact, when eligible
Extend W02's isolated standard-library mock/synthetic simulator (or reuse an existing equivalent) and its deterministic tests, with a documented one-command offline test entrypoint. Model abstract movement/collision and neutral/room states, synthetic observations, and a coverage ledger separate from the simulator's ground truth. Provide a human-readable event log and summary of distance, simulated elapsed time, observed coverage and error/recovery counts. Use fictional layout and internal simulator actions only. No executable interface to real games, accounts, screen capture, keyboard/mouse, network, OS input, shop navigation, purchase/sale, or provider scraping. Do not use observed production-client geometry, actual path sequences, controls, time constants or calibration. No live-game automation, evasion, deployment, secrets, paid services, new dependencies or permission changes.

## Acceptance criteria (planned, not yet run)
1. Nominal synthetic scenario starts with room 1 occupied, ends neutral with all twenty distinct rooms visited and exited, without treating initial occupancy as an entry action.
2. Duplicate, missing, delayed or out-of-order observations do not inflate confirmed coverage.
3. A failed synthetic transition never counts as a confirmed exit; bounded failure behavior terminates deterministically.
4. Collision and movement invariants hold in fictional geometry; repeated seeded scenarios yield identical results.
5. Partial completion reports exact verified coverage without fabricated success.
6. Report tests, seed, simulated units, environment, changed files, actual pass/fail, source commit and limits. No claim of production movement fidelity or live performance.

Keep W02 as one existing work item, not an additional concurrent assignment; dispatch only within existing one-outstanding, six-hour spacing, two-round, zero-cost, branch-only and weekly cutoff gates. No notification or wake created for this checkpoint. If the scope or worker is blocked, stop; never reroute blocked real-game automation through another agent.
