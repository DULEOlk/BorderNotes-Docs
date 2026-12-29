# Explicit isolated photo mode. Executes only when this script is invoked.
[CmdletBinding()]
param(
 [Parameter(Mandatory=$true)]
 [ValidateSet('/Game/SolsticeDM/L_SeaGlass','/Game/SolsticeDM/L_Matte','/Game/SolsticeDM/L_Probe','/Game/FacetStudyDL/L_Headland','/Game/FacetStudyDL/L_Coast','/Game/FacetStudyDL/L_ClearDay','/Game/FacetStudyDL/L_HighSun')]
 [string] $Level,
 [Parameter(Mandatory=$true)][string] $TownFrames,
 [string] $Project='F:\Epic Games\Unreal Projects\Dispatch\Dispatch.uproject',
 [string] $Engine='F:\Epic Games\games\UE_5.6\Engine',
 [ValidateRange(1,3000)][int]$Warm=35,
 [ValidateRange(2,10000)][int]$Count=60,
 [switch]$CheckOnly
)
$ErrorActionPreference='Stop'
$projectFile=(Resolve-Path -LiteralPath $Project).Path
$projectRoot=Split-Path -Parent $projectFile
$pluginBase=Join-Path $projectRoot 'Saved\DM_Meter\Plugins\TownCamera'
$plugin=(Resolve-Path -LiteralPath (Join-Path $pluginBase 'TownCamera.uplugin')).Path.Replace('\','/')
$bin=(Resolve-Path -LiteralPath (Join-Path $Engine 'Binaries\Win64\UnrealEditor-Cmd.exe')).Path
$out=(Resolve-Path -LiteralPath $TownFrames).Path.Replace('\','/').TrimEnd('/')
$log=($out+'/Runtime.log')
$mapFile=Join-Path $projectRoot ($Level.Replace('/Game/','Content/')+'.umap')
$mode=$Level+'?game=/Script/TownCamera.TownPhotoMode'
if(!(Test-Path -LiteralPath $mapFile -PathType Leaf)){ throw "Missing exterior map $mapFile" }
$meta=Get-Content -Raw -LiteralPath (Join-Path $pluginBase 'Binaries\Win64\UnrealEditor.modules') | ConvertFrom-Json
$main=Get-Content -Raw -LiteralPath (Join-Path $projectRoot 'Binaries\Win64\UnrealEditor.modules') | ConvertFrom-Json
if($meta.BuildId -ne $main.BuildId -or !$meta.Modules.TownCamera){throw 'The compiled camera module is not for the project engine build.'}
if(!(Test-Path -LiteralPath (Join-Path $pluginBase ('Binaries\Win64\'+$meta.Modules.TownCamera)))){throw 'Missing compiled camera DLL.'}
$lines=@(Get-Content -Encoding UTF8 -LiteralPath ($out+'/Views.csv') | Where-Object {$_ -match '^\s*[^#\s]'})
if(!$lines.Count){throw 'Supply nonempty Views.csv with no header.'}
$names=@()
foreach($line in $lines){
    $parts=$line.Split(',')
    $name=$parts[0].Trim()
    if($parts.Count -ne 8 -or $name -notmatch '^[A-Za-z0-9_-]+$' -or $names -contains $name){throw "Invalid or duplicate view $line"}
    $names+=$name
}
foreach($f in @('Runtime.log','Frames.csv','ViewsMeasured.csv')+@($names | ForEach-Object { $_+'.png' })){
    if(Test-Path -LiteralPath ($out+'/'+$f)){throw "Output exists $f. Please select a new output folder."}
}
$opts=@(
 $projectFile,$mode,'-game',"-PLUGIN=$plugin",'-EnablePlugins=TownCamera',"-TownFrames=$out","-TownWarm=$Warm","-TownCount=$Count",
 '-ResX=1600','-ResY=900','-ForceRes','-windowed','-RenderOffscreen','-d3d11','-NoVSync','-NoTextureStreaming',
 '-ddc=InstalledNoZenLocalFallback','-NoSound','-NoScreenMessages','-Unattended','-NoSplash','-NoLiveCoding',
 '-NoPause','-NoP4','-NoSourceControl','-NoAnalytics','-NoCrashDialog','-NoAssetRegistryCache',"-abslog=$log",'-stdout','-FullStdOutLogOutput'
)
if($CheckOnly){
    Write-Output "TC_CHECK_OK BuildId=$($meta.BuildId) views=$($names.Count) plugin=$plugin map=$mode out=$out"
    return
}
$old=[Environment]::GetEnvironmentVariable('UE-LocalDataCachePath','Process')
try{
    [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath',"$projectRoot/Saved/TownArtReview/Cache",'Process')
    & $bin @opts *> ($out+'/Console.log')
    $code=$LASTEXITCODE
}finally{
    [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath',$old,'Process')
}
$messages=Get-Content -LiteralPath $log -Encoding UTF8
$messages | Select-String 'TC_(BEGIN|WORLD|SAMPLE|IMAGE|END|POSE_MISMATCH)'
if($code -ne 0 -or !($messages -match 'TC_END status=PASS') -or ($messages -match 'Failed to compile Material|Fatal error:|Missing or incompatible module')){throw "Capture did not finish cleanly. Review $log"}
$summary=@(Import-Csv -LiteralPath ($out+'/ViewsMeasured.csv'))
$samples=@(Import-Csv -LiteralPath ($out+'/Frames.csv'))
if($summary.Count -ne $names.Count -or $samples.Count -ne $Count*$names.Count){throw 'Incomplete data.'}
foreach($name in $names){
 $r=@($summary|Where-Object {$_.view -eq $name})
 $times=@($samples|Where-Object {$_.view -eq $name})
 if($r.Count -ne 1 -or $times.Count -ne $Count -or [int]$r[0].pixels_x -ne 1600 -or [int]$r[0].pixels_y -ne 900){throw "Incomplete capture $name"}
 $path=$out+'/'+$name+'.png'
 $bytes=[IO.File]::ReadAllBytes($path)
 if($bytes.Length -lt 512 -or $bytes[16] -ne 0 -or $bytes[17] -ne 0 -or $bytes[18] -ne 6 -or $bytes[19] -ne 64 -or $bytes[20] -ne 0 -or $bytes[21] -ne 0 -or $bytes[22] -ne 3 -or $bytes[23] -ne 132){throw "Unexpected PNG size $path"}
}
Write-Output "TC_CAPTURE_OK $($names.Count) images and $($samples.Count) frame times at $out"
