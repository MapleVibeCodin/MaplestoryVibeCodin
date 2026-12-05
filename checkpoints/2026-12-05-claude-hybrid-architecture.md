# Phone + cloud + Windows architecture for Claude Pro ($20/month, no extras) — 2026-12-05

| Part | Role | Cost |
|---|---|---|
| Claude app on iPhone | Control: start cloud sessions, steer PC sessions, read results | Included in Pro |
| Claude Code cloud session | Research, Linux tests, GitHub commits and PRs | Included in Pro usage limits |
| HP Victus with Claude Code (`claude remote-control`) | Everything needing Windows: game, scanners, G HUB, installers | Included in Pro usage limits |
| GitHub (public repo) | Permanent memory: checkpoints, data, code | Free |
| GitHub Actions | PR checks; hosted Windows test runs | Free for public repos |
| Python + SQLite | Calculations and data processing, run locally or in the cloud | Free |

No paid APIs, hosting or extra credits. GitHub Actions is free only while the repository stays public.

## Setup (once, on the PC)
Run `setup/WINDOWS_SETUP.ps1` in PowerShell. It installs Git, Python 3.12 and Claude Code if they're missing, then clones or updates the repository. It then prints the `claude remote-control` command, which makes the PC session show up in the iPhone app.
- Claude Code keeps its normal permission prompts; the script doesn't turn them off.
- Approve actions from the phone as they come up.

## Network access for cloud sessions (needs you)
Cloud sessions currently can't reach any of these 11 hosts; all were blocked by the network proxy (HTTP 403), not by the sites:
- henefm.com and www.henefm.com
- metacw.com, classicrank.com, www.nexon.com, ms-classic.com
- meowdb.com, www.reddit.com
- cozy.markets, kerning.gg, mcwo.app

I couldn't change the setting myself; both of my requests were rejected. To add them:
1. Open the environment menu in the session title bar, then Edit.
2. Under Network access, add the 11 hosts to Allowed domains.
3. Keep "Allow package managers" ticked.

**HeneFM key:** after the hosts are allowed, a cloud session can open a secure form for it. The key is never typed into chat or stored in the repository. Stay within HeneFM's limits of 30 requests a minute and 2,400 a day; history access still needs HeneFM's approval.

## Saving usage
- `CLAUDE.md` gives a short entry point, so sessions read only the files they need instead of re-reading everything.
- The full recovery is recorded, so it doesn't need repeating.
- Reusable scripts in `tools/` handle crate EV and forecast grading, instead of redoing the arithmetic in chat.
- The `Validate additions` workflow runs free basic checks on every PR.
- **Not built this session:** a full-text search index and a strict append-only checker. A workflow step only lists any changes to existing files.
