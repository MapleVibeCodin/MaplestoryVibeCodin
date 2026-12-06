# Phase 10 — reported integrated offline acceptance
2026-12-06 UTC

Append-only sanitized supplement to Phase 9 (blob f9b8ea6c02f47cc4f0f3875a4f004538909ceb17). Source: user-supplied Claude local transcript. No independent source inspection or execution; no new assignment or authorization.

## Reported results
- Offline-only GUI launch added, with saved-file recognition, review, history/export and isolated synthetic test. No live input reported.
- Three clean synthetic runs each completed 20/20 fictional rooms, 52/52 shops and 291/291 expected inventory rows (290 verified-classified, one candidate). Zero reported missing, wrong, duplicate or falsely completed records. Integrated suite 18/18. Four injected faults each left only the affected room incomplete. Synthetic reader receives fictional world text; this demonstrates workflow accounting, not OCR or live coverage.
- Final leave-one-shop-out results on 134 labelled rows from four shops in one recording: names 102/134 (76.1%, 32 abstentions); prices 127/134 (94.8%); quantity 127/134 (94.8%); availability 134/134; exact name+price 99/134 (73.9%). Zero wrong values reported among 44 verified and 38 candidate classifications, combined coverage 82/134 (61.2%). Three 95% recognition targets missed; acceptance 16/19.
- Initial untouched 46-row set exposed 41% name and 52% price accuracy on earlier code. Later initial 53-row set reported 83% names and 100% prices, with repeated names across splits. Final rules tuned using all labelled examples; no independent untouched set remains. Small clustered sample, not a population accuracy estimate.
- Shop grouping now reports four records for four sellers in the existing recording; no generalization evidence. Final recording run: 21 distinct verified-classified listings, 13 candidates; 188 verified, 117 candidate, 96 uncertain observations.
- Schema v2 migration, restart, duplicate import, synthetic interruption at 15/50/85%, resume, export tamper and corrupt-input checks reported passed. GUI 9/9; replay 11/11 and 14/14; original validate 25/25 on retry after first timing failure (23.8 ms vs 17 ms threshold). Both archived originals reportedly match 4479/4479 files. First timing failure remains part of evidence, not erased by retry.
- New synthworld.py and integrated.py; updates to offline recognition, store, pipeline, UI, tests and documentation reported. No raw data or source implementation uploaded.

## Remaining acceptance gaps
- Names need 26 additional correct rows and prices/quantity one each to reach 95% on this sample, but tuning to these rows cannot provide independent acceptance.
- Unknown/truncated text, unavailable/obscured rows, unseen inventory, categories and stats remain limited. Shop grouping correction needs novel cases. Zero observed wrong results is not a zero-error guarantee.
- Obtain genuinely new permitted saved-file fixtures with independently reviewed labels before claiming general accuracy; freeze rules before evaluation and report pair precision, abstention, coverage and uncertainty separately. Keep existing tests as development regressions. Confirm migration and offline-only launch with actual local evidence.
- Prior live coverage unchanged; no live traversal or collection performed in this phase. Separate GitHub MVP-FM-01 issue 9 scope remains offline NX name/price from saved files; no automatic dispatch or scope expansion.
- No live adapters, game input, transactions, bypass, additional spending, private publication, main writes or new triggers. User-local artifacts and tests not independently inspected. Overall acceptance remains incomplete.

Pre-write authorized branch HEAD: 3c70ee73ba5f59876c291c7e13780a485ad3c663.
