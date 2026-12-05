---
name: windows-powershell-delivery
description: Produce one complete copy-paste PowerShell block for the user's Windows 11 PC (install, update, launch, export, lookup, diagnostics). Use whenever a task must run on the user's computer instead of the cloud.
---

# One-block PowerShell delivery

From AGENTS.md "Mandatory delivery workflow" and the recorded failures (System32 relative-path failure, clipboard overwrite, missing ExecutionPolicy Bypass, JSON banner parse error).

## Requirements for every block
- Runs from **any** directory, including elevated `C:\Windows\System32`: absolute paths only (`$env:LOCALAPPDATA`, `[Environment]::GetFolderPath('Desktop')`, `Join-Path`). `$ErrorActionPreference='Stop'`.
- Downloads from `https://raw.githubusercontent.com/MapleVibeCodin/MaplestoryVibeCodin/<full 40-char SHA>/...` with `-UseBasicParsing`; stage to a temp folder first; verify SHA256 (or Git blob SHA1) and non-empty; `py_compile`/syntax-check before replacing.
- Never touch `config.json`, archives, local databases, recordings, or the DPAPI key. Back up replaced files; roll back on copy failure.
- Stop only the identified process (match its command line / install folder), never all Python.
- Launch with absolute path and explicit working directory, then verify the process actually started; print a clear green success line or a red error — never claim success just because launch was attempted.
- Run staged tests with the install's own `.venv\Scripts\python.exe -B -m unittest ...` before replacing files; fail closed.
- Outputs the user must paste back: use `| Set-Clipboard` only after full success (never clipboard-inspection commands that overwrite it).
- Keep it one line or one fenced block; no "cd", no manual ZIP extraction, no separate restart step.

## Mention explicitly
"This step needs your Windows PC" — and what to paste back. Everything else should run in the cloud session.
