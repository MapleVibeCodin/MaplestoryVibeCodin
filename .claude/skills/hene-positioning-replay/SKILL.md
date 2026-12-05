---
name: hene-positioning-replay
description: Score new HeneFM alert-screenshot filename exports against the frozen channel/room positioning models, scanner-count research and dense-feed tracking (market-data/). Use when the user supplies a new Downloads filename export or asks about predicting the next deal's channel/FM room or the number of scanners.
---

# HeneFM positioning research — frozen prospective replay

Defining records: `market-data/2026-11-27-scanner-research-LATEST.md` (append-only index; many "latest" sections — the last one wins), `market-data/2026-11-27-prediction-upgrade-complete.md` (current decision: keep reactive live, no automatic switching), `market-data/2026-11-27-frozen-prospective-protocol.md`, `market-data/2026-11-27-dense-feed-new-chat-handoff.md`, `market-data/raw/2026-11-27/README.md` (raw export rules).

## Rules
- Raw exports are byte-exact originals: save new ones under `market-data/raw/<date>/` with blob SHA in the README manifest; never edit originals. They contain seller names — the user authorized committing them; still never add account identifiers or credentials.
- Filename times are local download/export times (+08:00), not verified alert times.
- Do not edit pinned files (`method02-hawkes.cjs`, `method04-density-challenger.cjs`, the 131959 reference export) — the evaluator checks their blob SHA1s.
- Scanner count is **not identified** (6.58–7.53 worker-equivalents; 9 only a conditional lower bound; 11 a challenger). Do not restart forecasting as a substitute for evidence.

## Run
```bash
node market-data/models/2026-11-27-frozen-prospective-replay.cjs "<new export.txt>"
```
The new export must preserve the 2,558-line prefix and only add strictly later sorted timestamps after 21:19:37.057. Other models: `node market-data/models/<model>.cjs EXPORT.txt [PRIOR.json]` (see the market-data inventory in PROJECT_INDEX.md). Results → `market-data/results/<date>-<topic>.json` + a dated md note → `maple-checkpoint`.

The export itself is produced on Windows (PowerShell listing Downloads `*.png` matching `CH\d+-FM\d+`; command in the LATEST index lines 19–23).
