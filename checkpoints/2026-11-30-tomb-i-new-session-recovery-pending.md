# New Tomb I session recovery — pending local export

User (verbatim): recoer my tomb 1 session jst now

Assistant initial update:
I’ll check the latest GitHub records and accessible recordings for the new Tomb I session, rather than reuse the older solo and party benchmarks.

Assistant visible partial answer:
I checked GitHub, your accessible conversation history and uploaded files. **Your new Tomb I session has not been recovered yet.** The last uploaded recording I found was the Wraith session.

Your older Tomb I results are still preserved:

| Session | EXP/hr | Wallet/hr | Including NPC loot/hr |
|---|---:|---:|---:|
| November 29 solo | 128,353 | 65,373 | 80,621 |
| November 29 party | 109,613 | 61,092 | 75,286 |

I won't mistake either of those for the session you just completed.

Recovery checks: main c2200c04687774cd2d37bec86a1358cdda8e301a verified through branch and ref endpoints; no new Tomb I session report. Accessible cross-chat and conversation/library file searches found no new raw recording. Existing November 29 reports distinct. README and prior short-session fix confirm local screenshot directories and newest-only selection error. Proposed map-filtered PowerShell export, not executed on user's Windows machine. Close scanner normally first, selects latest directory name with matching JSON map label (not guaranteed current run if map OCR absent), prints source, writes unique ZIP, opens Explorer, no overwrite. Confirm timestamp before upload. Does not independently replay journal or determine new metrics.

```powershell
& { $root=Join-Path $env:LOCALAPPDATA 'MapleCashOverlayV1\screenshots'; if(!(Test-Path -LiteralPath $root)){throw "Recording folder not found: $root"}; $rx='(?i)Remains\s*(?:<Tomb>|Tomb)\s*I\b'; $sessions=Get-ChildItem -LiteralPath $root -Directory | Sort-Object Name -Descending; $s=$null; foreach($d in $sessions){ $hit=Get-ChildItem -LiteralPath $d.FullName -Recurse -File -Filter '*.json' | Select-String -Pattern $rx -List | Select-Object -First 1; if($hit){$s=$d;break} }; if(!$s){throw 'No Tomb I session matched the saved JSON metadata. No archive created.'}; Add-Type -AssemblyName System.IO.Compression.FileSystem; $zip=Join-Path (Join-Path $env:USERPROFILE 'Downloads') ('Maple_Recovered_TombI_'+$s.Name+'_'+[guid]::NewGuid().ToString('N').Substring(0,8)+'.zip'); [IO.Compression.ZipFile]::CreateFromDirectory($s.FullName,$zip,[IO.Compression.CompressionLevel]::Optimal,$true); Write-Host "Recovered folder: $($s.FullName)"; Write-Host "ZIP: $zip"; explorer.exe "/select,`"$zip`"" }
```

New session measurements unknown, no fabricated row. No existing files changed. Final confirmation and older outstanding transcripts pending. Full historical recovery not repeated.
