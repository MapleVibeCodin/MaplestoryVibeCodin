# Visible dialogue archive supplement — 2026-12-03

Prewrite remote main b588ac24bbb705d8623ba009da12f626c1e0a283 verified independently by branch and ref. Append-only. User-visible prose and code transcribed below; original citation widgets are represented by their reference IDs, and UI formatting is not an exact serialization. Credentials and personally identifying details excluded. Original source citations are not independently reverified in this archiving turn. Maintenance estimates remain estimates, not new verification.

Coverage: maintenance exchange and most recent API troubleshooting exchange, including user console logs with credential redaction, plus current archive request. Earlier 50-item fundamental comparison, Slime Stick retrieval exchange, full uploaded third-party developer documentation and earlier API credential-containing messages are not fully reproduced here. Prior summary files remain unchanged. No private API keys retained. No claim of exhaustive transcript recovery.

## Maintenance exchange

USER:
when is next maintnence

ASSISTANT:
The next planned **MapleStory Classic World maintenance is Wednesday, December 9, 2026.** Nexon's Cash Shop announcement confirms that the discounted Regular Store Permit sale ends when maintenance begins that day. [turn893541search17]

Today's December 3 maintenance is for regular MapleStory only. **Classic World will not be affected.** [turn893541search8]

| December 9 maintenance | Taiwan time |
|---|---|
| Estimated start | 9–11 PM, December 9 |
| Estimated duration | 3–6 hours |
| Official start/end time | Not announced yet |

### Potential new content
- Guild system
- Happyville Christmas area
- Forgotten Hollow Party Quest (reported Lv. 41+)

These features were reportedly discussed at MapleStory Fest but are not yet confirmed in written patch notes. [turn237964view0]

You should be able to play uninterrupted tonight.

USER:
double check

ASSISTANT:
Double-checked against Nexon's **December 2 Cash Shop announcement**, Steam announcements, and Classic World maintenance trackers.

**The next planned Classic World maintenance is Wednesday, December 9, 2026.** [turn478465search2, turn478465search0]

| Maintenance details | Taiwan time |
|---|---|
| Date | Wednesday, December 9 |
| Estimated start | 9–11 PM |
| Official start time | Not announced |
| Official duration | Not announced |

### December 3 maintenance

Nexon's announcement explicitly states:

> MapleStory Classic World will not be affected.

Regular MapleStory will undergo maintenance from **11 PM December 3 to 4 AM December 4, Taiwan time**. Classic World is excluded. [turn879773search4]

### December 9 expected content

- Guild system
- Happyville Christmas area
- Forgotten Hollow Party Quest (Level 41+)

These were reported from MapleStory Fest, but final patch notes are not available yet. [turn478465view0]

**You can continue playing Classic World tonight.** No scheduled Classic World downtime before December 9 was found. The estimated December 9 start time is based on previous maintenance schedules, not an official announcement.

## API troubleshooting

USER:
ok what was the api command for me? i refreshed it. i need it quick retrieval for 30 days.

ASSISTANT:
Paste this single command into **PowerShell**. Enter your refreshed API key when prompted. It requests Slime Stick's last 30 days of historical data and copies the JSON response to your clipboard.

```powershell
$key = (New-Object System.Net.NetworkCredential('', (Read-Host 'Enter HeneFM API key' -AsSecureString))).Password; $data = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/items/1702130/history?days=30' -Headers @{Authorization="Bearer $key"} -UserAgent 'NXResearch/1.0'; $json = $data | ConvertTo-Json -Depth 100; $json | Set-Clipboard; $json
```

It retrieves daily asking prices, sold prices, sales volume, price ranges and listing observations.

**Important:** Your refreshed key must start with `hfm_app_` and have `history` permission. A regular `hfm_` personal key will return a 404 for this endpoint. [turn504127view0]

Paste the resulting JSON here. No need to share your new API key.

USER:
PS C:\windows\system32> $key = (New-Object System.Net.NetworkCredential('', (Read-Host 'Enter HeneFM API key' -AsSecureString))).Password; $data = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/items/1702130/history?days=30' -Headers @{Authorization="Bearer $key"} -UserAgent 'NXResearch/1.0'; $json = $data | ConvertTo-Json -Depth 100; $json | Set-Clipboard; $json
Enter HeneFM API key: *
Invoke-RestMethod : Specified value has invalid Control characters.
Parameter name: value
At line:1 char:124
+ ... rd; $data = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/items/1 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (:) [Invoke-RestMethod], ArgumentException
    + FullyQualifiedErrorId : System.ArgumentException,Microsoft.PowerShell.Commands.InvokeRestMethodCommand

PS C:\windows\system32>

ASSISTANT:
Your API key likely contains an invisible newline or control character from copying and pasting. The request failed before reaching HeneFM.

**Use this corrected single PowerShell command.** It automatically removes whitespace and control characters from the key:

```powershell
$key = ((New-Object System.Net.NetworkCredential('', (Read-Host 'Enter HeneFM API key' -AsSecureString))).Password -replace '[\s\p{C}]','').Trim(); $ErrorActionPreference = 'Stop'; $data = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/items/1702130/history?days=30' -Headers @{Authorization="Bearer $key"} -UserAgent 'NXResearch/1.0'; $json = $data | ConvertTo-Json -Depth 100; $json | Set-Clipboard; $json
```

Enter your refreshed key and press Enter. If successful, the complete JSON response will automatically be copied to your clipboard.

If you receive a 403 or 404 instead, that indicates a separate access or endpoint issue rather than the control-character error.

USER:
+ ... rd; $data = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/items/1 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : NotSpecified: (:) [Invoke-RestMethod], ArgumentException
    + FullyQualifiedErrorId : System.ArgumentException,Microsoft.PowerShell.Commands.InvokeRestMethodCommand

PS C:\windows\system32> $key = ((New-Object System.Net.NetworkCredential('', (Read-Host 'Enter HeneFM API key' -AsSecureString))).Password -replace '[\s\p{C}]','').Trim(); $ErrorActionPreference = 'Stop'; $data = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/items/1702130/history?days=30' -Headers @{Authorization="Bearer $key"} -UserAgent 'NXResearch/1.0'; $json = $data | ConvertTo-Json -Depth 100; $json | Set-Clipboard; $json
Enter HeneFM API key: *
Invoke-RestMethod : The remote server returned an error: (401) Unauthorized.
At line:1 char:190
+ ... p'; $data = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/items/1 ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : InvalidOperation: (System.Net.HttpWebRequest:HttpWebRequest) [Invoke-RestMethod], WebExc
   eption
    + FullyQualifiedErrorId : WebCmdletWebResponseException,Microsoft.PowerShell.Commands.InvokeRestMethodCommand

PS C:\windows\system32>

ASSISTANT:
The control-character error is fixed. **401 Unauthorized means HeneFM is now receiving the request but rejecting the API key.**

The single `*` shown during entry suggests PowerShell may not be receiving your entire key when pasting.

Copy your refreshed API key to your clipboard, then run this single PowerShell command. It bypasses the secure-input prompt, verifies authentication and attempts the 30-day retrieval.

```powershell
& { $ErrorActionPreference = 'Stop'; $key = ((Get-Clipboard -Raw) -replace '[\s\p{C}]','').Trim(); if ($key -notmatch '^hfm_(app_)?[A-Za-z0-9_-]{20,}$') { throw 'Clipboard does not contain a valid-looking HeneFM API key' }; $headers = @{Authorization="Bearer $key"}; $me = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/me' -Headers $headers -UserAgent 'NXResearch/1.0'; Write-Host "Authentication successful. Key type: $($me.kind)" -ForegroundColor Green; $data = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/items/1702130/history?days=30' -Headers $headers -UserAgent 'NXResearch/1.0'; $json = $data | ConvertTo-Json -Depth 100; $json | Set-Clipboard; $json }
```

**Possible results:**

- **Authentication successful:** Your key works.
- **401:** Key is invalid or revoked.
- **404 after successful authentication:** Your key lacks historical-data permission.
- **JSON output:** Successful retrieval, automatically copied to your clipboard.

I've verified these error codes against [HeneFM's official API documentation](https://henefm.com/developers). [turn387584view0]

The command does not print your secret key.

USER:
PS C:\windows\system32> & { $ErrorActionPreference = 'Stop'; $key = ((Get-Clipboard -Raw) -replace '[\s\p{C}]','').Trim(); if ($key -notmatch '^hfm_(app_)?[A-Za-z0-9_-]{20,}$') { throw 'Clipboard does not contain a valid-looking HeneFM API key' }; $headers = @{Authorization="Bearer $key"}; $me = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/me' -Headers $headers -UserAgent 'NXResearch/1.0'; Write-Host "Authentication successful. Key type: $($me.kind)" -ForegroundColor Green; $data = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/items/1702130/history?days=30' -Headers $headers -UserAgent 'NXResearch/1.0'; $json = $data | ConvertTo-Json -Depth 100; $json | Set-Clipboard; $json }
Clipboard does not contain a valid-looking HeneFM API key
At line:1 char:156
+ ... ]{20,}$') { throw 'Clipboard does not contain a valid-looking HeneFM  ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : OperationStopped: (Clipboard does ... HeneFM API key:String) [], RuntimeException
    + FullyQualifiedErrorId : Clipboard does not contain a valid-looking HeneFM API key

PS C:\windows\system32>

ASSISTANT:
The problem is that copying my PowerShell command **overwrote the API key in your clipboard**. The command was reading itself instead of your key.

I've corrected the sequence so PowerShell prompts you to copy the key **after** the command starts running.

**1. Copy and run this entire command first:**

```powershell
& { $ErrorActionPreference = 'Stop'; [void](Read-Host 'NOW copy your HeneFM API key, return here, and press Enter'); $key = ((Get-Clipboard -Raw) -replace '[\s\p{C}]','').Trim(); if ($key -notmatch '^hfm_(app_)?[A-Za-z0-9_-]{20,}$') { throw 'Invalid key format in clipboard' }; $headers = @{Authorization="Bearer $key"}; $me = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/me' -Headers $headers -UserAgent 'NXResearch/1.0'; Write-Host "Authenticated. Key type: $($me.kind)" -ForegroundColor Green; if ($me.kind -ne 'app' -or $me.app.scopes -notcontains 'history') { throw 'Key works but does not have history permission' }; $data = Invoke-RestMethod -Uri 'https://henefm.com/api/v2/items/1702130/history?days=30' -Headers $headers -UserAgent 'NXResearch/1.0'; $json = $data | ConvertTo-Json -Depth 100; $json | Set-Clipboard; $json }
```

**2. Once PowerShell displays `NOW copy your HeneFM API key`:**

- Go to HeneFM and copy your refreshed key.
- Return to PowerShell.
- Press Enter. Do not paste anything.

**3. Send me the resulting output.**

This also verifies whether your key has the required historical-data permission before requesting the 30-day dataset. Personal keys cannot access that endpoint. [turn336566search0]

USER (console output excerpt, credential redacted; escaped markdown formatting and repeated command omitted):
NOW copy your HeneFM API key, return here, and press Enter: [REDACTED API KEY]
Authenticated. Key type: personal
Key works but does not have history permission
At line:1 char:571
+ ... history') { throw 'Key works but does not have history permission' }; ...
+                 ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
    + CategoryInfo          : OperationStopped: (Key works but d...tory permission:String) [], RuntimeException
    + FullyQualifiedErrorId : Key works but does not have history permission

PS C:\windows\system32>

ASSISTANT:
**Your API key is working correctly now.** Authentication succeeded, but HeneFM identified it as a personal key without historical-data permissions.

This is no longer a PowerShell problem. Refreshing or regenerating a personal key will not grant access to the historical endpoint.

## What you need instead

**Personal API key — authenticated**
Current prices, listings, sellers and 24-hour sales.

**Application API key — approval required**
Historical prices and sales for up to 90 days.

Apply for an application key through the [HeneFM account page](https://henefm.com/account). Request the `history` and `prices` permissions for legitimate historical market research. HeneFM requires approved apps to run on their own server and does not approve flipping or deal-finding tools. [turn977822view0]

## Working command for your existing personal key

This retrieves the current Slime Stick market data using the authenticated key already in your PowerShell session:

```powershell
Invoke-RestMethod -Uri 'https://henefm.com/api/v2/items/1702130/price' -Headers @{Authorization="Bearer $key"} -UserAgent 'NXResearch/1.0' | ConvertTo-Json -Depth 100
```

However, **there is no command that grants your personal key 30-day history access.** That permission must come from HeneFM.

Also, your new key appeared in the console transcript you pasted here. Rotate it again for security, and don't paste it into future chat messages.

## Current archive request

USER:
nice, now is this all copy pasted into our github verbatum?

ASSISTANT (first visible portion):
Not entirely. The research findings and methodology were saved to GitHub, but several entries are structured summaries rather than word-for-word transcripts.

The complete visible dialogue, including the API troubleshooting and maintenance verification, has not yet been archived verbatim. API credentials must also be excluded from the public repository.

## Continuation pointers

- checkpoints/2026-12-03-black-friday-50-fundamental-coverage-audit.md
- checkpoints/2026-12-02-black-friday-all-50-market-audit.csv
- checkpoints/2026-12-03-henefm-indexed-history-recovery-supplement.md
- checkpoints/2026-12-03-nx-item-report-standard-and-research-index.md

Open gap: complete visible transcript of prior Slime Stick and all-50 response, exact UI markup, uploaded API documentation (link instead: https://henefm.com/developers), and any older inaccessible dialogue. No full repository recovery or new market research performed in this archive turn.
