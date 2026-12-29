# 边境手记 · 海岬晴昼

2026-12-28 · MAP-BLOCKOUT-001 / DEMO-EXP-001 · Dispatch UE 5.6.1 · 室外美术候选，待人工评图

[同机位拖动对照](Compare.html)　[晴天全图](Zenith/12_World.png)　[城门目标](../BY_gate_target.png)　[花谷目标](../BY_meadow_target.png)　[设计范围](<../../../../总策划文档/05 关卡设计/TOWN_SURFACE_PLAN.md>)

## 先看哪里

先打开 **/Game/FacetStudyDL/L_HighSun** 看[教堂](Zenith/09_Church.png)、[花谷](Zenith/29_Meadow.png)和[双拱桥](Zenith/08_TwinArch.png)。比起 L_ClearDay，较高的侧光把教堂的正立面和桥侧断面照亮，花谷左山也能读到受光面。城门旗影已经收在前景，但形状仍然很方。若更看重城门正面的暖光，可对照初版 [L_ClearDay](Day/01_Gate.png)。

**南岸小路仍有性能回退。** 原光 53.58 FPS，L_HighSun 主测 32.62 FPS，独立复测 32.11 FPS。该位置在 L_ClearDay 录得 54.39 FPS，但 L_ClearDay 的露台也存在降帧。[把方向光动态阴影距离从 315 m 缩至 188 m](ShadowProbe/ViewsMeasured.csv) 后南岸两次为 34.74 和 32.29 FPS，露台为 41.05 FPS，改善不稳定，已按散列回退至 315 m。保留测试证据，未确认单一原因。下一步应优先分析南岸 GPU 和渲染线程开销，暂不把该样板推广为默认图。

在原项目内容浏览器打开 /Game/FacetStudyDL 下的关卡。也可在本机手动运行 [OpenSun.ps1](OpenSun.ps1) 指定 -Level，脚本只在本次编辑器进程指定启动图。图中没有正式角色、游戏逻辑或日夜系统。房位、街道、三层台地、双拱桥、城镇和教堂内饰保留原样，驿站暂缓。

| 关卡 | 区别 | 对照 |
|---|---|---|
| L_Headland | DK 岩壁局部精修，沿用原照明 | [DK](Focus/DJ_ChapelLedge.png) → [DL](Draft/DJ_ChapelLedge.png) |
| L_ClearDay | 同一片岩壁，晴天初版，日光偏航 107° | [原日光](DayBase/01_Gate.png) → [初版晴天](Day/01_Gate.png) |
| L_HighSun | 同一片岩壁，太阳与天空转向，天空光关闭实时捕获 | [花谷](Zenith/29_Meadow.png) / [广场](Zenith/03_Piazza.png) / [教堂](Zenith/09_Church.png) / [南岸](Zenith/03_ShoreRoad.png) |
| L_Coast | 外区岩层小样，故意沿用初版晴天便于单独评图 | [原外区](Day/04_ShoreFar.png) → [新外区](Regions/04_ShoreFar.png) |

## 晴天设计与复用

- [天空源图](../CD_Export/DL/Sky/CoastalBreeze.png) 8192 × 2048。按方位布置 23 个云组，分开处理高空薄云、碎边积云、太阳附近亮区和浅暖色地平线。静态天穹不投影、无碰撞，材质使用 Is Sky。无体积云实时变化，不模拟天气。旧素材 MaritimeNoon.png 仅保留作调试过程参考。
- 复用时使用 /Game/FacetStudyDL/Sky/MI_MaritimeNoon 的 Atmosphere、Daylight 和 SkyTint。基准增益 3.12，沿用同一手动曝光补偿 +0.17 EV 和屏幕空间间接光与反射。主光 4.55，初版俯角 44°，调整后俯角 58°，RGB 255 / 241 / 222，光源角 5.9°，接触阴影 12 cm。补光 0.59，反弹光 0.345，天空光 0.87，离相机 51 m 起薄雾，雾密度 0.0047。
- [晴天初版参数](breeze.json) 和 [复测参数](clear.json)。第一个版本在 [breeze.py](breeze.py) 组装。[第二轮](high.json)调整日光偏航至 150°，天穹同步转 43°，天空光仅载入时捕获。[最后一轮](clear.py)仅将太阳高度从 44° 调至 58°。[中间试拍](High/01_Gate.png)和[中间帧率](High/ViewsMeasured.csv)保留，44° 旧快照见 TrialPitch44，最终关卡实拍见 Zenith。初版到候选版有多项变化，不能归因于单一参数。无项目级设置变更。

## 岩体范围与遗留

- 教堂下、桥头对侧和海肩共三处。原连续网格按不规则平面分组投影、约束共边并按组重算法线，近档移动 9,769 顶点，三角面仍为 70,314 / 13,567。近远档索引一致指各自与 DK 对应档比较。限制土苔覆盖，保留 88 个种植点，其中 53 处重新贴合。墙基、桥墩和道路不动。[近档](../CD_Export/DL/Mass/DLCleft.fbx) / [远档](../CD_Export/DL/Mass/DLCleft_Far.fbx) / [岩缝植物](../CD_Export/DL/Plants/DLHeath.fbx) / [近远几何检查](../DL_checkgeo_second.json) / [根点检查](../CD_Export/DL/Plants/Check.json)
- [外区岩壁](../CD_Export/DL/Regions/StoneCliffs00.fbx) 只在花谷、灯塔、瀑布与几处海岸等 11 个选区改变 15,251 面的形状，19,182 面使用岩层材质。未增加三角面。保留旧岩块之间已有的 105,151 对非相邻相交面，没有新增相交。另有 11,424 个外区地形三角面只改法线和切线。[范围](../CD_Export/DL/Regions/QA.json) / [路网与植被](../DL_regional_guard.json) / [地形](../CD_Export/DL/CoastalLand/QA.json)
- 南岸近景仍有突出的岩檐、旧面交叠与折线。花谷左山斜带偏齐，路面中间有明显的深浅变化。源头瀑布偏蓝，海景露台的盆栽和南岸树冠仍有低模感。外区试验没有合并到镇内晴天图。外区首次加载含距离场和网格卡构建，初始化约 108 秒，截图在资源就绪后才开始。GroundLand01 的近零切线与副法线警告仍在，天穹也有近零切线提示。天穹无切线法线贴图。导航导出复杂碰撞仍有高三角面警告，未做导航或角色验证。

## 实机取样

原项目 -game 临时选择 TownPhotoMode。相机插件从 Saved 加载，无 Pawn 和 HUD。D3D11、RTX 4050 Laptop、1600 × 900、关闭垂直同步与纹理流送。每视角预热 35 帧再取 60 帧，主组各 1,140 帧。汇总 FPS 是总帧数除以总耗时。固定镜头实测不代表打包性能或连续游玩。每行链接到原始图、日志或逐帧 CSV。

| 关卡 | FPS | P95 毫秒 | 最长帧毫秒 |
|---|---:|---:|---:|
| [L_Headland](DayBase/Runtime.log) | [50.54](DayBase/ViewsMeasured.csv) | [32.26](DayBase/Frames.csv) | 42.69 |
| [L_ClearDay](Day/Runtime.log) | [50.60](Day/ViewsMeasured.csv) | [31.50](Day/Frames.csv) | 41.18 |
| [L_HighSun](Zenith/Runtime.log) | [50.17](Zenith/ViewsMeasured.csv) | [31.23](Zenith/Frames.csv) | 56.15 |
| [L_Coast](Regions/Runtime.log) | [50.71](Regions/ViewsMeasured.csv) | [31.21](Regions/Frames.csv) | 42.33 |

露台复测把广场和南岸小路穿插在三次同位拍摄中。仅露台计 180 帧，[原日光](RecheckBase/ViewsMeasured.csv) → [初版晴天](RecheckDay/ViewsMeasured.csv) → [复测晴天](ZenithRecheck/ViewsMeasured.csv) 为 **55.53 → 39.7 → 54.59 FPS**。仅岩壁造型的四镜头另计，[DK](Focus/ViewsMeasured.csv) → [DL](Draft/ViewsMeasured.csv) 为 49.4 → 48.93 FPS。拍摄使用 [Photo.ps1](Photo.ps1)。[机位、逐组数据与原图校验](Performance.json)

| 机位 | 原日光 | 初版晴天 | 复测晴天 | 外区试验 |
|---|---:|---:|---:|---:|
| 城门 | [46.72](DayBase/01_Gate.png) | [48.35](Day/01_Gate.png) | [48.86](Zenith/01_Gate.png) | [48.64](Regions/01_Gate.png) |
| 广场 | [45.26](DayBase/03_Piazza.png) | [45.11](Day/03_Piazza.png) | [46.01](Zenith/03_Piazza.png) | [45.04](Regions/03_Piazza.png) |
| 教堂 | [55.62](DayBase/09_Church.png) | [58.87](Day/09_Church.png) | [57.86](Zenith/09_Church.png) | [57.69](Regions/09_Church.png) |
| 花谷 | [51.06](DayBase/29_Meadow.png) | [51.21](Day/29_Meadow.png) | [51.33](Zenith/29_Meadow.png) | [51.46](Regions/29_Meadow.png) |
| 南岸 | [53.58](DayBase/03_ShoreRoad.png) | [54.39](Day/03_ShoreRoad.png) | [32.62](Zenith/03_ShoreRoad.png) | [55.92](Regions/03_ShoreRoad.png) |
| 露台 | [56.04](DayBase/DL_Sea.png) | [41.84](Day/DL_Sea.png) | [51.69](Zenith/DL_Sea.png) | [42.69](Regions/DL_Sea.png) |
| 主街 | [43.41](DayBase/20_MainStreet.png) | [44.16](Day/20_MainStreet.png) | [44.60](Zenith/20_MainStreet.png) | [43.65](Regions/20_MainStreet.png) |
| 全镇 | [48.66](DayBase/13_Townscape.png) | [47.50](Day/13_Townscape.png) | [48.48](Zenith/13_Townscape.png) | [47.37](Regions/13_Townscape.png) |
| 海崖 | [48.08](DayBase/DK_SeaFace.png) | [48.18](Day/DK_SeaFace.png) | [49.00](Zenith/DK_SeaFace.png) | [48.38](Regions/DK_SeaFace.png) |
| 桥头 | [47.19](DayBase/DJ_ChapelLedge.png) | [47.80](Day/DJ_ChapelLedge.png) | [49.08](Zenith/DJ_ChapelLedge.png) | [47.25](Regions/DJ_ChapelLedge.png) |
| 墙脚 | [50.67](DayBase/DJ_BridgeToe.png) | [49.19](Day/DJ_BridgeToe.png) | [47.73](Zenith/DJ_BridgeToe.png) | [49.01](Regions/DJ_BridgeToe.png) |
| 岩台 | [48.43](DayBase/DL_CliffRoots.png) | [49.82](Day/DL_CliffRoots.png) | [51.82](Zenith/DL_CliffRoots.png) | [50.25](Regions/DL_CliffRoots.png) |
| 双拱桥 | [49.14](DayBase/08_TwinArch.png) | [50.73](Day/08_TwinArch.png) | [49.57](Zenith/08_TwinArch.png) | [51.19](Regions/08_TwinArch.png) |
| 反向 | [46.16](DayBase/DI_BridgeReverse.png) | [49.02](Day/DI_BridgeReverse.png) | [49.74](Zenith/DI_BridgeReverse.png) | [48.79](Regions/DI_BridgeReverse.png) |
| 岸边近景 | [45.94](DayBase/09_ShoreNear.png) | [49.20](Day/09_ShoreNear.png) | [50.36](Zenith/09_ShoreNear.png) | [49.35](Regions/09_ShoreNear.png) |
| 岸边远景 | [49.15](DayBase/04_ShoreFar.png) | [50.02](Day/04_ShoreFar.png) | [52.55](Zenith/04_ShoreFar.png) | [50.21](Regions/04_ShoreFar.png) |
| 山脊 | [49.82](DayBase/DL_Ridge.png) | [52.02](Day/DL_Ridge.png) | [56.09](Zenith/DL_Ridge.png) | [52.99](Regions/DL_Ridge.png) |
| 高瀑 | [66.02](DayBase/DI_HighCascade.png) | [64.08](Day/DI_HighCascade.png) | [64.08](Zenith/DI_HighCascade.png) | [64.66](Regions/DI_HighCascade.png) |
| 全图 | [76.64](DayBase/12_World.png) | [77.90](Day/12_World.png) | [76.62](Zenith/12_World.png) | [76.10](Regions/12_World.png) |

## 静态复核与回退

[UE 关卡检查](FinalAudit.json) / [初验日志](QACheck.log) / [复验日志](FinalQA.log)。晴天初版、复测版和外区版逐版重开。5,807 个通道采样、2,781 个地面探测均未发现异常。对教堂下主岩体做 357 条桥基射线和 24 条桥孔视线检查，桥基全部命中，桥孔未被新岩体截断。这些是静态抽检。

[增量包](FacetStudyDL_Daylight.zip) 仅含 Content/FacetStudyDL 的 15 个文件，依赖原项目及 Gate、TownStudyDJ、CliffStudyDK。请保留这些依赖。[清单与散列](FinalChecks.json) 对照原有 3,275 个文件及 310 个 DI、37 个 DJ、27 个 DK 文件均无变化。独立增量包已逐文件回读校验。回到原图直接打开 /Game/CliffStudyDK/L_Inlet 或既有主图。若需完整撤回，关闭编辑器并确认后续没有新引用，再把整个 Content/FacetStudyDL 移出 Content 另存。未改变默认地图，无需恢复全局配置。早期 FacetStudyDL_Overlay.zip 不含复测图，交接以 Daylight 包为准。
