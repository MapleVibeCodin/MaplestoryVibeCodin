# Maple Research Scanner v2.6 — ETC loot reconciliation

## User request (verbatim)

Update to make sure this never happens again. Have a failsafe or find a different method of coding and look up reddit and runescape bottong to help you. Look up specific reddit threads

## Observed failure and cause

- Tomb I's secondary notification export accepted 0 of 2,604 rows for the party archive and 0 of 659 for solo. The independently sealed journal and the retained party ETC inventory still contained loot. The old species report selected the secondary reader solely on file existence and skipped the primary pickup journal.
- The post-reset Perilous Descent II archive had no accepted ETC receipts, but its before-and-after ETC images contained 941 mesos of priced gains. The old report retained these pixels and never read stack deltas from them. Compact capture also treated scrolling within an ETC tab as the same view.
- The short Forgotten Entrance I run retained two readable raw receipts whose text failed the old general OCR consensus. A missing secondary result therefore meant unobserved loot, never proof of zero.
- The exact cause of every missing delivery or unreadable live row remains unverified. The changes remove the demonstrated single-reader dependence and cover archived stage failures.

## Permanent safeguards

1. Read the sealed upstream journal regardless of the presence or outcome of the secondary notification reader. For each item, prefer the sealed secondary receipt count when available, use primary receipts if absent, and use timestamp-bracketed unassigned receipts for expected items on cataloged maps. Keep source counts exposed and reject incompatible species on these maps. Readers may see the same item, so never add both receipt totals. A healed inventory interval replaces overlapping receipts and can add receipts strictly outside that interval. Existing native one-pixel count shapes are read separately from high-confidence alpha-derived sprite samples. Match the same inventory slot and unchanged nearby sprites at the same scroll position or by a stable trailing row. Unknown price, absent visible stack count, duplicate icon, unsupported inventory geometry, broken seals and missing endpoints remain explicit. Inventory gains are net stock changes, not total pickups or biological monster kills.
2. Give unparsed but receipt-like sealed crops a bounded second route using nearest-neighbor enlargement and three brightness thresholds. At least two valid attempts must agree on the exact priced name and positive count, with an Etc marker corroborating the same event. Reject conflicting earlier parses. This replays saved pixels and leaves original notification results untouched.
3. Save lossless ETC views on scroll-thumb changes and on the existing cadence. Prompt early, and on close flag a missing or stale opening/closing ETC pair. Preserve the option to export the evidence available. If the secondary notification worker is still busy on close, export the stable journal, raw receipt crops and inventory while excluding only the in-flight result file from that ZIP. Preserve it locally.
4. Export `loot_reconciliation.json` and `ETC_LOOT_SUMMARY.txt`. The usual session summary puts EXP/hr, wallet mesos/hr and wallet plus observed NPC sell-back/hr first whenever the channels can be reconciled. The known-loot subtotal applies to the matching wallet period. A short or missing wallet pair can still report receipts with no matched hourly total. No potion costs or Free Market estimates. Default minimum wallet period 60 seconds. The 16 native ETC visual signatures cover the failure fixtures, not all game items or UI scales. A load failure in the inventory reader does not stop receipt reporting.

## RuneScape references and implementation decisions

- [r/RunescapeBotting thread 1che7xh](https://www.reddit.com/r/RunescapeBotting/comments/1che7xh/) describes OS-Bot-COLOR missing a sprite when the stack overlay covers its pixels. The relevant idea is to mask the amount area when identifying an item.
- [r/RunescapeBotting thread 1mhrnmr](https://www.reddit.com/r/RunescapeBotting/comments/1mhrnmr/) discusses screenshot-only color and font-template matching. Reviewed actual [ChromaScape masked template matcher](https://github.com/StaticSweep/ChromaScape/blob/5ea3b995f5d13e19c592a6399973fe7dadb5e656/src/main/java/com/chromascape/utils/core/screen/topology/TemplateMatching.java) and [glyph matching](https://github.com/StaticSweep/ChromaScape/blob/5ea3b995f5d13e19c592a6399973fe7dadb5e656/src/main/java/com/chromascape/utils/domain/ocr/Ocr.java). The Maple implementation independently uses fixed slot geometry and separate item/count masks.
- [r/RunescapeBotting thread 16ccobm](https://www.reddit.com/r/RunescapeBotting/comments/16ccobm/) describes clipping screenshots to the relevant UI area and pairing OpenCV with Tesseract. The alternate decoder is limited to preserved receipt strips and ETC crops. Indexed thread text was available. Direct Reddit page opens were unavailable.
- Color samples use opaque regions of [OSMS Data Explorer item references](https://github.com/ohmi69/osms_datamine_dashboard/tree/c4d8275c7acb4cc4e5c93e084a775e341364ee3c/data/current/images/items). No full sprite files, private screenshots, capture balances or raw player data added to GitHub. Price sources are listed in the [original retrospective review](../research/2026-11-29-retrospective-npc-loot-recovery.md), plus [Squishy Liquid](https://meowdb.com/msclassic/item-db/353) and [Cold Eye Tail](https://meowdb.com/msclassic/item-db/381).

## Regression evidence

| Archived fixture | Known NPC mesos from automated replay | Independent evidence |
|---|---:|---|
| Tomb I party, 110554 | 7827 | Inventory gains plus disjoint journal receipts |
| Tomb I solo, 112216 | 2812 | Primary journal including bracketed map receipts |
| Perilous Descent II post-reset, 223140 | 941 | Net ETC glyph and sprite changes with zero accepted receipts |
| Forgotten Entrance I short, 230711 | 44 | Two raw receipts recovered by alternate OCR |
| Hot Sand, 060850 | 1931 | Matched in-archive stack changes plus a later Claw receipt. The standalone ending screenshot was supplied separately and is not in this ZIP. The earlier screenshot-assisted 9633 subtotal remains the full observed benchmark. |
| Dangerous Croko I, 035211 | 2425 | Preserves the 29 agreed Ligator Skin receipts over a conflicting primary tally of 70, plus the other verified drop values |
| Monkey Forest II, 042834 | 634 | Existing matched wallet subtotal preserved |

Exact gift stack correction for earlier audit: Perilous Pumpkin Piece increased from 977 to 992. The 15-unit delta and meso rates are identical to the prior report.

97 Python regression tests passed using Windows Python 3.14 and OpenCV 5.1.0. Core modules compiled and the PowerShell installer parsed. Replayed 29 local ZIP exports, including duplicate recovery exports, with 15 exact NPC-value assertions and two wrong-species rejection assertions. Relative receipt and inventory sources, mismatched hashes, unavailable reader, mixed glyphs, nested archive paths, busy secondary output, scroll changes and starting/ending capture were covered by tests. Windows end-to-end installation and a new in-game capture were not performed. Historical reports and raw evidence are preserved. This release work reviewed the relevant scanner and archived fixtures. Full repository-wide historical review is still incomplete.
