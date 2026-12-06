# InputCaptureLab V2 — Phase 8 reported offline evaluation
2026-12-06 UTC

Append-only supplement to Phase 6–7 report (blob fb6b0b771d8dbd2e1bd77c42f43944e977113fa3). Source: user-supplied Claude transcript ending 02:13 Pacific. This is a sanitized summary of reported results, not independent execution or source verification. No new live testing or deployment authorized by this report.

## Offline recognition results

Phase 8 did not meet original coverage goals. No new live inputs were sent. One shop in a saved recording was reported observed; 69 of 91 sampled frames showed the shop open. Reported shop open/closed separation scores at least 0.997 versus at most 0.60 on these samples; no independent held-out performance evidence.

Six rows manually labelled from a single frame: item names 2/6 correct; displayed prices 3/6; quantity 2/6; availability 5/6. Reported 18 candidate sightings representing 11 distinct candidate listings, 315 uncertain rows, zero verified listings. Repeated matching readings are not independent ground truth. Persistent OCR misreads remain. The sample is small and not representative of general accuracy.

Reported conservative parser restrictions include a 1,000-meso minimum; this is a biased threshold, not a correctness test, and excludes legitimate low-price listings. Do not infer that rejecting low values proves remaining prices accurate. Preserve ambiguous and low-value observations for manual review. Output named verified_listings.csv actually contains candidate/uncertain rows, not verified listings: filename and reporting must reflect status to prevent downstream misinterpretation. Item categories, equipment stats and full inventory scrolling coverage were not extracted.

Reported outputs: shop_obs.sqlite3, eval_report.json, candidate/uncertain CSV and saved local frames. Raw evidence remains local. Elapsed time of full evaluation not measured. Regression claims: 11 saved-frame checks, 14 failure scenarios and original-project checksum check still pass. Not independently rerun.

## Earlier work, clarified by fuller transcript

Prior live trial reports 2 app-verified rooms out of 20, six visually checked rooms, no complete traversal. These are earlier reported results, not new Phase 8 achievements. Prior offline results reported 11/11 labelled frames, 14/14 failure replays, 3/3 GUI tests and 25/25 original validation checks. Reported archival checksum match for all 4,479 original files; not independently inspected. Local session resumed automatically after subscription reset, as reported in transcript.

## Scope and next eligible QA

Keep original and archive frozen. Offline saved-file evaluation only for the separate GitHub bridge MVP-FM-01 #9; no expansion of its scope or automatic worker dispatch. Prioritize accurate status labels, representative independently labelled fixtures, explicit uncertainty, non-destructive retention, and validation of local exports. No live collection, client control, transaction automation, bypass, sensitive publication, new costs, main writes or new trigger. No claim of completed scanner or full market coverage. No personal identifiers, raw records or executable code included.

Pre-write development branch HEAD: ff491425d51918c3c4174bb3f86ce7de8fa78edc.
