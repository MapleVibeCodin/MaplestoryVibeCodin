# Applied game mechanics and software engineering learning checkpoint — 2026-12-05

Program: MAPLE-WEEK-2026-12-05. Documentation-only continuity supplement; no new assignment or execution trigger.

## Objective
Use MapleStory-style mechanics and manually observed gameplay as a practical computer science learning medium. Prioritize understanding, experimentation, measurement, trial and error, reproducibility and efficiency rather than virtual-currency profit. Study movement, interaction, input/output, automation concepts, AI applications, vision, data engineering and software development. This is a sanitized technical summary, not a verbatim conversation archive; private dialogue is not published in this public repository.

## Reuse before creating anything
- Read [AGENTS.md](../../AGENTS.md), [LATEST.md](../LATEST.md), [full recovery protocol](../2026-11-29-full-repository-resume.md), [cash overlay handoff](../../cash-overlay-v1/NEXT_CHAT_HANDOFF.md), and [v2.7 launcher handoff](../2026-12-01-v27-installed-launcher-new-chat-handoff.md).
- [FM database foundation](2026-12-05-fm-market-database-foundation.md), verified source report blob e96646c00aa7b73c918d825f6b8188d59dc2ef06. Existing offline SQLite reference: tools/fm_market_lab_20261205.py, blob 97d00c63ddceeca5025721943eeb177d838ce38d. Historical report records ten executed synthetic tests; this turn did not rerun them. It is in-memory, not a deployed or live collector.
- Reuse existing [weekly program](2026-12-05-seven-day-autonomous-research-program.md), [FM priority](2026-12-05-fm-nx-priority-addendum.md), [input QA](2026-12-05-daily-source-and-input-qa-addendum.md), [regular GMS research](2026-12-05-regular-gms-research-addendum.md), [agent coordination](2026-12-05-ai-agent-coordination-research-addendum.md), and [guide implementation evidence](2026-12-05-guide-implementation-evidence.md).
- Existing scanner research, replay tests, OCR studies and cash overlay history are indexed in AGENTS.md. Do not treat legacy live tooling as approved scope for the weekly program. Do not duplicate existing source archives or experiments. Check actual code, blob and prior evidence before deciding a task is new.

## Learning laboratories (mapped to existing work IDs)
| Laboratory | Work ID | Practical exercise and acceptance evidence |
|---|---|---|
| Movement and physics | W02 | Isolated generic platform simulator: deterministic coordinates, gravity, collisions, jump and movement transitions; seeded fixtures and repeatable trajectory assertions. |
| Input/output and interaction | W02 | Mock-app event logs: focus transitions, missing/duplicate observations, timestamps and pointer-coordinate discrepancies; no OS/client input adapter. |
| Visual recognition | W03 | Offline analysis of permitted manual recordings or synthetic images: confidence, labelled holdout samples, missing/ambiguous observations and measured errors. |
| FM and NX | W01, W04-FM-LAB | Start with synthetic CH1 FM1–20 coverage; exact item variants, persistent SQLite restart, idempotent imports, stale/partial coverage, ambiguous disappearance versus observed sold-out, aggregate historical analysis and simulated 1M-meso portfolios. Expand to the existing room structure only after evidence. |
| AI and automation | W02, W03 | State machines, decision policies and deterministic error recovery inside isolated synthetic state; compare outcomes and costs, never connect a live client. |
| Calculators | W05 | Offline equipment/training calculations with assumptions and verified fixtures. |
| Engineering | W06–W08 | Provenance, regression testing, Claude/ChatGPT review, limitations and final evidence package. |

## Experimental method
Observe -> hypothesis -> minimal isolated experiment -> record inputs and expected outputs -> measure -> analyze failures -> revise -> regression test -> archive. Each experiment should have a unique work ID, source commit/blob, objective, known baseline, permitted inputs, deterministic fixtures, exact test command and environment, actual pass/fail counts, metrics with units, known limitations and next bounded step. Compare against the existing ledger before running; reuse unchanged evidence, label claims versus independent verification. Record failed experiments as well as successful ones. No invented completion percentages. A design or guide is not implementation; a test claim is not an independent rerun.

## Current status and limits
W01 issue #7 remains the existing outstanding assignment per coordinator ledger; W04-FM-LAB is next subject to verified completion/blocks and dispatch gates. This checkpoint does not acknowledge Claude receipt, review a new handoff, create an issue or authorize a new trigger. Preserve hourly status, single outstanding assignment, six-hour dispatch spacing, two-round cap, Dec 12 cutoff, append-only history and $0 additional spending. No new subagents. No main writes, merges, force-push, secret access, permission changes, private publication, deployment, untrusted repository code execution, unauthorized live-game automation, evasion, packet/client manipulation, actionable unattended deal scanner, automated transactions or restricted collection. Use only synthetic/offline experiments, passive permitted recordings and explicitly permitted data; separate authorization is required for production testing or provider collection. No blocked work may be retried through alternate tools or delegation.

This turn created documentation only; no tests, new live data, code implementation or full repository re-audit. Prior handoff and research references remain intact.
