# InputCaptureLab local baseline and archival checkpoint — 2026-12-06 UTC

Scope: isolated reference-application QA and historical documentation. This is a user-supplied Claude execution-transcript summary, not independently executed Windows tests, a new bridge assignment, or evidence of live client compatibility. Public-safe record; raw local files, identifiers, screenshots, private exchanges and executable input implementations are intentionally not published.

## Prompt / outcome ledger

| Phase | Prompt objective (summary) | Reported result | Limitation |
|---|---|---|---|
| 1 | Modular Windows instrumentation and reference target validation | 25/25 checks passed; elapsed development 18m15s | Controlled target only; physical stop key and alternate input backends not tested |
| 2 | Multi-stage reference-app experiment and negative controls | 28/28 intended verdicts, 27/27 readable states correctly classified; six scenarios; original regression passed; 6m48s | Fixed expectations; initial-state failure invalidates subsequent evidence; limited reference image set |
| 3 | Verify a scheduled sequence of 20 fictional states | 20/20 states and 19 transitions; 39/39 observations match target log; nominal 10.53s; 7/7 negative controls; 5m09s development | Passive schedule, no input sent; identical screens cannot be distinguished on pixels alone |
| 4 | Integrate previously tested components in the bundled reference app | Three-state and twenty-state phases passed; 19/19 input-caused synthetic transitions; 39/39 observations agree with target log; nominal 13.43s; 8/8 negative controls; full suite 77.7s; 8m41s development | Reference target behavior defined by its own test design; no external target compatibility established |
| 5 | Freeze original, create verified local archive and independent V2 working copy; retain prompt/output history | Requested, not yet evidenced | File manifests, archive completeness, V2 isolation and successful launcher execution pending |

Phase 2 intended verdict distribution: 21 PASS, 3 wrong state, 2 missing response, 1 ambiguous, 1 precondition failure. Deliberately swapped reference labels were detected by comparison with the target log. Phase 3 negative controls: missing, duplicate, incorrect, ambiguous, stall, incorrect start, observation mismatch. Phase 4 added an uncaused-transition negative control. Each fault run retained only its verified prefix, as reported.

## Controlled measurements and reported fixes

Original test report: 1,451 captured frames at nominal 120 fps, 18 events, 12 timed holds. Maximum executor hold error 0.038 ms; maximum OS-observed keyboard hold error 0.056 ms; target-observed hold error 12.4 ms; camera translation error 0.09 px in controlled test; 18/18 changed-state detections. These are reported sample measurements, not hardware-to-display latency or a general reliability guarantee.

Reported corrected issues: capture thread attribute collision; memory growth from redundant frames; UTF-8 BOM loading; bias from independently moving objects; fractional frame-rate export; stale buffered truth records; premature capture before reference window reached intended size; incorrect classification of a spontaneous transition in first integrated run. Earlier failed integrated run reportedly retained. Regression after phase 4: original 25/25, multi-stage 28 intended verdicts, passive numbered suite nominal plus 7/7 negative controls. No independent execution or full source review performed by ChatGPT.

## Local evidence inventory (reported relative paths)

- README.md; runs/validation_report.json; runs/validation_report_before_numbered.json; runs/validation_report_before_workflow.json.
- runs/20261205_224438_state_demo/
- runs/20261205_225022_numbered_states/
- runs/20261205_225803_input_workflow/ (earlier failed control)
- runs/20261205_225942_input_workflow/ (reported successful integrated suite)
- runs/20261205_230142_state_demo/ and runs/20261205_230234_numbered_states/ (regression)
- Reported local modules include timing, capture, analysis, reporting, reference target, scenario, numbered and workflow. Actual files and hashes have not been independently retrieved.
- Local launcher modes reported: validate, demo, numbered, workflow. No external integration or live control instructions recorded here.

## Preservation and continuation

User requested complete local archive of original project, separate V2 working copy, SHA-256 manifest verification, isolated environment/output paths, baseline documentation and append-only verbatim prompt/output history stored locally. Migration and preservation are requests, not confirmed outcomes. Do not overwrite earlier runs or reports. Label missing history and keep private material local. Public repository receives sanitized summaries only under AGENTS.md privacy requirements; this is not a verbatim or full filesystem backup.

Current capability boundary: successful controlled input-driven reference-app experiment; actual Free Market traversal not validated or authorized by this evidence. Do not infer target identity or permission from window titles, disguise targets, bypass controls, redirect to live clients or automate transactions. Any future integration must remain within independently established permitted interfaces and current authorization. No extra synthetic benchmark needed solely to restate existing results.

Existing bridge and MVP-FM-01 issue #9 are separate; this checkpoint does not dispatch or alter assignments, modify runtime, overwrite history, trigger new issues or authorize additional spending. Related earlier repository records: 2026-12-05-w02-input-lab-v2-evidence.md, 2026-12-05-w02-synthetic-observation-reference-evidence.md, 2026-12-06-nx-mock-room-demo-evidence.md. The local Claude experiments above are distinct from those prior authored mock artifacts.

Repository branch checked before writing: claude/repository-recovery-suy093 at d21c343cf749321e6dc8b8dde0c2bef9dc56cc5e. Source: user-supplied local execution transcripts and archive request in current conversation. Verification limited to repository documentation and supplied text, not local Windows filesystem.
