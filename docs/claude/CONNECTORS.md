# Connectors, integrations and permissions

State on 2026-12-05: **no MCP connectors installed** for this account; GitHub works through the session's built-in access; the cloud environment ("Default", limited network) allows package registries but **refuses** henefm.com, mcwo.app, kerning.gg, classicrank.com and meowdb.com.

## Recommended (in priority order)
| Integration | Why (existing workflow it serves) | What you do | Risk / note |
|---|---|---|---|
| **Network allowlist for research hosts** on the cloud environment | Item research, pull rates, MeowDB/MCWO map data, HeneFM public item pages, MetaCW daily medians — all currently blocked here | Approve an environment change listing exact hosts (Claude proposes it when you say "allow research hosts") | Public pages only; HeneFM terms still forbid bulk scraping and deal-finding automation |
| **Google Drive** connector | Your private evidence "Library" (e.g. `Maple_Classic_Nov6_Premium_Crate_EV_Updated.xlsx`, Dark Cave and meso-guide records cited in checkpoints) and private recordings that must not go to the public repo | Connect at claude.ai → Settings → Connectors | Read/search scoped to your Drive; keeps private files out of GitHub |
| **Google Sheets** connector | Public NX liquidity sheet referenced in `2026-12-02-nx-liquidity-rotation-supplement.md`; optional private daily-price sheet | Connect at claude.ai → Settings → Connectors | — |
| **HeneFM approved application key** (`hfm_app_`, history scope) | Exact crate EV backtests and price history (currently blocked) | Apply at henefm.com/developers | Store as an environment network secret (Claude can request it with a secure form, never in chat) |
| **Claude Code on your Windows PC (Remote Control)** | Lets a phone-started session run the PowerShell steps itself instead of you copy-pasting | Install Claude desktop on the PC → Settings → Claude Code → Remote Control → share the scanner folder | Optional; until then, one-block PowerShell remains the path |

## Not recommended / not available
- **Discord**: no connector found in the registry; HeneFM alert channel access would need the server owner's bot authorization (see `market-data/README.md`).
- Browser automation of HeneFM or marketplace sites: conflicts with HeneFM terms and the passive-tool rule.
- Third-party paid browser/scrape services (previous TinyFish attempt failed for balance): not needed.
