# Operating everything from the iPhone

Tested 2026-12-05 in the actual cloud environment that iPhone-started Claude Code sessions use (this migration session ran there). "Cloud ✓" means executed here; "Windows" means it physically needs the HP Victus.

| Workflow | Where it runs | Verified 2026-12-05 | Notes |
|---|---|---|---|
| Resume / continuity checks (`maple-resume`) | Cloud ✓ | Yes — main SHA read twice, full history fetched, 36 branches enumerated | SessionStart hook output tested |
| Save checkpoint / verbatim archive | Cloud ✓ | Hook logic tested on fixtures + real transcript dry run | Pushes to session branch; you approve the PR in the GitHub iOS app or browser |
| Repository tests (scanner + overlay logic) | Cloud ✓ | 289 tests / 39 suites executed; 37 suites pass | tkinter-only suite needs Windows; 1 stale assertion recorded |
| Farming session analysis from uploaded ZIP | Cloud ✓ (code paths) | Report/replay suites pass; no new user ZIP this session | Upload ZIPs from Files app into the Claude session; ZIPs >~30 MB: split (existing workflow) |
| HeneFM positioning frozen replay | Cloud ✓ | Reproduced the archived 288-record holdout | New exports come from the PC's Downloads folder |
| Scroll / catalyst EV engine | Cloud ✓ | Engine loads and exports solve/evaluate | Fresh prices need HeneFM lookup (Windows) or labelled public sources |
| NX crate EV / item reports | Cloud ✓ for computation over repo data | Not re-run this session | Live web sources: blocked by this environment's network policy (see CONNECTORS.md) |
| Web research (MeowDB, MCWO, Kerning.gg, ClassicRank, HeneFM pages) | Cloud ✗ today | All refused by the sandbox proxy (HTTP 403) | Fix: allow those hosts in the environment (needs your approval), or research in a claude.ai chat with web search |
| HeneFM API price lookups | **Windows** | — | DPAPI key exists only on the PC; one-block command in `henefm-lookup` skill |
| Daily watchlist collection | **Windows** (scheduled task) | Summarizer tested in cloud; PowerShell statically reviewed only | `market-data/daily/README.md` |
| Scanner install/update/launch, recordings, G HUB macros | **Windows** | — | One-block PowerShell; output pasted back |
| Live in-game validation | **Windows** + game | — | Always reported as unverified until you paste results |

## How to use it from the phone
1. Claude iOS app → **Code** → choose MapleVibeCodin/MaplestoryVibeCodin → new session → send a prompt from [NEW_CONVERSATION.md](NEW_CONVERSATION.md).
2. Attach screenshots/ZIPs with the paperclip (Files/Photos).
3. When a step needs the PC, Claude gives one PowerShell block; run it later on the PC and paste the output into the same session (open it on the PC at claude.ai/code).
4. Approve the session's pull request on GitHub when you're happy; the next session then starts from it.
5. Sessions keep running in the cloud if you lock the phone; you get a notification when Claude finishes.
