# 边境手记 · 松岸与花谷

2026-12-28 · MAP-BLOCKOUT-001 / DEMO-EXP-001 · UE 5.6.1 · 候选交付，待人工评图

**查看 /Game/CypressDO/L_Harbour**　[17 个固定机位与移动前后对照](Compare.html)　[主树](Final/Linden.png)　[草花](Final/Flower.png)　[远楼](Final/Distant.png)　[海崖](Final/09_ShoreNear.png)　[瀑布](Repeat/DO_Bank.png)　[湖岸俯瞰](Repeat/DO_Pool.png)　[全图](Final/12_World.png)

## 本轮变化

原项目 /Game/AsterDN/L_Cape 留作基线。新关卡保存天穹、曝光、色调映射、雾和主光的既有设置。[UE 重开核对](Audit.json)含旧图 84 个、新图 144 个静态网格组件与光照属性。没有改动位置既定的建筑、桥梁、道路、台基、室内和游戏数据。实际重建的是部分石山表面、岸边石块和自然物，旧图仍可直接打开。

- 广场主树保留原树干和根位，改用错层叶簇、透光叶缘和树皮色块。南岸 34 株和瀑布 4 株树换为可重复使用的针叶及阔叶原型，树干与枝叶使用不同材质。
- 花谷分为五个地形块，包含 13,208 丛草、1,518 朵花和 30 块石。另加 41 处共 506 株高低错落的花群，避免细草把花色全部遮住。左坡改为顺着坡度露出零散土石，近处保留投影，两块背坡不投影。
- 23 个岩体从旧批次中裁出，按裸露面与层理错开切面。瀑布分三段，沿水流加入破浪与白沫。用实测湖岸、浅水和石块分布控制水色。岛礁和左岸用深浅石块、苔层和矮灌木衔接。
- [可复用资产、源模型与接地记录](Assets.md)。第一轮 L_SouthPass 仅作中间记录。After 保存岩体最后回退前的过程图，First 与 Near 为补植前。请以 Final、Repeat 和 WalkAfter 为准。

## 实测

i5-12450H 与 RTX 4050 Laptop，原 Dispatch.uproject，D3D11 SM5，离屏 1600 × 900，11 个画质组均为 3，关闭垂直同步和纹理流送。曝光补偿 +0.17 EV，太阳俯角 58° 和偏航 150°。固定机位每处预热 70 帧，再测 300 帧。四个主要机位各测两轮，第二轮逆序。其他机位只查画面，不并入主组数字。下表的谷镇只统计花谷和广场。各线程耗时与 GPU 会重叠，不能相加。

| 范围 | 帧 | FPS | 1% Low | P95 ms | 游戏 ms | 渲染 ms | RHI ms | GPU ms | 绘制/帧 | 百万三角/帧 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DN 四区固定 | 2400 | 57.91 | 41.24 | 22.38 | 1.94 | 16.34 | 2.95 | 17.19 | 727 | 32.91 |
| DO 四区固定 | 2400 | 64.86 | 30.04 | 27.74 | 1.83 | 15.14 | 4.51 | 15.12 | 840 | 25.66 |
| DN 谷镇固定 | 1200 | 49.90 | 40.86 | 22.95 | 2.01 | 18.74 | 3.28 | 20.03 | 1073 | 41.04 |
| DO 谷镇固定 | 1200 | 56.41 | 28.74 | 29.67 | 1.84 | 17.33 | 4.97 | 17.66 | 1189 | 33.60 |
| DN 四区移动 | 1440 | 58.11 | 41.34 | 22.58 | 1.88 | 16.27 | 2.79 | 17.14 | 731 | 33.01 |
| DO 四区移动 | 1440 | 64.34 | 30.76 | 28.51 | 1.88 | 15.28 | 4.63 | 15.19 | 846 | 25.53 |
| DN 谷镇移动 | 720 | 49.70 | 40.64 | 23.02 | 1.99 | 18.78 | 3.20 | 20.11 | 1079 | 41.32 |
| DO 谷镇移动 | 720 | 56.27 | 30.17 | 30.12 | 1.95 | 17.39 | 5.03 | 17.68 | 1198 | 33.46 |

| 位置 | DN 固定 | DO 固定 | DO 固定 1% Low | DN 移动 | DO 移动 | DO 移动 1% Low |
|---|---:|---:|---:|---:|---:|---:|
| 花谷 | [52.94](Base/29_Meadow.png) | [60.30](Final/29_Meadow.png) | 31.76 | [53.00](WalkBefore/29_Meadow.png) | [60.43](WalkAfter/29_Meadow.png) | 31.86 |
| 广场 | [47.18](Base/03_Piazza.png) | [52.98](Final/03_Piazza.png) | 27.10 | [46.78](WalkBefore/03_Piazza.png) | [52.64](WalkAfter/03_Piazza.png) | 29.35 |
| 南岸 | [60.43](Base/03_ShoreRoad.png) | [72.62](Final/03_ShoreRoad.png) | 36.21 | [60.97](WalkBefore/03_ShoreRoad.png) | [71.90](WalkAfter/03_ShoreRoad.png) | 36.07 |
| 瀑布 | [80.41](Base/DI_HighCascade.png) | [80.36](Final/DI_HighCascade.png) | 40.94 | [82.05](WalkBefore/DI_HighCascade.png) | [78.60](WalkAfter/DI_HighCascade.png) | 35.27 |

四区固定均值从 57.91 升至 64.86 FPS。新图平均每帧多提交 112 次绘制，按有效帧计算的多遍三角面总量约减少 22.0%。这是材质、植被、分块和岩体同时变化后的结果。第 1 轮广场出现 33.39 ms 的 P99 帧时。两轮合计有 844/2400 帧超过 16.67 ms。稳定 60 FPS 未通过，应继续优先定位广场及移动低帧。保留常见视角的近景投影与真实成本。

运动测试每处约 3.62 m，360 帧，以同一镜头曲线轻微转向。已[比较 1,440 组相机位姿](MotionMatch.txt)，保留[原轨迹](WalkBefore/Trajectory.csv)和[新轨迹](WalkAfter/Trajectory.csv)。只有起终点实景和逐帧数据，未录制视频。未接角色或玩法，不能推算为打包长时间跑图帧率。

### 低帧交叉检查

[不用扩展计数的补测](Controls.json)使用相同机位、画质和采样长度，顺序为[DO](ControlDO/Frames.csv)再[DN](ControlDN/Frames.csv)。DO 四区平均 64.98 FPS、1% Low 30.08 FPS，与主测相近。DN 此次为 46.53 和 29.20 FPS，南岸再次降至 33.36 FPS，与早先的 DN 主测差异很大。两次测量不在同一时段，场景和采集方式的影响不能完全分离。主测低帧变差的现象需要保留，但不能断言由本次资产改动单独引起。

DO 主测在花谷与广场的 1,200 帧中有 167 帧超过 25 ms。这些帧的墙钟耗时中位数为 29.03 ms，渲染线程 28.84 ms、GPU 18.18 ms。GPU 为异步采样，下一步应在同一时间窗口交错跑两版，并对照渲染线程提交和等待。不能只依靠平均帧率宣布通过。

## 证据和限制

[采集数据](Timings.csv) / [指标与机位校验](Metrics.json) / [性能工具说明](../../../../../Saved/DM_Meter/README.md) / [移动脚本](Mobile/Motion.ps1)。1% Low 以最慢 1% 帧的平均时长换算。GPU 是最近可用的异步硬件计时，固定新图有 35 次可能复用前一结果，0 次计时缺口。三角面计数没返回的帧只排除该列，帧率仍按全部墙钟样本计算。表中链接依次打开运行日志、机位表及原始逐帧数据。

| 组 | 关卡 | 四区 FPS | 1% Low | GPU 有效帧 | 三角面有效帧 |
|---|---|---:|---:|---:|---:|
| [Base](Base/Runtime.log) | [L_Cape](Base/ViewsMeasured.csv) | [57.94](Base/Frames.csv) | 42.10 | 1200/1200 | 1178/1200 |
| [BaseRepeat](BaseRepeat/Runtime.log) | [L_Cape](BaseRepeat/ViewsMeasured.csv) | [57.88](BaseRepeat/Frames.csv) | 40.46 | 1200/1200 | 1178/1200 |
| [WalkBefore](WalkBefore/Runtime.log) | [L_Cape](WalkBefore/ViewsMeasured.csv) | [58.11](WalkBefore/Frames.csv) | 41.34 | 1440/1440 | 1402/1440 |
| [Final](Final/Runtime.log) | [L_Harbour](Final/ViewsMeasured.csv) | [64.40](Final/Frames.csv) | 29.26 | 1200/1200 | 957/1200 |
| [Repeat](Repeat/Runtime.log) | [L_Harbour](Repeat/ViewsMeasured.csv) | [65.32](Repeat/Frames.csv) | 30.86 | 1200/1200 | 990/1200 |
| [WalkAfter](WalkAfter/Runtime.log) | [L_Harbour](WalkAfter/ViewsMeasured.csv) | [64.34](WalkAfter/Frames.csv) | 30.76 | 1440/1440 | 1125/1440 |

[复验记录](FinalQA.log)对原版和新图分别执行 7,629 个通道采样、3,389 个落脚点和 24 条桥孔观察线，均未新增阻挡或缺地面，357 个桥墩采样均命中。已有的导航大网格导出警告仍在。检查为静态抽样，未测试重新寻路。

原岩体内部相交没有全部消除。先细分后位移的过程中发现新增相交，最终导入 DOSecure 两档，按同一细分网格逐个岩体校正，位移未留下新增的内部相交对，详见 [几何记录](StrataQA/Folds.json)。瀑布背后部分斜切缝仍偏直，远山与个别远树仍有大块轮廓。水帘使用几何与材质，不含流体模拟；镜头外区域和全图审美未签收。

## 回退

原图为 /Game/AsterDN/L_Cape。打开 [Open.ps1](Open.ps1) 可查看临时启动方式，默认启动配置保持原样。[增量包](CypressDO.zip)只含 Content/CypressDO 内 77 个文件，依赖原项目和 Gate、TownStudyDJ、CliffStudyDK、FacetStudyDL、SolsticeDM、AsterDN。源文件和增量包均按 [SHA-256 清单](FinalChecks.json) 校验。需要撤出时先关闭编辑器，确认后续关卡无引用后再把 Content/CypressDO 整目录移出 Content 另存。Saved 下的测量工具只随拍摄命令加载。
