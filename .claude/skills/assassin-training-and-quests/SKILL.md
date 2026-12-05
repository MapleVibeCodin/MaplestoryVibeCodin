---
name: assassin-training-and-quests
description: Assassin / Night Lord leveling, map selection, damage and one-/two-cast kill thresholds (Lucky Seven), quest EV routes (own and friends), Echopus and spawn-starvation farming models, level-by-level training records. Use for "where should I train", quest planning, damage math, or 500k-drop map screens.
---

# Assassin training, quests and map selection

Defining records: `checkpoints/2026-12-01-spawn-starvation-required-farming-model.md`, `checkpoints/2026-12-01-mcwo-one-cast-targets.md`, `-mcwo-guaranteed-two-cast-targets.md`, `-actual-gear-lucky-seven-recalculation.md`, `-lucky-seven-mokbi-budget.md`, `-monkey-swamp-ii-iii-assassin-comparison.md`, Echopus files (`2026-12-01-echopus-*`, `-faded-canopy-*`, `-octopus-map-locations.md`), `2026-12-01-*500k*` drop screens, quest files `2026-12-03-own-*`, `-second-friend-quest-ev-refresh.md`, `-assassin-bandit-shared-quest-route.md`, `2026-12-03-MASTER-TRANSITION-QUEST-PARTY-AND-NX.md` (quest EV formula), `cash-overlay-v1/research/` map models (Forgotten Hollow local spawn model, MeowDB/MCWO cross-checks), `research/2026-11-28-*` (liquid meso, MCWO level 20–50 data).

## Rules
- Character facts change: confirm current level, LUK, claw/stars, crit (11% vs 12% discrepancy unresolved) from the newest record or ask once.
- Map ranking = conditional model (MeowDB spawn/EXP, assumed damage/hit rates, spawn cap, players) — label as estimate; measured sessions (farming register) outrank models. Spawn-starvation model is mandatory.
- Quest EV: reward value (EXP + mesos + item at HeneFM/secondary price, labelled) per minute including travel; shared-quest routing with friends noted separately.
- Sources: MeowDB, MCWO (archived `research/2026-11-28-mcwo-level-20-50/data.json`; live API was inaccessible), Kerning.gg, ClassicRank, Reddit (cite). Classic World mechanics may differ from GMS references — say so.

## Procedure
Reuse prior per-map tables → compute with a saved script → recommend top candidates with measured vs modeled columns → propose a 15–20 min recorded test (scanner v2.6/v2.7) → analyze with `farming-session-report` → `maple-checkpoint`.
