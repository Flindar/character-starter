# One command from code to a finished video with sound.
#   .\make.ps1 -Hero viking            result: viking.mp4, 6 seconds, 1080 x 1440
#   .\make.ps1 -Hero doctor -Samples 48
# Stopped halfway? Run the same line again, finished frames are kept. After changing heroes.py add -Fresh.
param([ValidateSet('viking', 'doctor')][string]$Hero = 'viking', [int]$Workers = 3, [int]$Samples = 24, [switch]$Fresh, [string]$Blender = '')
$ErrorActionPreference = 'Stop'; $sw = [Diagnostics.Stopwatch]::StartNew()
if (-not $Blender) { $Blender = (Get-Item "$env:ProgramFiles\Blender Foundation\Blender *\blender.exe" -ErrorAction SilentlyContinue | Select-Object -Last 1).FullName }
if (-not $Blender) { throw 'Blender not found, give its path with -Blender' }
if (-not (Get-Command ffmpeg -ErrorAction SilentlyContinue)) { throw 'ffmpeg not found, install it and open a new terminal' }
$work = "$PSScriptRoot\build\$Hero"; if ($Fresh -and (Test-Path "$work\frames")) { Remove-Item "$work\frames\*.png" -Confirm:$false }
$null = New-Item -ItemType Directory -Force "$work\frames"; Copy-Item "$PSScriptRoot\panel\index.html" $work -Force
'1/3 rendering 180 frames'
$p = 0..($Workers - 1) | ForEach-Object { $info = if ($_ -eq 0) { "--info `"$work`"" } else { '' }
  $q = Start-Process $Blender -ArgumentList "-b --factory-startup --python-exit-code 1 -P `"$PSScriptRoot\heroes.py`" -- --hero $Hero --out `"$work\frames`" --start $_ --step $Workers --samples $Samples $info" -PassThru -WindowStyle Hidden -RedirectStandardOutput "$work\log$_.txt" -RedirectStandardError "$work\err$_.txt"; $null = $q.Handle; $q }
$p | ForEach-Object { $_.WaitForExit() }
$have = @(Get-ChildItem "$work\frames" -Filter '????.png').Count; if ($have -ne 180) { throw "$have of 180 frames, see $work\err0.txt" }
"2/3 sound, $([int]$sw.Elapsed.TotalSeconds) s so far"
$cue = if ($Hero -eq 'viking') { 'strike,0.35,0.8,2.2' } else { 'fire,0.35,0.8,2.2' }
& "$PSScriptRoot\sound.ps1" -Out "$work\sound.wav" -Seconds 6 -Cues $cue -Typing ''
'3/3 panel and video'
& "$PSScriptRoot\render.ps1" -Page "$work\index.html" -Out "$PSScriptRoot\$Hero.mp4" -Seconds 6 -Audio "$work\sound.wav"
"DONE $Hero.mp4 in $([Math]::Round($sw.Elapsed.TotalMinutes, 1)) min"