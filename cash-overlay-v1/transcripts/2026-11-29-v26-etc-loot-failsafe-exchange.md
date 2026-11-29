# Maple Research Scanner v2.6 loot reliability exchange

## User (verbatim)

Update to make sure this never happens again. Have a failsafe or find a different method of coding and look up reddit and runescape bottong to help you. Look up specific reddit threads

## Assistant progress (verbatim)

> I’ll trace how the scanner reports loot when notification OCR misses it, then add a fallback and replay it against the failed captures. I’ll also look up specific Reddit threads on RuneScape inventory recognition for techniques we can test on these recordings.

> I found two gaps in the code. The species report replaces the pickup journal whenever a notification export exists, even if it accepted zero rows. The capture also treats a scroll within the ETC tab as the same page. I’m fixing both and adding a separate inventory reader that matches item icons without the stack digits, then reads the digits on their own. genui{"citation":{"ref":"turn978547093reddit42"}}

> The replay now recovers 7,827 mesos in NPC loot from Tomb I party, 2,812 from solo, and 941 from the post-reset Perilous recording. A separate OCR pass also recovered both Forgotten Entrance I receipts. I’m checking the older runs now for a second failure mode: counting the same pickup from both readers.

> All 97 offline Windows tests passed, and the replay covered 29 archived exports. It preserved Croko I’s verified 29 Ligator Skins when the primary reader reported 70. I’m publishing the update with the failed cases built into the regression suite.

## Assistant final reply (verbatim)

**Maple Research Scanner v2.6 is published.** It now checks the pickup journal, reads changes in ETC inventory stacks, and retries unreadable pickup messages from the saved images. It avoids counting overlapping evidence twice and shows **Unavailable** when there isn’t enough evidence. Potion costs stay excluded.

**Verified on your recordings.** The new scanner recovered **7,827 mesos** in NPC loot from Tomb I party, **2,812** from Tomb I solo, **941** from the post-reset Perilous Descent II run, and both missed receipts from Forgotten Entrance I. It passed **97 Windows regression tests** and replayed **29 archived exports**. Hot Sand’s ZIP alone recovered **1,931 mesos** in NPC loot. The **9,633-meso** subtotal also uses the separate ending screenshot.

Two specific Reddit threads informed the fix.

- **OS Bot Color help** showed how stack numbers can hide item pixels. The scanner now identifies the icon and reads the count independently. genui{"citation":{"ref":"turn978547093reddit42"}}
- **Built my own colour bot in java** discusses matching game-font glyphs directly from screenshots. I checked the linked ChromaScape implementation and applied that approach to Maple’s stack digits. genui{"citation":{"refs":["turn978547093reddit43","turn697769429search4"]}}

The release is verified on GitHub. Local installation and a fresh in-game recording are still unverified. [Release and test evidence](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/f15375f27f622946586dd3e8dfbab83da118d614/cash-overlay-v1/fixes/2026-11-29-v26-etc-loot-failsafe.md)

```powershell
$env:MAPLE_CASH_REF='f15375f27f622946586dd3e8dfbab83da118d614'; $mapleInstaller=Join-Path $env:TEMP 'MapleResearchScanner-v2.6-install.ps1'; Invoke-WebRequest -UseBasicParsing "https://raw.githubusercontent.com/MapleVibeCodin/MaplestoryVibeCodin/$env:MAPLE_CASH_REF/cash-overlay-v1/INSTALL.ps1" -OutFile $mapleInstaller; powershell.exe -NoProfile -ExecutionPolicy Bypass -File $mapleInstaller
```
