# 海崖小镇 · 室外美术副本

使用 Unreal Engine 5.6.1 和 Windows x64。双击 GateLab.uproject，默认打开 /Game/Gate/SliceTownB/L_Slice。用编辑器的透视视口自由查看。这里没有引入 Dispatch 的玩法类，室内及家具不在本轮设计范围。

本机可在此目录用 PowerShell 打开编辑器，或用独立观察相机拍摄两套对照。其他电脑需把 -Engine 指向对应 UE 5.6 的 Engine 目录。首次打开请等待材质和网格编译完成。若另一台电脑提示二进制版本不匹配，可用相同引擎版本编译 GateLabEditor 的 Development Win64 配置。

```powershell
.\Run.ps1 -Mode Editor -Trial TownB
.\Run.ps1 -Mode Views -Trial TownB
.\District.ps1 -Trial TownB
```

后两行各拍 12 张 1440 × 810 的固定机位实景，输出至 Evidence 的新目录。使用 -Trial 02 可拍 DF2 对照。请依次执行，第二组会临时切换机位表并恢复。游戏模式只用于原有测试相机。

## 版本和回退

- 新地图在 Content/Gate/SliceTownB，新增网格、贴图和材质在 Content/Gate/ArtAssets。保留 DF2 的 Content/Gate/SliceAssets 作为共享依赖。
- 原版在 /Game/Gate/Slice02/L_Slice。在编辑器切换地图即可对照。建议对修改另存副本，不在主工程直接覆盖资产。
- 门窗、檐口、窗花、灯座与桥头装饰为独立批次。石作、市场和街边木车有阻挡，罗盘石和主阶细分使用原踏步的碰撞。QA_TownB.json 记录相对 DF2 增量的静态检查。没有新增角色或任务系统。
- 发布包不带引擎和缓存。ArtBaseline.json 为发布时每个文件的 SHA256。运行产生的缓存和临时文件不在清单中。
