# DQ · 岩面横纹和三处室外光色

2026-12-28 · MAP-BLOCKOUT-001 / DEMO-EXP-001 · Dispatch UE 5.6.1

**打开候选关卡**　用 Dispatch 内容浏览器打开 `/Game/SlateDQ/L_Highlands`，或在本机运行 [Open.ps1](Open.ps1)。[同机位对照页](Compare.html) 默认放大农田主路的山面。拖动分隔线，或用「看完整图」「六处光色」浏览。点击图片下方链接可看未裁切原图。[全图](Delivered/12_World.png) · [小镇](Delivered/13_Townscape.png) · [桥](Delivered/08_TwinArch.png)

## 本轮判断

用户认可的 DO 光色方向保留。DP 是这轮对照底稿。DQ 已在原工程重开并实拍，仍待用户评图。抽查的山面没有再看到 DP 跨岩块等距排列的细横线，真实几何造成的大折面、阴影边界和少量断纹仍在。没有重塑地形、挪动建筑或替换道路。水磨右岸仍偏硬，农田右上岩台还有大平面，城门前能看到旗影。相机取样不代表任意角度都已验收。

| 地点 | DP 同机位重拍 | DQ 最终 | 观察点 |
|---|---|---|---|
| 农田主路 | [之前](Ref/FarmBack.png) | [现在](Delivered/FarmBack.png) | 远山去周期纹，减轻这一片山脊的空气色覆盖，暖土路增加明暗变化 |
| 城门坡 | [之前](Ref/01_Gate.png) | [现在](Delivered/01_Gate.png) | 门柱、拱石和路肩有冷暖差。保留旗杆，用旗面遮罩收窄原大块投影 |
| 水磨 | [之前](Ref/MillWheel.png) | [现在](Delivered/MillWheel.png) | 木轴承托、砌石基座、湿岸草石、蓝绿落水和断续亮沫。沿用原水道，水流为视觉表现 |
| 瀑布水潭 | [之前](Ref/DO_Pool.png) | [现在](Delivered/DO_Pool.png) | 保留蓝绿水色和岩壁冷影 |
| 花谷 | [之前](Ref/29_Meadow.png) | [现在](Delivered/29_Meadow.png) | 保留草花层次、暖路与远楼轮廓 |
| 南岸 | [之前](Ref/03_ShoreRoad.png) | [现在](Delivered/03_ShoreRoad.png) | 保留林间明暗和海边空气透视 |

## 定位与修复

1. 用 [DP 原始留档](../DP/Final/FarmBack.png) 对照 [DP 本轮复拍](Ref/FarmBack.png)。在农田、北山林地和瀑布分别检查正常光照、无光照、基础色、世界法线、线框和关动态阴影六种视图。横纹出现在[基础色](InspectDP/FarmBack_BaseColor.png)和[关阴影](InspectDP/FarmBack_NoShadow.png)中。[法线](InspectDP/FarmBack_WorldNormal.png)及[线框](InspectDP/FarmBack_Wireframe.png)不呈现相同的等距分布。关阴影视图仍保留间接光、环境遮蔽等。各轮的 [DP](InspectDP/Study.csv)、[单项](InspectOnly/Study.csv)、[最终](InspectCurrent/Study.csv) 均记录实际渲染通道。
2. 原共用岩材质以高度和两个水平坐标构造周期相位。两道线纹 feather 与 fleck 横穿相邻岩面。对照图 `/Game/SlateDQ/L_FaultTest` 仅去除这两个着色项的贡献，12 处绑定，见[原式](Source.hlsl)、[对照式](Control.hlsl)和[单项实拍](Only/FarmBack.png)。等距纹消失后仍有斜向拉丝，原单一投影在陡面被压缩，两张细节纹理又具有相同图案。未发现需要改变原山形的证据。
3. 最终版使用[三向投影](exposure.hlsl)，按表面法线的四次方混合三轴的[大色块](LimeCloud.png)、[独立颗粒](SlateChip.png)和[短断纹](Seams.png)。保留岩石几何法线、湿度和苔色。教堂下的两套独立岩材质还保留原来的断面明暗和苔色控制，单独处理[纹理投影](plinth.py)。另见[山脊](Delivered/DL_Ridge.png)、[北瀑布](Delivered/DI_HighCascade.png)、[西岸](Delivered/WestShore.png)、[教堂岩肩](Delivered/DJ_ChapelLedge.png)、[桥脚反向](Delivered/DI_BridgeReverse.png)。
4. 农田标记区发射 220,100 条射线，159,135 条落在目标材质。只统计三角面内部 90,836 个可比较样点，原相位与单项移除的亮度差相关系数为 0.803。相同位置的高频亮度与旧相位相关值从 0.2952 变为 0.0007。数值只辅助定位该周期纹。可核查[网格](Diagnostic/Summary.json)、[按物件](Diagnostic/ByAsset.csv)、[单项](Diagnostic/Signal.json)、[最终](Diagnostic/ReportSignal.json)与[教堂独立岩材质](Diagnostic/NewPlate.json)。

## 光色、通行与范围

- [DO 和 DP](../DP/Audit.json)及[DP 和 DQ](Audit.json)的全局灯光、曝光、后期及高度雾参数一致。手动补偿 +0.17 EV，太阳俯角 58°、方位 150°、强度 4.14，颜色 255/237/204，接触影 7 cm，屏幕空间间接光及反射，泛光 0.29。不同朝向、受光面、画面距离和局部材质会改变同一预设的观感。仅对农田后方山脊按世界位置减弱空气着色，最高约 49%。保留原天空与其他区域雾效。
- 原 172 个场景对象的位置、模型与碰撞保持。24 个对象共 57 处材质绑定调整，新增[城门路肩](Landing/DQGateFeet.fbx)和[水磨岸脚](Landing/DQMillB.fbx)两组无碰撞装饰，各有远景网格。[水磨检查](Landing/ValidationB.json)显示轴向间隔约 0.91 米，未碰转轮或落水，砌石基座有意伸入水道。
- [UE 审计](Audit.json)和[复核日志](Verified.log)记录路线静态采样 18,963 点，落脚 6,322 点，无新增阻挡或缺地。桥墩 357/357 点有岩座，24 条拱下观察线无新增遮挡。原教堂外门往返两次命中保留。另 8,457 处路线地形采样有原桥栏等 95 次命中，按可见表面高度复核后仍有 14 次，增量为零。未验证正式角色、导航、内饰或玩法。
- [最终实拍](Delivered/Runtime.log)用 Dispatch 的自由相机，1600 × 900，D3D11 SM5，RTX 4050 Laptop，11 组画质均为 3。每个常规机位预热 58 帧，采样 46 帧。38 个机位按帧时汇总 DP 65.25、DQ 64.80 FPS，仅用于排查明显回退。正式移动帧率测试后置。[机位及校验值](Proof.json)由 [review.py](review.py) 复核，页面由 [gallery.py](gallery.py) 生成，[verify_viewer.cjs](verify_viewer.cjs) 核对 141 个图片路径与各组切换。最终以 Delivered 和 InspectCurrent 为准。Final、InspectDQ、Test 为制作过程留档。

## 保留与回退

直接重开 `/Game/MarinaDP/L_Bay` 即可回退，DO 仍为 `/Game/CypressDO/L_Harbour`。默认启动图及原工程配置未更改。[增量包](SlateDQ.zip)只含 Content/SlateDQ 下 45 个文件，依赖原工程及 Gate、TownStudyDJ、CliffStudyDK、FacetStudyDL、SolsticeDM、AsterDN、CypressDO、MarinaDP。原图及依赖按[清单](FinalChecks.json)核验无差异。[压缩包校验值](SlateDQ.sha256)供恢复时核对。若以后要撤出候选，先确认外部没有对 SlateDQ 的新增引用，关闭编辑器后将该目录整体移出 Content 保管。诊断相机在 Saved/DQ_Study 和 Saved/DM_Meter 下按需加载。

