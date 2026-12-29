# 海岛行记 · DP 室外美术收尾

2026-12-28 · MAP-BLOCKOUT-001 / DEMO-EXP-001

**当前候选为 /Game/MarinaDP/L_Bay**。在原 Dispatch 项目的内容浏览器中打开关卡。也可在本机运行 [Open.ps1](Open.ps1) 临时指定这张图。原 /Game/CypressDO/L_Harbour 保留。

[54 组 UE 同机位对照](Compare.html)　[分区清单与检查结果](Checklist.md)　[全图](Final/12_World.png)　[全镇](Final/13_Townscape.png)　[增量包](MarinaDP.zip)

## 从哪里看

| 路段 | 地面或近景 | 反向或远景 |
|---|---|---|
| 城门到镇广场、教堂 | [进城](Final/02_EntryLane.png)、[台阶](Final/06_Stairs.png)、[桥墩](Final/DI_PierShoe.png) | [拱桥反向](Final/DI_BridgeReverse.png)、[城门外望](Final/GateDown.png) |
| 花谷到农田 | [粉花保留区](Final/29_Meadow.png)、[渠首](Final/DP_CanalHead.png) | [农田回望](Final/FarmBack.png)、[水磨高处](Final/DP_WheelHigh.png) |
| 北山林地到瀑布 | [林地](Final/NorthReturn.png)、[瀑布岩壁](Final/DO_Bank.png) | [山口](Final/NorthForest.png)、[高湖](Final/DO_Pool.png) |
| 灯塔与西崖 | [塔基](Final/BeaconHead.png)、[沿崖小路](Final/CliffLane.png) | [回望](Final/BeaconTurn.png)、[外海](Final/WestShore.png) |
| 南岸到河口 | [返程](Final/ShoreUp.png)、[水磨落水](Final/MillWheel.png)、[河口](Final/Estuary.png) | [河道](Final/DP_Mouth.png)、[桥头](Final/FordReturn.png)、[留区外侧](Final/CampWall.png) |
| 东侧入口 | [向海](Final/RimOutside.png)、[向镇](Final/RimIn.png) | [东缘侧看](Final/RimSide.png)、[海上回看](Final/EastSea.png) |

## 资产与范围

- 旧图的天空、雾、主光、调色曲线、曝光、建筑、三层台地、双拱桥、城镇主树和道路变换保持一致。172 个静态网格组件中新增 28 个，10 个原组件换用独立网格。原始组件没有被移除。数据详见[关卡复读](Audit.json)。
- 12 个[近远林木批次](Trees/Forest.json)覆盖 559 个旧树位。527 处保留原水平坐标，32 处为避墙或贴合坡地微移，最大约 3.8 m。11 株原本埋在瀑布岩石内的树沿用原地面种植关系。没有移动房屋和镇内主树。[两档接地记录](Trees/Guard.json)含 1,118 个相交检查。原位与改位见 [种植表](Trees/sites.json)。
- 8 个[路肩分区](Verge/Manifest.json)增加 12,816 丛草、533 株浅色野花和 81 块嵌石。原花谷的主体粉花保留。近远档合计各 514,322 和 79,768 个三角面。[通行检查](Verge/Safety.json)确认最靠近路边的外包圆仍在标称路边之外约 7 cm。严格零接触复读发现 5 处草尖碰木栏或岩脚，另有局部草尖接树根，按自然搭接保留，详见[复读](Verge/Readback.json)与[相邻批次检查](Verge/SiblingQA.json)。
- 西海崖与北林的 [38 个岩体](Faults/Folds.json)采用局部错层，保留原接触范围和露出轮廓。北山大岩块收掉 17 处平直裂缝的两侧切片，用原连续壳体恢复外形，见[崖面记录](Uplands/Closed.json)。岛礁使用[缩窄后的接缝](Uplands/Joint.json)。独立岩片和原始山体仍有相交，未把项目改造成无穿插的单一网格。
- [渠道原材质排查](Water/CanalMaterial.json)确认 WaterStreams00 第 1 槽标为 Cream，实际为渠水，共 2,250 面。只在副本改绑。主河、水磨、田渠、潮口做分色与湿岸过渡。33 段渠道、轮下尾水、主河跌水、河口回浪采用[补充水层](Water/Flow.json)。[岸石与灌草](Water/Neighbour.json)排除了与桥和农舍交叠的小件。水体使用网格和着色器表现，无流体模拟。
- 镇内新增 [7 盆花与墙脚、桥脚局部陈设](Details/DPMortar.json)，保留原桥墩支承。灯塔保留原轮廓和坐标，补塔脚石座、外门、观察窗和灯室外栏。未开启室内、驿站设计、玩法或角色接入。
- [东端收边](Rim/Rim.json)只在末端 11 米处理，保留顶点高度与地图最大外界，5,676 个顶点向内水平调整，最大 7.91 m。原入口中心线两侧各留 7 m 保护带。断面岩层接到水下，没有扩张地形。极端正交诊断机位仍有黑带，已附拉远透视和入口向海两组原图，不能据此认定地图在任意外海自由镜头都封闭。

## 验证与未过项

[核验日志](Verified.log)对原版和 DP 各执行 18,963 个静态通道采样、6,322 个地面探测、357 个桥墩基底命中以及 24 条通视线。未出现新增阻挡或缺地面。原版和 DP 在教堂外门同一坐标的往返采样均碰到 WallsChurch00，沿用原有状态。另测 8,457 个地形曲线位置，95 个初次碰撞命中桥或围栏，按可见表面高度复查有 81 个净空，14 个仍与旧图一致。本次只做静态线路和镜头检查，正式角色持续行走另行验证。导航导出仍有旧大网格警告。

[截图数据](Shots.csv)和[采集验证](Capture.json)覆盖 108 张原始 UE 实景。每处 43 帧预热、50 帧计时，D3D11 SM5、RTX 4050 Laptop、1600 × 900，11 个画质组为 3。54 个固定角度短样本从 DO 76.97 到 DP 66.85 FPS。只统计花谷、广场、南岸和瀑布为 64.94 到 61.32 FPS。农田和北林下降较明显，不能由短测推断连续游玩或低帧表现。遵照本轮指示，保留画面密度，渲染优化后置。

第一轮 Quick 未通过材质编译，已纠正着色器变量命名。上次 Check、DP、AddDP、SideDP 为过程图，全部以 Final 为准。最终[拍摄日志](Final/Runtime.log)无材质回退。技术复核与个人审美验收分开。部分远处岩柱和草斑仍显规则，极近镜头仍可看到水花片与叶片，农田庄稼保留既有几何。新图待用户验收。

## 恢复方式

本轮保留原地图及默认配置。返回原版直接打开 /Game/CypressDO/L_Harbour。[增量包](MarinaDP.zip)只含 Content/MarinaDP，依赖原项目和 Gate、TownStudyDJ、CliffStudyDK、FacetStudyDL、SolsticeDM、AsterDN、CypressDO。旧版存量与交付包均回读[校验](FinalChecks.json)。需撤出 DP 时先关闭编辑器，确认后续没有新引用，再将 Content/MarinaDP 整目录移出 Content 另存。
