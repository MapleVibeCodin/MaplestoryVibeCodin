# Claude capabilities that improve the existing processes

| Capability | Improves | How it's used here |
|---|---|---|
| **Repository memory via CLAUDE.md + hooks** | Continuity (previously manual "START GITHUB MEMORY" pastes) | Rules load automatically; SessionStart verifies main; Stop hook archives verbatim. |
| **Skills** (`.claude/skills/`) | Repeated protocols re-explained every chat | 12 workflow skills load on demand by name or by matching request. |
| **Subagents** (`.claude/agents/`) | Large recoveries and research hitting one chat's context limit | **Only when the user asks** (CLAUDE.md usage-efficiency rule, 2026-12-05). Parallel inventory (used for this migration: 5 agents read 785 files in ~2 min); researcher/analyst/verifier/scanner-engineer/archivist roles. |
| **Cloud execution** | "Execute rather than explain" | Python/Node analysis, test suites and replays run in the session (verified). |
| **Scheduled tasks** (Claude Code on the web) | Recurring work without asking | e.g. daily "update NX coverage table from the latest uploaded snapshot" or "grade the Black Friday forecast on Dec 15" — Claude creates them when you ask; each run opens a fresh session with these rules. |
| **Pull requests as approval gate** | "Use reviewed commits and pull requests" | Every session's changes arrive as one PR; you approve from the phone. |
| **PR activity watching** | CI/review follow-up | Claude can subscribe to a PR and respond to comments without polling. |
| **File uploads in the iOS app** | Screenshot/ZIP analysis | Attach directly; images are read visually (OCR-free checks of screenshots). |
| **Artifacts (private web pages)** | Dashboards for crate EV, farming register, price series | Published privately; shareable only if you choose. |
| **Remote Control of your PC** (optional) | Removes copy-paste of PowerShell | A phone session can run commands in a folder you share from the PC. |
| **Network secrets** | API keys without ever pasting them in chat | Secure form stores the key on the environment; the proxy injects it. |

Not used on purpose: anything that automates gameplay input, bypasses site limits/terms, or publishes private data.
