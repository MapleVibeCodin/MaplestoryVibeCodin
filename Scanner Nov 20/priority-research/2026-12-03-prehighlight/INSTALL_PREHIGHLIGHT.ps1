# Additive repair: desktop only. Preserve priority extension, configs and archives.
$ErrorActionPreference='Stop'
$dir=(Get-Content "$env:LOCALAPPDATA\FM_Rush\install_path.txt" -Raw).Trim()
$dir=(Resolve-Path -LiteralPath $dir).Path
$python=Join-Path $dir '.venv\Scripts\python.exe'
if(!(Test-Path -LiteralPath $python) -or !(Test-Path -LiteralPath (Join-Path $dir 'fm_rush.py'))){throw 'Existing FM Rush installation required'}
$stage=Join-Path $env:TEMP ('FM_Rush_Preflight_'+[guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $stage | Out-Null
Copy-Item -Path (Join-Path $dir '*.py') -Destination $stage
$root='https://raw.githubusercontent.com/MapleVibeCodin/MaplestoryVibeCodin'
$preview="$root/ae887dce78bd16703439dc71a182e709c9a3181f/Scanner%20Nov%2020/priority-research/2026-12-03-prehighlight"
$manual="$root/9a9b365d522479840df6730f978a1bd04ff91e53/Scanner%20Nov%2020/priority-research/2026-12-03-manual-selection"
$files=@{'fm_rush.py'="$preview/fm_rush.py";'shop_pin.py'="$preview/shop_pin.py";'test_inventory_hover.py'="$preview/test_inventory_hover.py";'deal_archive.py'="$manual/deal_archive.py";'test_auto_lock.py'="$manual/test_auto_lock.py"}
$blobs=@{'fm_rush.py'='6c19449934e9ef6e31053627dd16398041a56544';'shop_pin.py'='705cef7878708c2d46419a3f2fe3f9fb35eee1a7';'test_inventory_hover.py'='002b7d0b6e607832afff71abab77f2ec9ff00355';'deal_archive.py'='0a4a7ca7f52a0d1d90e6ae58c3edfa197fb3ab14';'test_auto_lock.py'='185f305ea7f36956c1e219da021e10c7e9c9cf4c'}
foreach($f in $files.Keys){
  $dest=Join-Path $stage $f
  Invoke-WebRequest -UseBasicParsing $files[$f] -OutFile $dest
  $bytes=[IO.File]::ReadAllBytes($dest)
  $header=[Text.Encoding]::ASCII.GetBytes("blob $($bytes.Length)"+[char]0)
  $sha=[Security.Cryptography.SHA1]::Create()
  try{$hash=([BitConverter]::ToString($sha.ComputeHash([byte[]]($header+$bytes)))).Replace('-','').ToLowerInvariant()}finally{$sha.Dispose()}
  if($hash -ne $blobs[$f]){throw "Git blob mismatch: $f. Installation unchanged."}
}
& $python -c "import pathlib,sys; [compile(p.read_bytes(),str(p),'exec') for p in pathlib.Path(sys.argv[1]).glob('*.py')]" $stage
if($LASTEXITCODE -ne 0){throw 'Compilation failed. Installation unchanged.'}
$tests=@('test_vision_guard.py','test_vision_geometry.py','test_performance_recorder.py','test_pointer_latency.py','test_auto_lock.py','test_prior_shop_placements.py','test_inventory_hover.py','test_shop_screenshot.py')
foreach($t in $tests){
  Write-Host "Running $t" -ForegroundColor Cyan
  & $python (Join-Path $stage $t)
  if($LASTEXITCODE -ne 0){throw "Regression failed: $t. Installation unchanged."}
}
$backup=Join-Path $dir ('backup_prehighlight_'+[guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $backup | Out-Null
foreach($f in $files.Keys){Copy-Item -LiteralPath (Join-Path $dir $f) -Destination $backup}
# Only stop the scanner whose executable or script path belongs to this installation.
$targets=@(Get-CimInstance Win32_Process | Where-Object {
  $_.Name -match '^python(w)?\.exe$' -and $_.CommandLine -match '(?i)fm_rush\.py' -and
  (($_.ExecutablePath -and $_.ExecutablePath.StartsWith($dir+'\',[StringComparison]::OrdinalIgnoreCase)) -or
   ($_.CommandLine -and $_.CommandLine.IndexOf($dir+'\fm_rush.py',[StringComparison]::OrdinalIgnoreCase) -ge 0))
})
foreach($p in $targets){
  if(Get-Process -Id $p.ProcessId -ErrorAction SilentlyContinue){
    Stop-Process -Id $p.ProcessId -Force
    Wait-Process -Id $p.ProcessId -Timeout 5 -ErrorAction SilentlyContinue
    if(Get-Process -Id $p.ProcessId -ErrorAction SilentlyContinue){throw 'Scanner did not stop. Installation unchanged.'}
  }
}
try{
  foreach($f in $files.Keys){Copy-Item -LiteralPath (Join-Path $stage $f) -Destination (Join-Path $dir $f) -Force}
}catch{
  foreach($f in $files.Keys){Copy-Item -LiteralPath (Join-Path $backup $f) -Destination (Join-Path $dir $f) -Force}
  throw
}
Start-Process -FilePath (Join-Path $dir 'START_FM_RUSH.bat') -WorkingDirectory $dir
Write-Host "MANUAL LOCK + PREHIGHLIGHT INSTALLED. Backup: $backup" -ForegroundColor Green
Write-Host 'Priority browser extension unchanged. Verify title: FM Rush v24.63.6 - Manual lock + Prehighlight.'
