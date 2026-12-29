param(
 [ValidateSet('Walk','Spur','Manual','Editor')][string]$Mode='Walk',
 [ValidatePattern('^[0-9A-Za-z_]+$')][string]$Label='',
 [string]$Engine='F:\Epic Games\games\UE_5.6\Engine'
)
$ErrorActionPreference='Stop'
$project=Join-Path $PSScriptRoot 'GateLab.uproject'
$map='/Game/Gate/StoneC/L_DayRails'
$bin=Join-Path $Engine 'Binaries\Win64'
if (!(Test-Path -LiteralPath $project) -or !(Test-Path -LiteralPath (Join-Path $PSScriptRoot 'Content\Gate\StoneC\L_DayRails.umap'))) {throw 'StoneC map is missing.'}
if ($Mode -eq 'Editor') {
 & (Join-Path $bin 'UnrealEditor.exe') $project $map -ddc=GateLabLocal -NoP4 -NoLiveCoding -NoAnalytics
 return
}
$opts=@($project,$map,'-game','-ResX=1440','-ResY=810','-windowed','-ForceRes','-d3d11','-NoVSync','-NoScreenMessages','-NoPause','-NoSplash','-RouteEnd=155','-GateEV=0.1','-NoP4','-NoSound','-NoCrashDialog','-NoLiveCoding','-NoSourceControl','-ddc=GateLabLocal','-NoAnalytics','-NoAssetRegistryCache','-NoTextureStreaming')
if ($Mode -eq 'Manual') {
 & (Join-Path $bin 'UnrealEditor.exe') @opts
 return
}
if (!$Label) {$Label=$Mode+'_'+(Get-Date -Format 'yyyyMMdd_HHmmss')}
$base=Join-Path $PSScriptRoot 'Evidence'
$log=Join-Path $base ($Label+'.log')
$report=Join-Path $base $Label
if ((Test-Path -LiteralPath $log) -or (Test-Path -LiteralPath $report)) {throw 'Choose a new report label.'}
$opts+=@('-GateAudit','-GateRail','-GateSpur','-RenderOffscreen','-unattended',"-GateReport=$Label","-abslog=$log",'-stdout','-FullStdOutLogOutput')
if ($Mode -eq 'Spur') {$opts+='-GateSpurWalk'}
& (Join-Path $bin 'UnrealEditor-Cmd.exe') @opts *> (Join-Path $base ($Label+'_stdout.log'))
$rc=$LASTEXITCODE
$lines=Get-Content -LiteralPath $log -Encoding UTF8
$lines | Select-String 'GATE_(RESULT|TIMING|SPUR|FLOOR|STONE_SIDE|BEGIN|RUNTIME_MESH|RAIL_)'
if (!($lines -match 'GATE_RAIL_CONTROL blockers=1 knownCrossing=1') -or !($lines -match 'GATE_RAIL_TRACK .* overlaps=0')) {throw "Railing collision failed. See $log."}
if ($rc -ne 0 -or !($lines -match 'GATE_RESULT status=PASS') -or !($lines -match 'GATE_TIMING') -or ($lines -match 'Failed to compile Material|Fatal error:')) {throw "UE run failed. See $log."}
if ((Get-ChildItem -LiteralPath $report -File -Filter '*.png').Count -ne 8) {throw 'Incomplete screenshot set.'}
if (!(Test-Path -LiteralPath (Join-Path $report 'movement.csv'))) {throw 'Missing movement data.'}
Write-Output "GATELAB_VERIFIED $report"
