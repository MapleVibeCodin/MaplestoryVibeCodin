# Connectors, integrations and permissions

State on 2026-12-05: **no MCP connectors installed** for this account; GitHub works through the session's built-in access; the cloud environment ("Default", limited network) allows package registries but **refuses** (HTTP 403 from the sandbox proxy) the 11 research hosts recorded in `checkpoints/2026-12-05-claude-hybrid-architecture.md`: henefm.com, www.henefm.com, metacw.com, classicrank.com, www.nexon.com, ms-classic.com, meowdb.com, www.reddit.com, cozy.markets, kerning.gg, mcwo.app.

## Recommended (in priority order)
| Integration | Why (existing workflow it serves) | What you do | Risk / note |
|---|---|---|---|
| **Network allowlist for research hosts** on the cloud environment | Item research, pull rates, MeowDB/MCWO map data, HeneFM public item pages, MetaCW daily medians — all currently blocked here | Approve an environment change listing exact hosts (Claude proposes it when you say "allow research hosts") | Public pages only; HeneFM terms still forbid bulk scraping and deal-finding automation |
| **Google Drive** connector | Your private evidence "Library" (e.g. `Maple_Classic_Nov6_Premium_Crate_EV_Updated.xlsx`, Dark Cave and meso-guide records cited in checkpoints) and private recordings that must not go to the public repo | Connect at claude.ai → Settings → Connectors | Read/search scoped to your Drive; keeps private files out of GitHub |
| **Google Sheets** connector | Public NX liquidity sheet referenced in `2026-12-02-nx-liquidity-rotation-supplement.md`; optional private daily-price sheet | Connect at claude.ai → Settings → Connectors | — |
| **HeneFM approved application key** (`hfm_app_`, history scope) | Exact crate EV backtests and price history (currently blocked) | Apply at henefm.com/developers | Store as an environment network secret (Claude can request it with a secure form, never in chat) |
| **Claude Code on your Windows PC (Remote Control)** | Lets a phone-started session run the PowerShell steps itself instead of you copy-pasting | Run `setup/WINDOWS_SETUP.ps1` once (installs Git, Python 3.12, Claude Code if missing; clones the repo), then `claude remote-control` in the repo folder, or use the Claude desktop app's Remote Control settings | Optional; until then, one-block PowerShell remains the path |

## Not recommended / not available
- **Discord**: no connector found in the registry; HeneFM alert channel access would need the server owner's bot authorization (see `market-data/README.md`).
- Browser automation of HeneFM or marketplace sites: conflicts with HeneFM terms and the passive-tool rule.
- Third-party paid browser/scrape services (previous TinyFish attempt failed for balance): not needed.
