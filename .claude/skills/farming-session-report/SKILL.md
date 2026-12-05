---
name: farming-session-report
description: Analyze a MapleStory farming/training session (Maple Research Scanner / Cash Overlay ZIP, core ZIP, JSON report, SESSION_SUMMARY.txt, screenshots or pasted numbers) and produce the standard report. Use for any EXP/hr, mesos/hr, map comparison, spawn, potion or session-register question.
---

# Farming session report

Defining records: `cash-overlay-v1/RESEARCH_OBJECTIVES.md`, `cash-overlay-v1/NEXT_CHAT_HANDOFF.md` (v2.4+ sections), `checkpoints/2026-12-01-spawn-starvation-required-farming-model.md`, `cash-overlay-v1/research/historical-comparison-policy*.md`, fixes in `cash-overlay-v1/fixes/`.

## Report order (always first, before anything else)
1. **EXP/hr** (state the window and denominator; note level-up rollover handling).
2. **Wallet mesos/hr** (pure wallet delta; matched window, may be shorter than the EXP window — say so).
3. **Wallet + known NPC loot/hr** (ETC × verified NPC price; same window as #2; unknown prices = unknown, not 0).
Potion costs are **excluded** from income; report potion *usage counts* separately.

## Procedure
1. Locate inputs. ZIPs uploaded by the user land in the session uploads; never commit raw media. Reassemble split archives in order; verify CRC (`python3 -c "import zipfile;print(zipfile.ZipFile(p).testzip())"`).
2. Prefer existing tools over new code (all run on Linux with numpy/opencv-headless/pillow):
   - `cash-overlay-v1/v27-preview/replay_v27.py <zip> --core <out.zip>` (core report)
   - `cash-overlay-v1/quick_report.py`, `species_report.py`, `minimap_report.py`, `evidence_report.py`, `loot_report.py` / `notification_report.py` (need a Tesseract binary: `apt-get install tesseract-ocr` if the environment allows; otherwise say OCR replay was not executed).
3. Verify journal hash chains (evidence_journal) before trusting rows; choose the session folder by timestamp, not "newest" (fix record `2026-11-29-v25-recovered-short-session.md`).
4. Label every figure: observed / reconstructed / reported / estimated / missing. Do not double count duplicate recordings.
5. Spawn starvation: compare observed kill/EXP cadence with the map's spawn model; note players/red markers (association, not causation).
6. Append the session as a **new row** to `cash-overlay-v1/research/personal-farming-session-register.tsv` (20 columns; blanks for missing) and write a dated research note `cash-overlay-v1/research/YYYY-MM-DD-<map>-session-<hhmmss>.md`. Then run `maple-checkpoint`.
7. If a scanner failure appears, write a fix record (symptom, cause or "unverified", fix, fixture, test) — see `scanner-release`.

## Comparison
Use the register and like-for-like denominators only. Reference benchmarks in PROJECT_INDEX.md (e.g. Monkey Forest II 122,381 EXP/hr / 92,217 wallet/hr / 103,943 combined). Model predictions (MeowDB/MCWO) are conditional estimates, never measured rates.
