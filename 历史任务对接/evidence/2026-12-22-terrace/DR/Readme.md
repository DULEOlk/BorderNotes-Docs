# DR · 北山、河口与西海崖

2026-12-28 · MAP-BLOCKOUT-001 / DEMO-EXP-001 · Dispatch UE 5.6.1

在原项目打开 `/Game/InletDR/L_Reach` 或使用 [Open.ps1](Open.ps1)。[23 组对照](Compare.html) · [全图](Final/12_World.png) · [关卡核验](Audit.json) · [回退包](InletDR.zip)

原 DQ 的横纹修复已通过独立复核。DR 保留 DQ 三向岩石投影、灯光、曝光、后期、地貌与通行布局。本轮范围是既有路线周围三处室外接缝，已完成引擎复拍，待人工评图。

| 区域 | 上版实拍 | 本版同机位及补充视角 | 本轮变化 |
|---|---|---|---|
| 北山 | [路口](Before/NorthForest.png) · [房前](Before/DR_Hut.png) | [路口](Final/NorthForest.png) · [屋脚](Final/DR_Hut.png) · [返程](Final/NorthReturn.png) · [从房前下坡](Final/DR_PitReturn.png) | 根据原地表坡度、凹度、路缘距离连续混合草土和岩色。坡脚、屋前增加疏密不同的草簇与碎石，遮蔽旧叶片模型里的方块 |
| 河口 | [向上游看](Before/DP_Mouth.png) | [全段](Final/DP_Mouth.png) · [上游](Final/DR_UpperBank.png) · [下游反向](Final/DR_Bank.png) | 对原河道和急流采用统一顺流采样，局部隐藏重叠的交叉白丝。在跌坎和落水处保留浅色泡沫，岸边增加湿岩和低植被 |
| 西崖 | [离岸](Before/WestShore.png) | [离岸](Final/WestShore.png) · [对岸](Final/WestReturn.png) · [灯塔路](Final/BeaconTurn.png) | 旧岩片与山体相交，下缘平切容易显得悬空。增加六处嵌入岩脚和草台，中央岩脚延伸到下层。保留远处崖线 |
| 回归 | [上一轮记录](../DQ/Readme.md) | [水潭](Final/DO_Pool.png) · [花谷](Final/29_Meadow.png) · [南岸](Final/03_ShoreRoad.png) · [城门](Final/01_Gate.png) · [农田](Final/FarmBack.png) · [水磨](Final/MillWheel.png) | 复核原有明暗、配色和山面，未见原来的跨岩块等距横线或整体光色偏移 |

## 制作和复核

- [位置采样](soundings.log)和[地形测量](drainage.py)取自原地表网格。[坡地材质](slope.hlsl)与[细节三向采样](brush.py)在局部范围内工作。[河口水流](cascade.hlsl)使用两段落差共用的流向坐标。水面保留原网格和水位，视觉流动来自材质，未添加物理流体。[桥面机位](Final/DR_BridgeSea.png)被桥栏遮挡，仅检查桥板，不用它验收水流。
- 北山两档 [FBX 回读](North/Readback.json)和[局部遮罩](trim.log)确认路径旁 35 个旧叶块共 840 面完整落在遮罩内。[河口回读](Mouth/Validation.json)检查 1,351 组装饰，水面穿插为零。[西岩脚回读](West/FootReadBack.json)对应两档 DRFoot。原 DRSpur 资产为准备版本，关卡中同名对象已改用 DRFoot。三个最终网格 [北山](North/DRNorth.fbx)、[河口](Mouth/DRMouth.fbx)、[西岸](West/DRFoot.fbx) 都设有远景 LOD，均无碰撞。
- 本轮以 Before 和 Final 两组 1600 × 900 同机位运行时截图为准。Probe 和 After 仅为试拍。[原图日志](Before/Runtime.log)及[最终日志](Final/Runtime.log)记录真实工程自由相机、D3D11 SM5、RTX 4050 Laptop 和关卡曝光。11 组画质均为 3，每个机位预热 58 帧，记录 46 帧。23 处短时汇总 73.55 → 71.87 FPS，采样用于排查严重回退。没有测正式角色移动、导航和正式渲染性能。[机位数据与图片校验值](Proof.json) · [检查程序](review.py)
- [UE 复核日志](Verified.log)确认 DQ 的 174 个网格对象保持原网格、位置、碰撞及投影设置。7 个原对象共改 16 处材质绑定，新增 3 个装饰对象。18,963 个路线静态采样点、6,322 次地面检查没有新增问题。357 个桥墩采样落岩，24 条桥拱观察线无新增遮挡。原教堂外门往返各有一次碰撞。另 8,457 个道路采样点沿用原 95 次命中，抬到实际地面复查后 14 次仍在。未接入角色、任务或室内。
- 余项包括[南岸转弯](Final/SouthBend.png)右侧孤石、河口左侧部分规则石块、远崖少量折面和全岛最右侧正交构图的直切边缘。这些是局部美术细节，未扩展为新一轮全岛重塑。已有教堂门口的碰撞需在正式通行测试前单独处理。本次没有覆盖每个站位，静态检查也不能代替连续行走。

## 回退与留档

直接打开 `/Game/SlateDQ/L_Highlands` 可回退到 DQ，DP 保留在 `/Game/MarinaDP/L_Bay`。默认地图和启动设置均未更改。[InletDR.zip](InletDR.zip) 是 Content/InletDR 的 17 文件增量包，需原工程及 DQ 和前序依赖。[旧文件及增量清单](FinalChecks.json)核验过原文件和压缩包内文件，[SHA-256](InletDR.sha256)供复查。如需移走候选，关闭编辑器并确认后续关卡未引用 DR，再将 Content/InletDR 整体移出 Content 保管。

