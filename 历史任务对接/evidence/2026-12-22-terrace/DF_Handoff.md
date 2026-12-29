# 山海小镇 · 1A 地图交接

2026-12-27　｜　MAP-BLOCKOUT-001 · DEMO-EXP-001　｜　独立开发候选 Slice02

[分区与实走回放](DF_review.html)　·　[UE 全景](CD_UE/Evidence/Release02/10_Island.png)　·　[Blender 总览](DF1_overview.jpg)　·　[运行说明](DF2_Play/README.md)　·　[校验明细](DF_verification.json)

## 从这里继续

使用 [解出的 UE 工程](DF2_Play/GateLab.uproject)，默认进入 /Game/Gate/Slice02/L_Slice。UE 5.6.1、Win64。编辑器 Play 或手动模式用 WASD 和鼠标移动。自动回放在 DF2_Play 目录运行下列命令。主线约 2 分 34 秒，另加启动和预热时间。

```powershell
.\Run.ps1 -Mode Journey -Watch
```

开发时复制整份目录或另存关卡。需回退时，将 [冻结包](DF2_GateLab_UE56.zip) 解到新空目录，用 [SHA256](DF2_GateLab_UE56.sha256) 和包内 Baseline.json 核对文件。冻结包按清单只含此版依赖，不含引擎、缓存、旧关卡、原始 FBX 和外部插件。它是编辑器工程，使用本机匹配的引擎和 C++ 模块。解包后已[复跑主线](DF2_Play/Evidence/Restored.log)，角色走完 578.256 米，导航 18/18，并完成 [12 机位复拍](DF2_Play/Evidence/RestoredViews.log)。164 个基线文件在启动后逐个核对仍与冻结清单一致。制作历史在 [CD_UE](CD_UE/README.md)。Dispatch 主工程源码、默认地图、DataAsset、房位、双拱桥立柱和道路水系保持原状。城外驿站留区未建设。

## 可以接入什么

| 地点 | 已验证的空间条件 | 留给玩法的工作 |
| --- | --- | --- |
| 城门坡下、中心广场、委托所入口 | 可连续进出，路径覆盖石阶、铺装、门槛 | 接入正式出生点、导航与提示 |
| 前间、告示牌、派遣桌 | 角色能走到两处，Camera 射线打到 DecoOffice00，分别离预设目标 3.72 和 17.70 厘米 | 给两者分别挂交互组件。空白告示、桌面封信都没有正式任务逻辑 |
| 向导离场 | 测试 AI 使用 Recast 走出门、过广场、穿城门，实走 124.55 米 | 换正式角色并复测事件触发、避让、动画与返场 |
| 上街、双拱桥、教堂门前、观景台 | 测试角色通行，桥头平台铺装已衔接 | 教堂室内、钟声事件和任务待接 |
| 猎人小屋、农田、河桥、花谷、南岸 | 有单独的路线、站点和实走记录 | 复核正式 NPC 站位和对话镜头。猎人和农田仍需沿原路折返 |

[主线站位](CD_UE/Tools/Slice02/Anchors.csv) · [长线站位](CD_UE/Tools/Slice02/Anchors_Tour.csv) · [10 个候选 NPC 点](CD_Export/Slice/NPC_Stands.csv)。后者为建议点，尚未放置正式 NPC。表中为 Blender 米，换算至 UE 厘米使用 (100X, -100Y, 100Z)，Yaw 取反。角色中心需另加胶囊半高并落地。主工程迁移后要复核材质、碰撞、GameMode、角色、相机与动态导航。

## 实机记录

| 工程和范围 | 移动 | 导航完整 | 证据 |
| --- | ---: | ---: | --- |
| Slice02，1A 第一次离镇 | 272.741 m | 已包含在下行 | [ExitTown 站点](CD_UE/Evidence/SliceWalk2/012_ExitTown.png) |
| Slice02，城门往返后再走上街到观景台 | 578.311 m | 18/18 | [渲染日志](CD_UE/Evidence/SliceWalk2.log) · [9,546 条移动记录](CD_UE/Evidence/SliceWalk2/movement.csv) · [向导](CD_UE/Evidence/SliceWalk2/guide.csv) |
| Slice02，山路入口至离镇 | 1,753.299 m | 24/24 | [固定步长记录](CD_UE/Evidence/SliceTour2.log) · [轨迹](CD_UE/Evidence/SliceTour2/movement.csv) |
| Slice02，猎人小屋至南岸 | 167.863 m | 1/1 | [记录](CD_UE/Evidence/SliceSea2.log) · [轨迹](CD_UE/Evidence/SliceSea2/movement.csv) |
| Slice02，农田至花谷 | 208.649 m | 2/2 | [记录](CD_UE/Evidence/SliceMeadow2.log) · [轨迹](CD_UE/Evidence/SliceMeadow2/movement.csv) |
| 西北分区 NW02，往返 | 108.420 m | 分区角色测试 | [分区记录](CD_UE/Evidence/CD_NW2.log) · [整图同视角](CD_UE/Evidence/Release02/02_NWReverse.png) |

行程互有重叠。测试使用 [ACharacter 逐帧运动输入和 AIController](CD_UE/Source/GateLab/Journey.cpp)。主线地面、净空和高差 9,135 个探测，长线 37,806 个。四条整图路线均无离地记录，移动记录所见最大相邻位移 13.63 厘米以内。长线、南岸、花谷为无渲染固定步长运动测试。西北整图复核了构图，未把早期分区步行记为此版全图通行。走到花坡须沿田边支路，从教堂仅可远望。回放页使用抽样实走坐标及站点截图，保存的原始 CSV 可独立复核。

本机 RTX 4050 Laptop，UE 5.6.1 Development Editor，D3D11，1440 × 810，-game、离屏渲染、无垂直同步、关闭纹理流送。关卡加载约 2.10 秒，进程启动至角色 BeginPlay 约 14.04 秒，此后至开始测线约 12.94 秒，含预热与导航。剔除停步和截图窗口后取 9,473 帧，均值 70.12 FPS，帧时间中位 14.50 ms、P95 为 17.68 ms，最大 28.42 ms。截图期间存在额外停顿。未测打包版、低配设备和手动键鼠体验。

## 改动与保留项

- [制作底稿](DF1_Town.blend) 在 CD1 上增补岩脚、南岸观景台承托石、城门土肩和草带、委托所门洞与前后间。保留旧版。两张 4K 地表图集、网格分批与 UE 专用材质在导出阶段生成。[原始导出](DF_export.py) · [图集检查](DF_office_atlas_qa.log) · [装配清单](CD_UE/Evidence/Slice02_manifest.json)。
- [Slice01 长线](CD_UE/Evidence/SliceTour.log) 在第 1136 点被河桥入口绊住。[几何检查](DF_bridgeQA.log) 确认面朝下。[导出修订](DF_deck.py) 翻正全部 960 个桥面面片，将教堂桥头四个水平三角形换成铺装材质。[02 装配](CD_UE/Tools/Slice02.py) 只换三批网格，保留其余 42 批及原路。原版 Blender 场景中未回写这三批 UE 专用改动。
- 角色胶囊半径 42、全高 192 厘米，测试角色最大可走坡角 48°。教堂最后半步的测试目标沿 X 从 41.53 米退至 42.06 米。未移动门扇或楼梯。正式角色使用不同行走参数时优先复验首阶、桥面接缝和门口。
- 该地图包含约 870 万三角面，20 批网格参与阻挡。UE 报出部分碰撞网格三角形过多，Recast 只按路线附近 121 个范围构建。正式整合先简化碰撞并复跑四条路线。可通行和导航只代表所测范围。
- [城门](CD_UE/Evidence/Release02/01_Gate.png) 和 [花谷](CD_UE/Evidence/Release02/03_Meadow.png) 仍需对照柔和风格目标。湖边瀑布白水、远处灰岩、东侧地形截边、南岸尖叶树与近景草丛的色阶仍显生硬。当前进入 1A 开发试接，最终全图美术、正式角色及完整派遣流程均待验证。

