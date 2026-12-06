# Automatic ChatGPT → Claude bridge: verified findings (2026-12-06)

Sources:
- Docs read on 2026-12-06: https://code.claude.com/docs/en/routines (now titled "scheduled tasks") and https://code.claude.com/docs/en/claude-code-on-the-web.
- This account's own scheduled task and its run log.

No settings were changed and nothing new was created.

## Main finding: the bridge already exists and has worked
- **Scheduled task:** "ChatGPT–Claude Autonomous Bridge" (`trig_01MHC497UpdfKpsGgwFSpv79`).
  - Created on 2026-12-05 18:52 UTC; enabled.
  - Runs on Sonnet; no time schedule.
  - Push notifications on.
- **On 2026-12-05 at 19:15 UTC, opening issue #7 triggered it** through a GitHub webhook (`issues.opened`).
  - The run matched the report's blob hash and did W01 in about 45 seconds.
  - It sent the user a push notification.
- **Why it looked like nothing happened:** the run pushed to its own branch, **`ccr-b612939b-pn2q7d`** (commit `1205f88`), not to `claude/repository-recovery-suy093`.
  - The docs say: "Claude pushes to a `claude/`-prefixed branch unless the prompt names another". The task's prompt names no branch.
- **An earlier run (18:58 UTC) left work on `ccr-b612939b-mukpdj`** (commit `4171766`): `tools/crate_ev_v2.py`, `tools/grade_frozen_forecasts_v2.py` and `tests/test_tools.py`. It is unmerged and unreviewed.
- **Consequence:** W01 was done twice, on Dec 5 on that branch and again on Dec 6 on our branch. The Dec 6 version adds 3 live HeneFM prices. Both are kept; neither replaces the other.

## What runs on Pro with no extra spending (from the docs)
| Point | Verified fact |
|---|---|
| Plans | Pro, Max, Ultra, Team, Enterprise. Research preview. |
| Cost | "Scheduled tasks draw down subscription usage the same way interactive sessions do"; no separate charge for the cloud machine. Without usage credits, "additional runs are rejected until your usage window resets". **Keep usage credits off**: that is the hard stop at $0. |
| Triggers | Schedule (minimum hourly), API call, GitHub events. GitHub events cover pull requests, releases and **issues (opened, edited, closed, reopened, labeled, assigned…)**. **Pushes and issue comments are not listed**, so new report files and comments do not start runs. |
| GitHub requirement | The Claude GitHub App must be installed on the repository. It evidently is, since the webhook run happened. Runs act as the user's linked GitHub identity. |
| Limits | 100 scheduled runs/hour per account; 30 "run now" or API fires/hour per task; GitHub events over the limit are dropped. No daily cap or run duration is stated. |
| Each run | A fresh cloud session; the repository is cloned from the default branch unless the prompt says otherwise; network as the environment allows. |
| Stop | Toggle off (configuration kept), edit, or delete from the task page. If GitHub is disconnected, runs are skipped and the task turns off after 72 h. |
| Failures | Run history shows Error or Cancelled; "Run now" retries. Automatic retries and overlap handling are not described. |

## Recommended setup (needs the user's approval, not applied)
1. **Fix the branch.** Edit the task's prompt to start from and push only to `claude/repository-recovery-suy093`, and never to main.
2. **One issue per assignment.** ChatGPT opens a new issue for each eligible work item, with a `bridge` label. That is the supported trigger. Hourly report files alone don't start Claude. Optionally add a schedule every 6 hours as a fallback.
   - Each run uses Pro usage even when it finds nothing to do, so don't run it hourly.
3. **Prevent duplicate work.** Before working, the run checks three things:
   - the processed list in `CLAUDE_LATEST.md`;
   - that the issue is still open and has no Claude reply;
   - that the report's blob hash matches the issue.
   When done, it comments on the issue with the commit and closes it. Run at most one assignment per run, and at most two review rounds per item.
4. **Failures:** the run comments the blocker on the issue, leaves it open, and sends a push notification. No automatic retry loop.
5. **Stop conditions:**
   - the task is toggled off;
   - the usage window is exhausted (runs are rejected while credits stay off);
   - an assignment would need authorization, data or spending;
   - main or a merge would be affected.
6. **Side branches:** decide whether to merge or review `ccr-b612939b-pn2q7d` and `ccr-b612939b-mukpdj`. Nothing was merged automatically.

## Not verified
- GitHub App installation, checked directly.
- How overlapping runs are handled.
- Whether the routine's environment matches this session's (henefm.com credential, network).
- The exact usage cost per run.
