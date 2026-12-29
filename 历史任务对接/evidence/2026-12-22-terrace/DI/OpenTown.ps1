# Open the actual Dispatch editor in the art-only candidate without changing startup maps.
param([ValidateSet('L_CliffTown','L_DHReference','L_Paving')][string]$Level='L_CliffTown',
[string]$Engine='F:\Epic Games\games\UE_5.6\Engine')
$ErrorActionPreference='Stop'
$root=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..\..\..\..\..')).Path
$p=Join-Path $root 'Dispatch.uproject'
if(!(Test-Path -LiteralPath $p) -or !(Test-Path -LiteralPath (Join-Path $root "Content\Gate\Exterior\$Level.umap"))){throw 'Dispatch project or town map missing'}
$old=[Environment]::GetEnvironmentVariable('UE-LocalDataCachePath','Process')
try{
 [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath',"$root/Saved/TownArtReview/Cache",'Process')
 & (Join-Path $Engine 'Binaries\Win64\UnrealEditor.exe') $p "/Game/Gate/Exterior/$Level" -d3d11 -ddc=InstalledNoZenLocalFallback -NoAnalytics -NoP4 -NoLiveCoding
}finally{
 [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath',$old,'Process')
}
