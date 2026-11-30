# Accessible project dialogue — session recovery and NPC re-audit, part 3

Continues part 02. Original available wording, numeric values, commands and tables copied, except private Windows account path replaced by [redacted] and rendered controls/citations converted to text. Raw recordings, internal tool output and private screenshots omitted. No claim this is a complete platform-native transcript.

## User
file too big, make it into 5 parts "C:\Users\[redacted]\Downloads\Maple_Research_20261129_132419_440926.zip"

## Assistant
Run this single PowerShell command. It splits the ZIP into **five approximately equal-sized parts** without modifying the original file.

```powershell
& { $p='C:\Users\[redacted]\Downloads\Maple_Research_20261129_132419_440926.zip'; $f=[IO.File]::OpenRead($p); try { $size=[long][Math]::Ceiling($f.Length/5); $buf=New-Object byte[] 1048576; for($i=1;$i -le 5;$i++){ $out="$p.part$i"; $w=[IO.File]::Create($out); try { $left=$size; while($left -gt 0 -and ($n=$f.Read($buf,0,[int][Math]::Min($buf.Length,$left))) -gt 0){ $w.Write($buf,0,$n); $left-=$n } } finally { $w.Dispose() }; Write-Host "$out - $([Math]::Round((Get-Item $out).Length/1MB,2)) MB" } } finally { $f.Dispose() } }
```

Upload all five `.part` files here. I'll reconstruct and analyze the original ZIP.

GitHub checkpoint status: Part 1 of the conversation archive was committed and verified. The remaining archival work is incomplete.

## User
[Five private ZIP parts, not published.]

## Assistant commentary
I’ll reconstruct the five parts, check the ZIP integrity, and calculate EXP/hr, wallet mesos/hr, and total mesos/hr including recoverable NPC loot.

## Assistant
# Tree Dungeon Forest Up North VIII — Curse Eye farming

EXP/hr — observed intervals: 88,801
Raw mesos/hr: 64,357
Mesos/hr including confirmed Curse Eye tails: 78,435
Wallet measurement duration: 14m 55s

All five ZIP parts successfully reconstructed. All 5,834 archive entries passed the ZIP integrity check. Potion costs excluded.

This is a considerably better meso farming result than Lorang Lorang Lorang. The scanner successfully recognized 771 of 819 notifications (94.1%).

## Loot reconciliation

The scanner's reported 78,435 mesos/hr is incomplete. It priced the 106 Curse Eye Tails at 33 mesos each, but excluded three Orihalcon Ores and rejected several additional tail receipts.

The recording contains 48 distinct ETC inventory images, including a series showing the Curse Eye Tail stack increasing. This allows an independent cross-check against the pickup notifications.

Corrected mesos/hr including recovered NPC loot: **83,892**
Conservative reconstructed estimate

| Loot | Recovered quantity | NPC/unit | Total |
|---|---:|---:|---:|
| Curse Eye Tail | 138 | 33 | 4,554 |
| Orihalcon Ore | 3 | 100 | 300 |
| **Total NPC loot** | | | **4,854** |

Orihalcon Ore's NPC price is independently confirmed by MeowDB.

I manually inspected the rejected tail notifications, reconciled them with the inventory increase from 82 to 124 tails, and excluded one potential duplicate.

## Updated map rankings

[Chart data: Monkey Forest II 103943; Hot Sand 88580; Forgotten Entrance II 85786; Forest Up North VIII 83892; Remains Tomb I 80621; Decayed Tunnel II 77070; Forgotten Entrance III 72570; Clang and Lorang 71954; Forgotten Entrance I 68572; Lorang Lorang Lorang 48804.]

**This map ranks fourth in your recorded meso results**, only 2.2% behind Forgotten Entrance II, making it a strong alternative outside Forgotten Hollow.

The exact full loot total remains unverified because the final inventory view did not capture the tail stack. Consumables, seasonal materials and rare-drop market value are excluded. The GitHub archive has not yet been updated with this session.

## User
why is my nexon launcher nexon elevated?

## Assistant
**Nexon Launcher (Elevated)** means it is running with Windows administrator privileges rather than standard user privileges.

Common reasons include:

- The launcher was started using **Run as administrator**.
- Its compatibility settings force administrator privileges.
- Nexon requested elevation during an update or repair.
- It was launched from an elevated PowerShell session.

This can also affect Logitech G HUB macros, keyboard inputs and overlays, because Windows restricts certain interactions between programs running at different privilege levels.

### Remove forced elevation

Run this single PowerShell command as administrator. It removes compatibility settings that force Nexon Launcher to run as administrator.

```powershell
& { foreach ($k in @('HKCU:\Software\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Layers','HKLM:\Software\Microsoft\Windows NT\CurrentVersion\AppCompatFlags\Layers')) { if(Test-Path $k){ (Get-Item $k).Property | Where-Object { $_ -match 'nexon.*launcher' } | ForEach-Object { $v=Get-ItemPropertyValue -Path $k -Name $_; if($v -match 'RUNASADMIN'){ Remove-ItemProperty -Path $k -Name $_ } } } } }
```

Then fully close Nexon Launcher and reopen it normally.

If it still shows as elevated, Nexon itself may be requesting administrator privileges. The command cannot override an elevation requirement built into the application.

## User
also i just did a lorangs run for over an hour i think...whered the save go???

## Assistant
Your one-hour Lorang run may still be saved locally even if the ZIP export failed.

I checked our actual scanner source code. Recordings are stored in two places:

- **Raw recordings:** `%LOCALAPPDATA%\MapleCashOverlayV1\screenshots`
- **Exported ZIPs:** Your Windows Downloads folder.

The ZIP is only generated after the scanner closes normally. If the scanner crashed, was force-closed, or failed to stop a recording thread, the original recording should still exist.

**Run this one PowerShell command to locate your latest 10 recordings and ZIP exports:**

```powershell
& { $r="$env:LOCALAPPDATA\MapleCashOverlayV1\screenshots"; $d=[Environment]::ExpandEnvironmentVariables((Get-ItemPropertyValue 'HKCU:\Software\Microsoft\Windows\CurrentVersion\Explorer\User Shell Folders' '{374DE290-123F-4565-9164-39C4925E467B}' -ErrorAction SilentlyContinue)); if(!$d){$d="$env:USERPROFILE\Downloads"}; Write-Host "`n=== RAW RECORDINGS ===" -ForegroundColor Cyan; Get-ChildItem $r -Directory | Sort-Object CreationTime -Descending | Select-Object -First 10 Name,CreationTime,LastWriteTime | Format-Table -AutoSize; Write-Host "`n=== EXPORTED ZIPS ===" -ForegroundColor Cyan; Get-ChildItem $d -Filter 'Maple_Research_*.zip' | Sort-Object LastWriteTime -Descending | Select-Object -First 10 Name,LastWriteTime,@{N='MB';E={[math]::Round($_.Length/1MB,1)}} | Format-Table -AutoSize; explorer.exe $r }
```

Send me the output. **Don't reset or delete anything yet.** We can recover the original session without requiring you to repeat the hour-long run, provided its recorded files are still present.

## User
```text
=== RAW RECORDINGS ===

Name                             CreationTime           LastWriteTime
----                             ------------           -------------
2026-11-29_07-46-56_UTC_05c9e79e 11/29/2026 3:46:56 PM  11/29/2026 4:58:01 PM
2026-11-29_06-53-26_UTC_9004b43a 11/29/2026 2:53:26 PM  11/29/2026 3:13:31 PM
2026-11-29_06-36-21_UTC_3b934f8b 11/29/2026 2:36:21 PM  11/29/2026 2:48:49 PM
2026-11-29_05-07-28_UTC_8aac877d 11/29/2026 1:07:28 PM  11/29/2026 1:24:19 PM
2026-11-29_03-08-19_UTC_fa0a5021 11/29/2026 11:08:19 AM 11/29/2026 11:22:16 AM
2026-11-29_02-32-22_UTC_05547fe5 11/29/2026 10:32:22 AM 11/29/2026 11:05:54 AM
2026-11-28_21-44-09_UTC_bebb1d05 11/29/2026 5:44:09 AM  11/29/2026 6:08:50 AM
2026-11-28_21-18-11_UTC_ce131292 11/29/2026 5:18:11 AM  11/29/2026 5:26:20 AM
2026-11-28_20-01-02_UTC_ef0d750c 11/29/2026 4:01:02 AM  11/29/2026 4:28:34 AM
2026-11-28_19-44-14_UTC_173a1006 11/29/2026 3:44:14 AM  11/29/2026 3:52:11 AM



=== EXPORTED ZIPS ===

Name                                      LastWriteTime             MB
----                                      -------------             --
Maple_Research_20261129_165801_150277.zip 11/29/2026 4:58:17 PM  627.1
Maple_Research_20261129_151331_806904.zip 11/29/2026 3:13:38 PM    314
Maple_Research_20261129_144849_145461.zip 11/29/2026 2:48:55 PM  279.6
Maple_Research_20261129_132419_440926.zip 11/29/2026 1:24:26 PM  278.4
Maple_Research_20261129_112216_818881.zip 11/29/2026 11:22:23 AM 328.1


PS C:\windows\system32>
```

## Assistant
**Found it. Your recording was successfully saved.**

| Detail | Result |
|---|---|
| Started | 3:46:56 PM |
| Finished | 4:58:01 PM |
| Recording duration (folder timestamps) | 1 hr 11 min 5 sec |
| ZIP size | 627.1 MB |
| Status | Exported |

Run this command to split the latest recording into **5 parts of approximately 125 MB each**, preserving the original ZIP.

```powershell
& { $p="$env:USERPROFILE\Downloads\Maple_Research_20261129_165801_150277.zip"; $f=[IO.File]::OpenRead($p); try { $size=[long][Math]::Ceiling($f.Length/5); $buf=New-Object byte[] 1048576; for($i=1;$i -le 5;$i++){ $out="$p.part$i"; $w=[IO.File]::Create($out); try { $left=$size; while($left -gt 0 -and ($n=$f.Read($buf,0,[int][Math]::Min($buf.Length,$left))) -gt 0){ $w.Write($buf,0,$n); $left-=$n } } finally { $w.Dispose() }; Write-Host "$out - $([Math]::Round((Get-Item $out).Length/1MB,2)) MB" } } finally { $f.Dispose() }; explorer.exe (Split-Path $p) }
```

Upload all five parts. I'll calculate the EXP/hr, raw mesos/hr and full recoverable NPC loot value, and analyze the Lorang movement and aggro behavior from the recording.

## User
[Five private ZIP parts, not published.]

## Assistant commentary
I’ll reassemble the five parts and check the full session, especially the NPC loot that the scanner has missed in previous runs.

## Assistant
# Lorang Lorang — 71-minute farming test

EXP/hr — observed intervals: 116,299
Raw mesos/hr: 65,747
EXP/hr — full elapsed time: 113,087
Wallet measurement: 70m 43s

All five parts were successfully reconstructed, and all **23,190 ZIP entries passed the integrity check**.

The wallet increased by 77,484 mesos. However, the scanner failed to price most NPC loot and rejected 3,241 of 3,397 notifications. Its reported combined rate of 65,779 mesos/hr is therefore substantially incomplete.

## Assistant commentary
The closing ETC screenshots show three additional claw stacks that the automatic report missed, plus a large increase in bananas. I’m matching those to the earliest readable inventory view rather than counting the existing items as profit.

The inventory-backed estimate is now about 87.3k mesos/hr. I found one possible duplicate ore receipt and excluded it. The earlier inventory view does not show every claw slot, so I’m also keeping a stricter same-slot minimum separate.

## Assistant
## Recovered total mesos per hour

Best inventory-reconstructed estimate: **87,268 mesos/hr**
Conservative same-slot minimum, including verified ore receipts: 73,665 mesos/hr

I inspected all 18 distinct ETC inventory captures and recovered the following:

| Item | Earliest visible | Ending | Estimated gain | NPC value |
|---|---:|---:|---:|---:|
| Lorang Claw | 139 | 614 | 475 | 18,050 |
| Lupin's Banana | 4 | 165 | 161 | 5,957 |
| Orihalcon Ore | — | — | 3 | 300 |
| Garnet Ore | — | — | 1 | 40 |
| **Total** | | | | **24,347** |

NPC prices verified against MeowDB.

The calculation uses a matching 69-minute, 23-second wallet and inventory interval. I counted only one of two near-identical Garnet Ore notifications to avoid duplication.

The 475-claw gain assumes the additional 414 claws in the closing inventory were acquired during this run. The opening screenshots did not cover those additional inventory slots, so the exact gain cannot be certified. The original claw slot itself increased by 61.

## Updated meso farming rankings

[Chart data: Monkey Forest II 103943; Hot Sand 88580; Lorang Lorang (estimated) 87268; Forgotten Entrance II 85786; Forest Up North VIII 83892; Remains Tomb I 80621; Decayed Tunnel II 77070; Forgotten Entrance III 72570; Clang and Lorang 71954; Forgotten Entrance I 68572; Lorang Lorang Lorang 48804.]

## Farming performance over time

[Chart EXP/hr: 0–5 min 97200; 5–21 min 107359; 23–37 min 130530; 38–70 min 116582.]

Your strongest sustained period was minutes 23–37, with approximately **130,530 EXP/hr**.

The screenshots show you farming both the beach and elevated platforms. Unfortunately, the combat video reached its storage limit early, preventing reliable full-session tracking of individual Lorang movement or confirmation of passive automatic aggro.

## Scanner problems

- You're **still running v2.5**, confirmed by the recording journal.
- 95.4% of notifications were rejected.
- 69.7% of frame metadata incorrectly identified the map as `WORLD`.
- Only 11.4% of offered combat video frames were saved.

## GitHub

Research saved and verified

[71-minute Lorang research record](https://github.com/MapleVibeCodin/MaplestoryVibeCodin/blob/main/cash-overlay-v1/research/2026-11-29-lorang-lorang-71-minute-reconciliation.md)

Verified main commit: `54fde6ce32b4bb51ccd10976f61e9d75359bd031`

The research results are saved. Full verbatim conversation archival remains incomplete.

## User
no. deep dive and price npc look

## Assistant commentary
I’ll recheck the original ZIP, including every inventory stack I can identify, and verify NPC sell-back prices rather than use FM values.

The new image-matching pass recovered 16 Orihalcon Ore receipt images, plus previously missed Silver Ore, Stiff Feathers, Animal Fur Bundles and a Lupin Doll. Some receipts repeat, so I’m separating distinct pickups from duplicate captures before pricing them.

I found the biggest omission: a new Cat’s Eye earring appears in your equipment inventory during the run. Its icon matches MeowDB’s item sprite exactly, and its NPC sell-back value is 7,500 mesos.

## Assistant
# Lorang Lorang — corrected NPC loot analysis

**94,739 mesos/hr** is my revised best estimate, including equipment and ETC loot. The previous calculation missed an equipment drop worth 7,500 mesos and several other items.

EXP/hr: 116,299
Raw mesos/hr — entire run: 65,747
Conservative reconstructed total/hr: 85,210
Best estimated total/hr: 94,739

## Full recovered NPC loot

I reprocessed all 3,397 notification images using image-template matching rather than relying on the scanner's failed text recognition. I also checked the equipment inventory separately.

| Item | Estimated quantity | NPC price | Total |
|---|---:|---:|---:|
| Lorang Claw | 475 | 38 | 18,050 |
| Lupin's Banana | 161 | 37 | 5,957 |
| **Cat's Eye** | **1** | **7,500** | **7,500** |
| Orihalcon Ore | 9 | 100 | 900 |
| Garnet Ore | 3 | 40 | 120 |
| Silver Ore | 1 | 80 | 80 |
| Lupin Doll | 1 | 100 | 100 |
| Stiff Feather | 4 | 10 | 40 |
| Animal Fur Bundle | 4 | 10 | 40 |
| Pumpkin Piece | 92 | 1 | 92 |
| Pie Flour | 56 | 1 | 56 |
| Milk Jug | 52 | 1 | 52 |
| **Total** | | | **32,987** |

All unit prices are NPC sell-back values from MeowDB, not FM prices.

The most significant newly identified item:

**[Cat's Eye](https://meowdb.com/msclassic/item-db/910)**

Level 35 earring

NPC sell-back: **7,500 mesos**

Absent in the opening equipment inventory, present at 4:33 PM. Its sprite matches the database icon.

## Final calculation

Measurement window: **69 minutes, 23 seconds**, matching the inventory and wallet observations.

| Source | Total earned | Per hour |
|---|---:|---:|
| Wallet increase | 76,580 | 66,216 |
| NPC loot | 32,987 | 28,523 |
| **Combined** | **109,567** | **94,739** |

I also recovered approximately 22 Blue Potion and 18 Orange Potion pickup groups, worth another 754 mesos at NPC prices. Including those would bring the gross estimate to **95,391 mesos/hr**, assuming they were retained rather than consumed.

## Updated farming rankings

[Chart data: Monkey Forest II 103943; Lorang Lorang (revised estimate) 94739; Hot Sand 88580; Forgotten Entrance II 85786; Forest Up North VIII 83892; Remains Tomb I 80621; Decayed Tunnel II 77070; Forgotten Entrance III 72570; Clang and Lorang 71954; Forgotten Entrance I 68572; Lorang Lorang Lorang 48804.]

**Lorang Lorang is now your second-highest estimated meso farming map.** Its 71-minute test is also considerably longer than the Monkey Forest II test.

The remaining uncertainty is the opening quantity of additional claw stacks and potential duplicate pickup notifications. The earring's acquisition is inferred from the inventory change. Consequently, 94,739 is a reconstructed estimate rather than an exact audited total.

**GitHub:** Corrected research saved and verified at commit `23730eae5719c703be8125a6dd1a9c33211940e8`.

## Archive boundary

Next user turn and reply are in scrolling-ev/transcripts/2026-11-30-scrolling-options-memory-test.md. No new analysis or runtime tests performed for this archival operation.
