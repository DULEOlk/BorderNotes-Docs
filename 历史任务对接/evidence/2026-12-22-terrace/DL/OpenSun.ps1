# Open the actual Dispatch editor in the art-only candidate without changing startup maps.
param([ValidateSet('L_Headland','L_ClearDay','L_Coast','L_HighSun')][string]$Level='L_HighSun',
[string]$Engine='F:\Epic Games\games\UE_5.6\Engine')
$ErrorActionPreference='Stop'
$root=(Resolve-Path -LiteralPath (Join-Path $PSScriptRoot '..\..\..\..\..')).Path
$p=Join-Path $root 'Dispatch.uproject'
if(!(Test-Path -LiteralPath $p) -or !(Test-Path -LiteralPath (Join-Path $root "Content\FacetStudyDL\$Level.umap"))){throw 'Dispatch project or town map missing'}
$old=[Environment]::GetEnvironmentVariable('UE-LocalDataCachePath','Process')
try{
 [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath',"$root/Saved/TownArtReview/Cache",'Process')
 & (Join-Path $Engine 'Binaries\Win64\UnrealEditor.exe') $p "/Game/FacetStudyDL/$Level" -d3d11 -ddc=InstalledNoZenLocalFallback -NoAnalytics -NoP4 -NoLiveCoding
}finally{
 [Environment]::SetEnvironmentVariable('UE-LocalDataCachePath',$old,'Process')
}
