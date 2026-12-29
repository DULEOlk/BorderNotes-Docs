# Dispatch 正式角色与 1A 地图兼容性

历史记录。2026-12-28 按用户最新要求暂停接入与画面测试。仅保存已完成的无画面记录。当前工作为 [DH 室外美术](../DH_release.md)。

2026-12-27 · MAP-BLOCKOUT-001 / DEMO-EXP-001

**可以在这份候选图上开发 1A 交互。** 城门、广场、委托所前间的移动和导航已通过。告示板和派遣桌是空间锚点，两者都没有返回正式可交互对象。尚未验证接取、派遣、日程或剧情。无新增正式玩法数据。

## 启动独立副本

- 工程在 [Saved/DF2_1A/Dispatch.uproject](../../../../../Saved/DF2_1A/Dispatch.uproject)。UE 5.6.1，关卡为 `/Game/Gate/Dispatch1A/L_Town1A`。双击工程仍会进入原主菜单，需在编辑器明确打开 [L_Town1A](../../../../../Saved/DF2_1A/Content/Gate/Dispatch1A/L_Town1A.umap)。
- 在原 Dispatch 根目录的 PowerShell 中任选下面一条。手动模式会禁用测试插件。后两条分别进行有画面和无画面的自动实走，均生成新日志。原项目 Saved 目录的存档未复制到副本。

```powershell
.\Saved\DF2_1A\RunTown.ps1 -Mode Manual
.\Saved\DF2_1A\RunTown.ps1 -Mode Rendered
.\Saved\DF2_1A\RunTown.ps1 -Mode Motion
```

## 核验标准

[Demo 设置](Audit/Demo.json) 和候选图均使用 BP_GameMods、BP_GamePlayerController 与 BP_PlayerCharacter。关卡只有一个引擎 PlayerStart，角色从其正下方落地，XY 偏差 0 厘米。角色实际胶囊半径 34、高 176 厘米，坡角 44.77°。该组合保留 Dispatch 正式参数。自动测试通过 [隔离插件](Plugins/PathProof/Source/PathProof/Private/PathProof.cpp) 向原有 Enhanced Input 的 IA_Move 和 IA_Look 发出输入。没有替换角色、移动组件、碰撞或运行时导航，也未传送。没有模拟实体键盘按键或执行交互键。

[固定步长复测](Audit/PawnC.log) 走过城门坡下、城门、广场、委托所外、入口、前间、告示板、派遣处、出门、返程广场、城门和离镇共 12 站，271.283 米，11/11 段 Recast 查询均为完整路径。[逐帧记录](Audit/PawnC/Movement.csv) 共 12,072 行，离地 0，最大相邻位移 4.60 厘米，终点离起点 14.57 厘米。[核算明细](Audit/PawnC/proof.json) 保留了未通过的交互项。固定步长结果不用于测帧率。导航可查到路径，未在该候选图运行正式 NPC。

## 坐标与交互缺口

下表使用 UE 世界厘米。主线脚底和朝向参数另见 [Anchors.csv](Audit/Route/Anchors.csv)，其中坐标为 Blender 米，转换为 (100X, −100Y, 100Z)，Yaw 取反。

| 对象 | 旧 Demo | 新地图 | 接入说明 |
|---|---|---|---|
| PlayerStart | (4078.38, 2994.62, 96.32) | (8400, −18400, 6587.16) | 保留坡下正式出生点。移除 DF2 另外三个测试出生点，未将旧图剧情出生坐标搬入 |
| 告示板 | 旧外部 Actor 约 (2210, 3160, 140) | 瞄准点 (2275.08, −9851.73, 7580) | 旧坐标是原 Actor 位置，新坐标是目视目标。需要重新对齐 BP_NoticeBoard 的 InteractionBox、观察镜头及三张 BP_QuestNotice 引用 |
| 派遣桌 | 未找到独立派遣桌 Actor | 瞄准点 (2574.40, −9174.15, 7518) | 现有委托 UI 需要有效目标 NPC 和可用委托。WritingDesk 用于撰写，保持原用途 |

原角色以 FirstPersonCamera 沿 Visibility 做 300 厘米、半径 8 厘米的球扫。固定步长实际命中 OfficeProps00，距告示和桌面目标分别 13.28、15.87 厘米。这里两个道具共用合批，不能靠这个 Actor 的名称分发不同交互。CurrentInteractActor 都为空。下一步应对齐告示交互组件，再确定派遣由哪位角色提供，复测提示、打开、退出和输入恢复。未修改告示、委托或人物数据。

## 导航与风险

1. [首次实走](Audit/PawnA.log) 的角色可走，但导航 0/11。[第一次静态烘焙后的复测](Audit/PawnB.log) 仍然失败，不能根据 Recast 对象存在或瓦片容量判断导航成立。
2. [重新烘焙](Audit/BakeB.log) 等待网格编译完成，将 20 个影响导航的实体重新登记后只在此图保存静态导航。烘焙调试输出中的瓦片边框计数不可靠。验收以加载保存后的候选图、11 次分段起终点投射和完整路径查询为准。改变碰撞或路线后需重新烘焙并复走。
3. 读取 Demo 时 [MapCheck 记录](Audit/MigrateD.log) 的 19 条报错均指向 /Game/Maps/Demo 的空间加载引用，未修改旧图。[独立候选装配](Audit/MigrateE.log) 返回 0 个错误。大网格复杂碰撞、原控制器的旧委托函数警告仍需关注。未测试完整主菜单切图、正式 NPC 或最终光照。切片以外的主工程通行性未获证明。

## 回退与恢复

- 退出副本，重新打开原 Dispatch 即可回退。默认地图仍为 L_MainMenu。无需撤销源码、配置或 DataAsset。独立副本位于 Saved，清理 Saved 前可复制整个 DF2_1A 到其他短路径。
- [校验记录](SourceCheck.json) 覆盖 3,275 个原文件、132 个 UE 依赖和 DF2 原冻结包。候选地图不引用 GateLab 或 PathProof 类。该目录保留了[独立地图文件](Content/Gate/Dispatch1A/L_Town1A.umap)与验证代码，供清理缓存后的恢复。
- 若副本已移除，另复制原 Dispatch 的 .uproject、Content、Config 和 Source 到空目录，再从 [DF2 冻结包](../DF2_GateLab_UE56.zip) 取 Content/Gate/SliceAssets，按原路径放入副本。将本目录下 Content/Gate/Dispatch1A 放入相同路径，按原项目编译。手动启动只需工程和地图。若要重跑自动验证，再复制本目录的 Plugins/PathProof、Audit/Route 和 RunTown.ps1 到副本并编译 DispatchEditor。保持包路径，勿导入 DF2 的 Config、GameMode 或其二进制模块。

