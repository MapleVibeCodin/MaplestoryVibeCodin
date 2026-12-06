# Phase 9 — reported offline recognition acceptance results
2026-12-06 UTC

Append-only sanitized supplement to Phase 8 (blob c5ac30ecd24b818d4cd2f7ec47c32018b7ad257f). Source: user-provided local Claude transcript, completed 04:11 Pacific. These results are reported, not independently executed or validated against local source. No new assignment or scope change.

## Reported functionality and results
- Offline saved recording/image import, review/status tables, stop/resume, persistent versioned SQLite, classified exports and SHA-256 manifest. No new live actions reported.
- 25 readable rows, five empty rows, five nominal held-out frames, two development frames. Exact price 24/25, quantity 24/25, availability 25/25, names 15/25 (10 abstentions), zero observed wrong values among eight verified and seven candidate records. Shop open/closed 12/12, empty 5/5. OCR-only comparison names 18/25, prices 13/25.
- Acceptance 16/17 (name accuracy fails 95% threshold); synthetic-only workflow 10/10, GUI 8/8, replay 11/11 and 14/14, validate 25/25, archive manifest 4479/4479, persistence/resume/schema/duplicate/corrupt-input/export-integrity tests reported passed.
- Final recorded run classified 17 distinct verified listings, ten candidates and 152 uncertain rows. Classifications are not independently established truth. The arbitrary price floor was removed; exports separated by status; repeated sightings no longer promote records.
- Reported offline processing about 40 seconds, acceptance about 87 seconds. Development duration 30m42s.

## Evidence and acceptance gaps
- Nominal held-out results are development-informed (spacing correction after test inspection, second set consulted, shipping glyph set subsequently expanded using held-out data). Evaluating a dev-only glyph dictionary does not undo all test-set influence. Require a genuinely untouched independently labelled test set for a frozen release. Sample is small and clustered by repeated names/shops. Zero observed mistakes in eight verified records is not proof of zero error.
- Name coverage failed. Shop grouping over-split four sellers into five records. Unknown categories/stats and unseen inventory not extracted. Recorded room operator-annotated, not independently verified. Earlier live observations unchanged and not evidence of current acceptance.
- GUI reportedly retains an older tour tab; separate bridge MVP-FM-01 issue 9 remains strictly saved-file offline NX name/price review, not live client control. Do not integrate, launch or extend live adapters as part of this review.
- Recommended offline release criteria: isolate a saved-file-only launch path; freeze recognition rules and catalogue before new evaluation; report exact name+price pair precision/coverage by distinct shop/item, abstentions, and review-required records; verify grouping with independent fixtures; retain provenance and export integrity. No new live collection, spending, trigger or worker assignment. No personal identifiers or raw artifacts published.
- User-local code, actual database, test JSON and launch behavior not independently inspected. Prototype not accepted on this report alone.

Pre-write branch HEAD: af78bfe6cf13efdc3f315080c27fe9523f4fd385.
