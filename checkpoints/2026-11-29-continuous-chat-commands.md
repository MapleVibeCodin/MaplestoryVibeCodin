# Continuous Chat GitHub commands — 2026-11-29 Taipei

## User (verbatim)

now tell me exactly what the github commands are and what we are saving as a continuous chat

## Assistant progress (verbatim)

I’ll verify the current GitHub checkpoint, then give you the exact prompts for saving this chat and resuming in a new one.

## Assistant final reply (verbatim)

Use **SAVE GITHUB MEMORY** in the current chat and **START GITHUB MEMORY** as the first message in the next chat. After each substantive exchange, the standing instruction is to save the project dialogue and verify the GitHub commit. The save command below is the final check before switching chats.

### 1. Save the current chat

```text
SAVE GITHUB MEMORY — CHECKPOINT THIS CHAT

Repository: https://github.com/MapleVibeCodin/MaplestoryVibeCodin

Fetch and verify the actual latest main. Save every accessible user-visible project message from this chat word for word, in chronological order, including assistant replies, corrections, exact commands, code, and results. Append only material that has not already been archived. List any missing messages, inaccessible attachments, or required privacy redactions.

Update checkpoints/LATEST.md with the current runtime commit, completed work, sources and calculations, verified test results, unresolved failures, and the exact next step. Preserve all historical files. Record each demonstrated failure, root cause, fix, and regression result in the relevant project folder. Keep credentials, personal details, and raw private recordings out of the public repo.

Commit to main, reread every changed file, and independently verify the remote main SHA. Return the verified SHA and the exact START GITHUB MEMORY prompt for the next chat.
```

### 2. Resume in a new chat

```text
START GITHUB MEMORY — FULL RECOVERY, NO SKIPPING

Repository: https://github.com/MapleVibeCodin/MaplestoryVibeCodin
Verified transcript checkpoint: 76e7c6dab532ab4e82b9eea547508fa7e75dc5e2
Maple Research Scanner v2.6 runtime: f15375f27f622946586dd3e8dfbab83da118d614

Fetch actual latest main and verify the transcript checkpoint is in its history. The checkpoint above is a starting reference. Use any newer verified runtime and handoff on main.

Read AGENTS.md, checkpoints/LATEST.md, checkpoints/2026-11-29-full-repository-resume.md, and cash-overlay-v1/NEXT_CHAT_HANDOFF.md in full. Then read the entire accessible repository and Git history, including original files, transcripts, data, research, implementations, fixes, tests, backups and historical versions. Use consecutive numbered sections for large files, retry truncated output in smaller sections, and maintain a path/blob/range coverage ledger. Report inaccessible or unread material and resume from the first unread section. Claim complete recovery only when the ledger supports it.

Run all 10 continuity checks: main and ancestry, runtime source hashes, installer and dependencies, journal integrity, notification and ETC fallbacks, regression evidence, movement and map research, prior failures and qualifications, transcripts and handoffs, and GitHub archival/readback. Say which checks were executed and which were static reviews.

Continue from v2.6 or a newer verified release. Reuse completed research and resolved fixes. For recording analysis, lead with EXP/hr, wallet mesos/hr, and wallet mesos/hr including known NPC loot. Exclude potion costs and use matched wallet and loot windows.

After each substantive exchange, archive accessible project dialogue word for word, update the handoff, and verify the remote commit. Preserve historical files and keep private assets out of public GitHub. Continue in normal ChatGPT. Execute the authorized steps.
```

### What stays continuous

| Saved | What it preserves |
|---|---|
| **Verbatim transcript** | Accessible project messages, replies, corrections, exact commands, and results, with gaps or redactions called out |
| **Current handoff** | Runtime version and commit, standing rules, completed work, what’s pending, and where to resume |
| **Research and evidence** | Map benchmarks, party versus solo labels, EXP and wallet intervals, NPC loot counts and prices, sources, and evidence gaps |
| **Code and fixes** | Installer, scanner source, historical versions, failure records, regression tests, and actual results |

GitHub is the handoff between chats. **Updates happen during substantive exchanges and at checkpoints.** Raw recordings, credentials, and private material stay out of the public repo. The full historical recovery is still incomplete.

The saved Maple checkpoint includes the **NPC loot recovery across 12 tests**, the **v2.6 loot failsafe**, and its **97 passed Windows regression tests and 29 archived export replays**. Local v2.6 installation and a fresh in-game capture are still unverified. [Current handoff](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/checkpoints/LATEST.md) · [Saved commands](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/checkpoints/2026-11-29-continuous-chat-commands.md)

To check the live GitHub SHA yourself in PowerShell:

```powershell
git ls-remote https://github.com/MapleVibeCodin/MaplestoryVibeCodin.git refs/heads/main
```
