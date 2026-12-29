# Explicit isolated photo mode. Executes only when this script is invoked.
[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)]
 [ValidatePattern('^/Game/[A-Za-z0-9_]+(/[A-Za-z0-9_]+)*$')]
 [string] $Level,
 [Parameter(Mandatory=$true)][string] $TownFrames,
 [string] $Project='F:\Epic Games\Unreal Projects\Dispatch\Dispatch.uproject',
 [string] $Engine='F:\Epic Games\games\UE_5.6\Engine',
 [ValidateRange(1,3000)][int]$Warm=70,
 [ValidateRange(2,10000)][int]$Count=360,
 [switch]$CheckOnly
)
$ErrorActionPreference='Stop'
$projectFile=(Resolve-Path -LiteralPath $Project).Path
$projectRoot=Split-Path -Parent $projectFile
$pluginBase=Join-Path $projectRoot 'Saved\DN_Motion\Plugins\TownCamera'
$plugin=(Resolve-Path -LiteralPath (Join-Path $pluginBase 'TownCamera.uplugin')).Path.Replace('\','/')
$bin=(Resolve-Path -LiteralPath (Join-Path $Engine 'Binaries\Win64\UnrealEditor-Cmd.exe')).Path
$out=$ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($TownFrames).Replace('\','/').TrimEnd('/')
$log=($out+'/Runtime.log')
$mapFile=Join-Path $projectRoot ($Level.Replace('/Game/','Content/')+'.umap')
$mode=$Level+'?game=/Script/TownCamera.TownPhotoMode'
if(!(Test-Path -LiteralPath $mapFile -PathType Leaf)){ throw "Missing exterior map $mapFile" }
$meta=Get-Content -Raw -LiteralPath (Join-Path $pluginBase 'Binaries\Win64\UnrealEditor.modules') | ConvertFrom-Json
$main=Get-Content -Raw -LiteralPath (Join-Path $projectRoot 'Binaries\Win64\UnrealEditor.modules') | ConvertFrom-Json
if($meta.BuildId -ne $main.BuildId -or !$meta.Modules.TownCamera){throw 'The compiled camera module is not for the project engine build.'}
if(!(Test-Path -LiteralPath (Join-Path $pluginBase ('Binaries\Win64\'+$meta.Modules.TownCamera)))){throw 'Missing compiled camera DLL.'}
$source=Join-Path $PSScriptRoot 'Views.csv'
$target=$out+'/Views.csv'
if(Test-Path -LiteralPath $target){
 $given=@(Get-Content -LiteralPath $target -Encoding utf8)
 if(($given -join '|') -cne ((Get-Content -LiteralPath $source -Encoding utf8) -join '|')){throw 'Use the four regional reference poses or leave the output directory empty.'}
}
$lines=@(Get-Content -Encoding UTF8 -LiteralPath $source | Where-Object {$_ -match '^\s*[^#\s]'})
if($lines.Count -ne 4){throw 'Supply nonempty Views.csv with no header.'}
$names=@()
foreach($line in $lines){
    $parts=$line.Split(',')
    $name=$parts[0].Trim()
    if($parts.Count -ne 8 -or $name -notmatch '^[A-Za-z0-9_-]+$' -or $names -contains $name){throw "Invalid or duplicate view $line"}
    $names+=$name
}
foreach($f in @('Runtime.log','Console.log','Frames.csv','ViewsMeasured.csv','Trajectory.csv','Verification.json')+@($names | ForEach-Object { $_+'.png'; $_+'_Start.png' })){
    if(Test-Path -LiteralPath ($out+'/'+$f)){throw "Output exists $f. Please select a new output folder."}
}
$opts=@(
 $projectFile,$mode,'-game',"-PLUGIN=$plugin",'-EnablePlugins=TownCamera','-TownMotion',"-TownFrames=$out","-TownWarm=$Warm","-TownCount=$Count",
 '-ResX=1600','-ResY=900','-ForceRes','-windowed','-RenderOffscreen','-d3d11','-NoVSync','-NoTextureStreaming',
 '-ddc=InstalledNoZenLocalFallback','-NoSound','-NoScreenMessages','-Unattended','-NoSplash','-NoLiveCoding',
 '-NoPause','-NoP4','-NoSourceControl','-NoAnalytics','-NoCrashDialog','-NoAssetRegistryCache',"-abslog=$log",'-stdout','-FullStdOutLogOutput'
)
if($CheckOnly){
    Write-Output "DN_MOTION_CHECK_OK BuildId=$($meta.BuildId) views=$($names.Count) plugin=$plugin map=$mode out=$out"
    return
}
if(!(Test-Path -LiteralPath $out -PathType Container)){New-Item -ItemType Directory -Path $out|Out-Null}
if(!(Test-Path -LiteralPath $target)){Copy-Item -LiteralPath $source -Destination $target}
$old=[Environment]::GetEnvironmentVariable('UE-LocalDataCachePath','Process')
try{
    [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath',"$projectRoot/Saved/TownArtReview/Cache",'Process')
    & $bin @opts *> ($out+'/Console.log')
    $code=$LASTEXITCODE
}finally{
    [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath',$old,'Process')
}
$messages=Get-Content -LiteralPath $log -Encoding UTF8
$messages | Select-String 'TC_(BEGIN|WORLD|MOTION|TRACK|PERF|SAMPLE|IMAGE|END|POSE_MISMATCH)'
if($code -ne 0 -or !($messages -match 'TC_END status=PASS') -or ($messages -match 'Failed to compile Material|Fatal error:|Missing or incompatible module')){throw "Capture did not finish cleanly. Review $log"}
& python -X utf8 (Join-Path $PSScriptRoot 'Verify.py') $out --count $Count --warm $Warm --save
if($LASTEXITCODE -ne 0){throw "Check raw CSV, screenshots, and $log"}
Write-Output "DN_MOTION_OK map=$Level count=$Count warm=$Warm output=$out"
