param([string]$Label,[string]$File)
$ErrorActionPreference="Stop"
$bin='F:/Epic Games/games/UE_5.6/Engine/Binaries/Win64/UnrealEditor-Cmd.exe'
$root=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '../../../../..')).Path
$py=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot $File)).Path.Replace('\','/')
$log="$PSScriptRoot/$Label.log"
$opts=@("$root/Dispatch.uproject",'-run=pythonscript',"-script=$py",'-EnablePlugins=PythonScriptPlugin,EditorScriptingUtilities','-NullRHI','-ddc=InstalledNoZenLocalFallback','-unattended','-NoP4','-NoSound','-NoSplash','-NoCrashDialog','-NoLiveCoding','-NoSourceControl','-NoAnalytics','-NoAssetRegistryCache','-stdout','-FullStdOutLogOutput',"-abslog=$log")
[Environment]::SetEnvironmentVariable('UE-LocalDataCachePath',"$root/Saved/TownArtReview/Cache",'Process')
& $bin @opts *> "$PSScriptRoot/${Label}_stdout.log"
$code=$LASTEXITCODE
Get-Content -LiteralPath $log -Encoding utf8 | Select-String 'DS_|Python: Error|Fatal error:|Error: |Commandlet execution' | Select-Object -Last 28 | ForEach-Object {$_.Line}
exit $code