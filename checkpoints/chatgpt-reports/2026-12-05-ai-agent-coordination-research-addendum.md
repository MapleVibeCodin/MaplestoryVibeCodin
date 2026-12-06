# AI-agent coordination research addendum — 2026-12-05

Program: MAPLE-WEEK-2026-12-05. Scope: general software development, isolated offline QA and authorized aggregate analytics. No live-game automation, evasion, purchases, restricted collection, secrets, paid services, permissions changes, deployment, subagents, main writes or merges.

## Verified delivery and queue
User-requested independent Claude research was posted to existing W01 issue #7, comment 7446913447, and read back:
https://github.com/MapleVibeCodin/MaplestoryVibeCodin/issues/7#issuecomment-7446913447
GitHub persistence is verified; Claude receipt, execution and results are not. The request is queued, not a new assignment or wake. Preserve W01 first, then W04-FM-LAB priority, six-hour dispatch spacing, one outstanding assignment, two review rounds, and Dec 12 consolidation. Do not duplicate the comment.

## Public-source findings (retrieved 2026-12-05)
- Claude Code overview: https://code.claude.com/docs/en/overview — cloud routines can respond to GitHub events or API calls. Cloud usage is subject to plan limits: https://code.claude.com/docs/en/claude-code-on-the-web . The actual trigger configuration, app installation and usage availability for this repository are unverified.
- GitHub Agentic Workflows supports Claude Code and Codex: https://docs.github.com/en/actions/tutorials/develop-agentic-workflows-in-github-actions . Inference credits and Actions minutes may apply: https://docs.github.com/en/copilot/concepts/agent-capabilities/agent-powered-workflows-and-operations/about-github-agentic-workflows . Do not enable or run paid workflows.
- GitHub suppresses many recursively generated workflow events; some exceptions exist: https://docs.github.com/en/actions/concepts/security/github_token . This is a possible explanation, not evidence about this connector or Claude's specific trigger.
- Independent review reference: https://developers.openai.com/cookbook/examples/codex/build_code_review_with_codex_sdk .
- Bounded repair loop reference: https://developers.openai.com/cookbook/examples/codex/build_iterative_repair_loops_with_codex .
- Official Codex integration overview: https://developers.openai.com/blog/codex-as-a-platform .
- Candidate offline libraries for later license/revision verification: https://simpy.readthedocs.io/en/latest/ , https://docs.pytest.org/en/stable/ , https://github.com/HypothesisWorks/hypothesis . No installation, execution or compatibility verification performed.
- Further candidate reading: https://code.claude.com/docs/en/routines , https://github.com/openai/openai-agents-python . Exact routine settings, third-party examples and library revisions still need independent verification.

## Recommended operating model
Prefer existing cloud subscriptions if entitlement and usage allow; GitHub Actions or local CLI coordination are comparison options only, not approved deployments. Separate delivered-to-GitHub, acknowledged, implemented, tested, independently verified and blocked states. Use work IDs, immutable handoff blob IDs, reviewed commit SHAs, append-only evidence and bounded corrections. Do not infer work from a notification or a new ChatGPT commit. Investigate available read-only delivery/commit evidence without repeating triggers, accessing secrets or changing permissions. Treat missing private routine visibility as a limitation, not proof of a specific cause. Preserve existing program scope and deadlines.

## Independent Claude research requested
Compare cloud routines, Actions and local coordinators; find practical official guides and clean open-source examples for cross-agent development, shared state, retry/deduplication, review, offline tests and budget constraints. Provide dated links, license/revision where relevant, limitations and recommendations for the existing bridge. This is a queued research request, not authorization for a second active assignment. No new workflow, configuration change or test run was performed. Integrate findings in existing hourly status and weekly digest when actually available.
