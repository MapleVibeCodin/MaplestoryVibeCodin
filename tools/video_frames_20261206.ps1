# Offline frame sampler for saved, user-permitted recordings (no capture, no game or input interface).
# Uses built-in Windows media APIs (WinRT MediaComposition); nothing installed. Writes small 24-bit BMP frames
# to a local folder outside the repository. Usage:
#   powershell -NoProfile -File tools\video_frames_20261206.ps1 -Video <mp4> -Out <dir> [-Hz 30] [-Width 160] [-Height 90]
param([Parameter(Mandatory)][string]$Video, [Parameter(Mandatory)][string]$Out,
      [double]$Hz = 30, [int]$Width = 160, [int]$Height = 90)
$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Runtime.WindowsRuntime
Add-Type -AssemblyName System.Drawing
$null = [Windows.Storage.StorageFile,Windows.Storage,ContentType=WindowsRuntime]
$null = [Windows.Media.Editing.MediaClip,Windows.Media.Editing,ContentType=WindowsRuntime]
$null = [Windows.Media.Editing.MediaComposition,Windows.Media.Editing,ContentType=WindowsRuntime]
$null = [Windows.Storage.Streams.IRandomAccessStream,Windows.Storage.Streams,ContentType=WindowsRuntime]
$asTask = [System.WindowsRuntimeSystemExtensions].GetMethods() | Where-Object {
    $_.Name -eq 'AsTask' -and $_.IsGenericMethodDefinition -and $_.GetGenericArguments().Count -eq 1 -and
    $_.GetParameters().Count -eq 1 -and $_.GetParameters()[0].ParameterType.IsGenericType -and
    $_.GetParameters()[0].ParameterType.GetGenericTypeDefinition().FullName -eq 'Windows.Foundation.IAsyncOperation`1'
} | Select-Object -First 1
function Await($op, [type]$t) { $task = $asTask.MakeGenericMethod($t).Invoke($null, @($op)); $task.Wait(); $task.Result }

$file = Await ([Windows.Storage.StorageFile]::GetFileFromPathAsync((Resolve-Path $Video).Path)) ([Windows.Storage.StorageFile])
$clip = Await ([Windows.Media.Editing.MediaClip]::CreateFromFileAsync($file)) ([Windows.Media.Editing.MediaClip])
$comp = [Windows.Media.Editing.MediaComposition]::new(); [void][System.Collections.Generic.ICollection[Windows.Media.Editing.MediaClip]].GetMethod('Add').Invoke($comp.Clips, @($clip))
$dur = $comp.Duration.TotalSeconds
New-Item -ItemType Directory -Force $Out | Out-Null
$n = [int][math]::Floor($dur * $Hz)
$sw = [Diagnostics.Stopwatch]::StartNew()
for ($i = 0; $i -lt $n; $i++) {
    $ts = [TimeSpan]::FromSeconds($i / $Hz)
    $s = Await ($comp.GetThumbnailAsync($ts, $Width, $Height, [Windows.Media.Editing.VideoFramePrecision]::NearestFrame)) ([Windows.Graphics.Imaging.ImageStream,Windows.Graphics.Imaging,ContentType=WindowsRuntime])
    $net = [System.IO.WindowsRuntimeStreamExtensions]::AsStreamForRead($s)
    try {
        $img = [Drawing.Image]::FromStream($net)
        try {
            $bmp = New-Object Drawing.Bitmap $img.Width, $img.Height, ([Drawing.Imaging.PixelFormat]::Format24bppRgb)
            $g = [Drawing.Graphics]::FromImage($bmp); $g.DrawImage($img, 0, 0, $img.Width, $img.Height); $g.Dispose()
            $bmp.Save((Join-Path $Out ('f{0:D5}.bmp' -f $i)), [Drawing.Imaging.ImageFormat]::Bmp); $bmp.Dispose()
        } finally { $img.Dispose() }
    } finally { $net.Dispose(); $s.Dispose() }
}
[Console]::WriteLine((@{video=(Split-Path $Video -Leaf); duration_s=[math]::Round($dur,3); hz=$Hz; frames=$n;
    width=$Width; height=$Height; extract_s=[math]::Round($sw.Elapsed.TotalSeconds,2)} | ConvertTo-Json -Compress))
