# InputCaptureLab V2 — reported archive manifest and regression evidence
2026-12-06 UTC (Dec 5, 11:28 PM Pacific)

Append-only supplement to the local baseline checkpoint (blob d294a755c712a099942774c10e698b1ed694127f) and migration follow-up (blob c65b4f095f892c9e5ecaa11951abe76995a1b6d2). The fuller user-supplied Claude transcript resolves the missing migration details in the earlier partial excerpt. All Windows test and file verification results below are Claude-reported, not independently rerun by ChatGPT.

## Preservation and migration
- Original: 4,479 files; 543,349,319 bytes (reported 543.3 MB).
- Archive: 4,483 files, 544.0 MB including four archival metadata files. Nested original copy includes all original files and environment.
- V2: 4,879 files, 649.1 MB, including newly recreated environment of 220.5 MB.
- Original vs archive manifest: 4,479/4,479 matched, zero missing, mismatched or unexpected.
- V2 initial project copy, excluding old environment: 996/996 matched.
- Original and archive original-copy payload after all V2 tests: both 4,479/4,479 matched.
- Manifest digest supplied only in abbreviated form (2F6F7931…7388B2); full digest and manifest bytes not independently available.
- Archive root records MANIFEST-original.sha256, manifest_tool.py, requirements.lock.txt, DEVELOPMENT_HISTORY.md. V2 additionally contains MIGRATION.md and local historical documentation.
- Claude reports independent interpreter/package environment recreated from lock, README path corrected, V2-only run outputs. Reported environment versions are in the local lock; no installation or dependency changes performed by ChatGPT.
- V2 validation rewrote its current report and truth log; pre-migration report retained as runs/validation_report_pre_migration.json. The original and archive copies preserve prior contents. The blanket statement that nothing was overwritten must be interpreted with this exception.
- Two interrupted suites already documented in the previous follow-up remain historical partial runs, not successful full suites.

## V2 regression table (reported)
| Mode | Outcome | Duration |
|---|---|---:|
| validate | 25/25 checks | 30 s |
| demo | 28 intended verdicts; zero disagreements with reference truth log; negative control passed | 52 s |
| numbered | 20/20 states; 19 transitions; 7/7 negative controls | 61 s |
| workflow | Three-state and twenty-state reference experiments successful; 8/8 negative controls | 76 s |
| GUI | Opened, closed, exit 0 | Not reported |

All four suite outputs reportedly located under V2 runs. Total migration development 8m14s. During migration the launcher smoke test may have been initiated from original working directory, but subsequent original manifest comparison reportedly matched. Do not infer GUI module provenance from the smoke test alone. A verifier allow-list prefix typo was corrected; final differences were reported accounted for.

## Continuity status
Frozen original and archive; V2 only for future permitted development. Do not write to original/archive. Preserve run directories and append evidence. Local DEVELOPMENT_HISTORY.md reportedly includes phases and reproduction commands; a complete verbatim prompt/output history and its index are not demonstrated by this transcript. Raw private transcript, local paths, source implementations and recordings remain local. This checkpoint documents reference-app research only, not external client compatibility, production movement or service-control bypass. No new work assignment, bridge issue, main write, permission change or extra spending.

Pre-write authorized branch HEAD: a904da910033e4b32ef219910fe70e687f5ef4ac.
