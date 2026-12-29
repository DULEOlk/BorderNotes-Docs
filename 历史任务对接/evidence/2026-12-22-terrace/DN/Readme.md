# 边境手记 · 蓝风花谷

2026-12-28 · MAP-BLOCKOUT-001 / DEMO-EXP-001 · UE 5.6.1 原项目实景 · 待人工评图

[打开全套对照](Compare.html)　[花谷](Coast/29_Meadow.png)　[广场](Coast/03_Piazza.png)　[城门](Coast/01_Gate.png)　[海岸](Coast/03_ShoreRoad.png)　[瀑布](Coast/DI_HighCascade.png)　[全图](Coast/12_World.png)

## 打开哪一张

优先看 **/Game/AsterDN/L_Cape**。它延续合成图的树、花草、铺装和石墙，降低近路的直边色差，加入随相机高度衰减的空气透视，并向城门、南岸和外围山水扩展。主对照保留最初的 L_Day，便于区分光色与资产的贡献。完整对照的右下图与外区版的区别可在“分项对照”的“外区版路面”查看。

| 原项目关卡 | 内容 | 用途 |
|---|---|---|
| /Game/SolsticeDM/L_Matte | DM 既有版本 | 未修改的对照 |
| /Game/AsterDN/L_Air | 保留 DM 几何和表面，替换天穹、日光、空气分层和调色 | 只看光色 |
| /Game/AsterDN/L_Garden | DM 原光照与曝光，换草木和室外材质 | 只看资产 |
| /Game/AsterDN/L_Day | L_Garden 的资产与 L_Air 的光色 | 两轮性能复测和近景 |
| /Game/AsterDN/L_Stamp | 仅关掉新草花的投影，建筑与主树继续投影 | 成本诊断 |
| /Game/AsterDN/L_Cape | 合成图向外扩展，水体、树色、路面与高处空气衰减单独调整 | 推荐试看片 |

| 细节 | 修改前 | 合成后 |
|---|---|---|
| 花瓣与茎 | [DM](Base2/Flower.png) | [DN](Day1/Flower.png) |
| 路肩草簇 | [DM](Base2/Verge.png) | [DN](Day1/Verge.png) |
| 广场主树 | [DM](Base2/Linden.png) | [DN](Day1/Linden.png) |
| 远楼 | [DM](Base2/Distant.png) | [DN](Day1/Distant.png) |

## 视觉取舍与参考

- [任天堂开发者 GDC 分享页面](https://www.gdcvault.com/play/1024562/Change-and-Constant-Breaking-Conventions-with-The-Legend-of-Zelda-Breath-of-the-Wild)只读到了公开介绍，造型取舍结合 [4Gamer 的现场报道](https://www.4gamer.net/games/341/G034168/20170304011/)。本轮把草叶、花心、树干和树冠的轮廓作为识别重点。没有复制游戏资产。
- [Matt Nava 的创作复盘](https://mattnava.com/Journey-10th-Anniversary-Behind-the-Scenes-Retrospective)记录了他如何设计投影形状。这里保留建筑和树的动态投影，用奶油色日光、偏青紫的背光、中景偏青与远处偏蓝紫的色差区分空间。
- UE 5.6 的[材质着色模型](https://dev.epicgames.com/documentation/en-us/unreal-engine/shading-models-in-unreal-engine?application_version=5.6)用于核对薄片背光。草叶、花瓣使用明确的正反几何、朝上的控制法线和低反光，根部颜色较深，叶尖有风摆权重。主树使用树干和树冠两种顶点色材质。参考[颜色分级与色调映射](https://dev.epicgames.com/documentation/en-us/unreal-engine/color-grading-and-the-filmic-tonemapper-in-unreal-engine?application_version=5.6)和[指数高度雾](https://dev.epicgames.com/documentation/en-us/unreal-engine/exponential-height-fog-in-unreal-engine?application_version=5.6)，分开处理阴影、中间调、高光、方向散射和地平线。所有参数只随候选关卡保存。
- 机位、手动曝光补偿 +0.17 EV、日光高度 58° 和偏航 150° 固定。[预设](summer.json)主光 4.14，光源角 8.2°，接触影 7 cm。填光 1.08，天光 0.80，暖反弹 0.65。[天空](Summer.png)由 [弧形云层脚本](summer.cjs)绘制。高度雾从 39 m 开始，方向散射从 62 m 开始。额外[深度材质](Atmosphere.hlsl)在泛光之前调整明度层次，13–83 m 渐入青色，58–187 m 渐入蓝紫。外区版相机高于 111 m 时逐渐降低深度调色强度。未改全局渲染设置。
- 新增 [7,954 丛草与 1,430 株花](Meadow/PlantQA.json)。花谷近档 296,350 面，远档 74,126 面。剔除旧花草 541,847 面后，花草部分净减 245,497 面。[原始模型](Meadow/DNMeadow.fbx) 和 [远档](Meadow/DNMeadow_Far.fbx) 共用风摆权重，路心样点至植物三角面最小距离约 1.80 m，见 [FBX 回读](Meadow/Readback.json)。这是合并的局部网格，尚未实现逐株实例化或独立逐簇剔除。近远档在相机中的过渡仍需长路线检查。
- [广场主树](Trees/DNLinden.fbx) 保留树干与原变换，近远两档 15,802 / 2,712 面。右坡两树单独裁换，近远两档 10,296 / 1,948 面，见 [模型复读](Trees/Reopen.json)。主树并未搬动。改动涉及 131 个室外材质绑定，保留窗扇、瓦片、木梁、建筑厚度与原路径。外区版扩展 [12 组材质](Cape.json)。道路采取局部颜色补偿，可能削弱受影响泥路的小投影。外区旧树仍有硬折面，水岸和瀑布岩壁尚显几何化，远处花群主要靠色块衔接。这些仍待验收。

## 性能和局限

原 Dispatch.uproject 的 -game 临时自由相机，RTX 4050 Laptop，i5-12450H，D3D11 SM5，输出 1600 × 900，11 个画质组均为 3，关闭垂直同步与纹理流送。每镜头预热 70 帧，固定组采集 300 帧，移动组每处 360 帧。汇总只比较花谷和广场，其他观察点不参与均值。1% Low 用最慢 1% 帧的平均时长换算，各线程与 GPU 并行，耗时不能相加。有效三角面仅统计引擎成功返回的帧，包含多遍提交量。

| 配置 | 样本 | FPS | 1% Low | P95 ms | 游戏 ms | 渲染 ms | RHI ms | GPU ms | 绘制/帧 | 百万三角/帧 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DM 固定，两轮 | 1200 | 48.30 | 30.67 | 29.41 | 1.95 | 19.66 | 3.73 | 20.67 | 1054 | 42.27 |
| 只改光色 | 600 | 47.86 | 28.78 | 29.14 | 2.31 | 19.87 | 4.11 | 20.80 | 1056 | 42.43 |
| 只换资产 | 600 | 50.07 | 40.20 | 22.53 | 1.91 | 18.59 | 3.12 | 19.96 | 1071 | 41.03 |
| 合成，两轮 | 1200 | 50.02 | 36.78 | 23.10 | 2.00 | 18.71 | 3.28 | 19.98 | 1073 | 41.06 |
| 只关新草花投影 | 600 | 50.44 | 41.97 | 22.55 | 1.92 | 18.43 | 3.03 | 19.82 | 1067 | 40.57 |
| 外区版固定 | 600 | 50.10 | 42.12 | 22.57 | 1.88 | 18.62 | 3.01 | 19.95 | 1073 | 41.06 |
| DM 移动 | 720 | 47.49 | 28.83 | 31.76 | 2.06 | 20.55 | 4.91 | 21.01 | 1060 | 42.62 |
| 合成移动 | 720 | 49.66 | 39.35 | 23.30 | 1.97 | 18.75 | 3.25 | 20.13 | 1079 | 41.35 |
| 外区版移动 | 720 | 49.81 | 42.01 | 22.82 | 1.85 | 18.70 | 2.96 | 20.07 | 1079 | 41.35 |

合成版开启新草花投影，与关闭组差约 0.42 FPS。样本较短，保留投影。DM 上一阶段的 76.07 FPS 关闭了 16 批大范围草木投影，口径不同。合成图还有 1162/1200 帧超过 16.67 ms。外区版花谷 53.23 FPS、广场 47.31 FPS。稳定 60 FPS 尚未达到。后续优先处理超大植被批次的空间分块、远处投影代理、广场建筑合批和剔除。保留现有细节，重复测量后再决定取舍。

运动验证沿每处 3.616 m 的短路线推进并转头，用 720 帧实际位姿对比。查看[验证输出](MotionMatch.txt)、[DM 轨迹](WalkOld/Trajectory.csv)、[合成轨迹](WalkNew/Trajectory.csv)和[外区轨迹](WalkFinal/Trajectory.csv)。只有起点和终点照片及逐帧数据，未录制连续视频。大范围跑图、正式角色、导航、玩法、室内与打包性能不在本轮。

## 交接和回退

[关卡检查](Audit.json) / [重开日志](FinalCheck.log) / [汇总](Timings.csv) / [相机与哈希](Metrics.json)。L_Garden、L_Day、L_Cape 分别静态检查 5,807 个通道采样、2,781 个地面探测、357 个桥墩命中和 24 条通视线，无新增阻挡或缺地面。首次检查打印字段名不匹配，已修复并完整重跑。原有导航导出高面数警告仍保留。

| 组与日志 | 关卡与姿态表 | FPS 与逐帧表 | GPU 有效帧 | 三角面有效帧 |
|---|---|---:|---:|---:|
| [Base1](Base1/Runtime.log) | [L_Matte](Base1/ViewsMeasured.csv) | [48.48](Base1/Frames.csv) | 600/600 | 594/600 |
| [Base2](Base2/Runtime.log) | [L_Matte](Base2/ViewsMeasured.csv) | [48.13](Base2/Frames.csv) | 600/600 | 504/600 |
| [Light1](Light1/Runtime.log) | [L_Air](Light1/ViewsMeasured.csv) | [47.86](Light1/Frames.csv) | 600/600 | 565/600 |
| [Art](Art/Runtime.log) | [L_Garden](Art/ViewsMeasured.csv) | [50.07](Art/Frames.csv) | 600/600 | 582/600 |
| [Day1](Day1/Runtime.log) | [L_Day](Day1/ViewsMeasured.csv) | [50.06](Day1/Frames.csv) | 600/600 | 593/600 |
| [Day2](Day2/Runtime.log) | [L_Day](Day2/ViewsMeasured.csv) | [49.99](Day2/Frames.csv) | 600/600 | 581/600 |
| [Shadows](Shadows/Runtime.log) | [L_Stamp](Shadows/ViewsMeasured.csv) | [50.44](Shadows/Frames.csv) | 600/600 | 590/600 |
| [WalkOld](WalkOld/Runtime.log) | [L_Matte](WalkOld/ViewsMeasured.csv) | [47.49](WalkOld/Frames.csv) | 720/720 | 561/720 |
| [WalkNew](WalkNew/Runtime.log) | [L_Day](WalkNew/ViewsMeasured.csv) | [49.66](WalkNew/Frames.csv) | 720/720 | 712/720 |
| [WalkFinal](WalkFinal/Runtime.log) | [L_Cape](WalkFinal/ViewsMeasured.csv) | [49.81](WalkFinal/Frames.csv) | 720/720 | 710/720 |
| [Coast](Coast/Runtime.log) | [L_Cape](Coast/ViewsMeasured.csv) | [50.10](Coast/Frames.csv) | 600/600 | 589/600 |

[美术启动脚本](Open.ps1)只指定本次编辑器打开的图。[测量工具](../../../../../Saved/DM_Meter/README.md)与[移动工具](../../../../../Saved/DN_Motion/README.md)仅对拍摄命令启用。原项目没有默认启用它们。

[增量包](AsterDN.zip)含 Content/AsterDN 下 58 个文件，需要原项目和 Gate、TownStudyDJ、CliffStudyDK、FacetStudyDL、SolsticeDM 依赖。旧文件和解压回读均核对 [SHA-256](FinalChecks.json)。回到 DM 直接打开 /Game/SolsticeDM/L_Matte。若需撤出 DN，关闭编辑器并确认后续没有新引用，再将 Content/AsterDN 整目录另存到 Content 外。全局配置和启动地图不需要恢复。
