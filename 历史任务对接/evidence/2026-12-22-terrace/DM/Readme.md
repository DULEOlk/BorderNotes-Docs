# 边境手记 · 风过花谷

2026-12-28 · MAP-BLOCKOUT-001 / DEMO-EXP-001 · 原 Dispatch 项目 UE 5.6.1 · 室外画面待人工验收

[六机位拖动对照](Compare.html)　[逐场景测量表](Timings.csv)　[逐关卡检查](Audit.json)　[日光预设](sea.json)　[资源核查](Resources/DL_Resources.md)

## 候选与推荐

建议先在 [花谷看 B 的新光影](B1/29_Meadow.png)，再对照 [C 的岩面和路肩](SurfaceB/29_Meadow.png)。B 保留岩面肌理，C 的山体和城墙更像成片的色块，适合作为本次柔和方向的美术试件。C 的花谷路心仍有一道土色分界，B 和 C 的旗影、远处树冠和露台花盆仍有明显的几何轮廓。两版均保留原地形、房屋和路线，未扩展至新区域。

- **A**　/Game/FacetStudyDL/L_HighSun 是 DL 留档。用户反馈光影偏写实。
- **B**　/Game/SolsticeDM/L_SeaGlass 是只改天空和光影的独立版。原图 81 个非天空静态网格组件的网格、变换、材质、碰撞和投影开关一致。另一个天穹组件沿用原形状，另设朝向和材质。没有后期滤镜或自动曝光改动。
- **C**　/Game/SolsticeDM/L_Matte 从 B 复制，在独立目录内仅改变 143 处材质绑定。保留墙角和坡面，岩层、暖土路用较大的色块，压低屋瓦、外墙和铺地法线与镜面反光。第一次试验使部分花瓣背光过暗，已撤销 16 批叶色改动。Surface 目录只留作反例，SurfaceB 为实际保留版本。[材质记录](InstanceMap.json)
- **测试**　/Game/SolsticeDM/L_Probe 只对 B 临时关掉 [16 批植被投影](ProbeOnly.json)。地面和树冠照常可见。用于定位成本，不能当作美术候选。A、B、C 均保留植被投影。

## 光影和空气层次

晴昼时间固定。太阳高度 58°、偏航 150°，曝光补偿 +0.17 EV，SSGI、SSR、AO、315 m 动态阴影距离与 4 级阴影均保留。B、C 使用同一套 [8192 × 2048 自制天穹](SeaGlass.png)，按方位排布几组弧形云层，浅暖青地平线向天青过渡。太阳强度 4.55 → 3.58，RGB 255 / 231 / 192，阴影强度 0.735，光源角 8.2°，镜面响应 0.16，接触影长 7 cm。填充光 1.15，暖反弹光 0.56，天空光强度 0.9，天空光 RGB 231 / 225 / 255。高度雾从 26 m 开始，密度 0.0136，上限 0.61。没有天气、日夜或游戏逻辑。美术方向取柔和的冷暖关系，保留海岛花草和屋顶固有色。

## 性能实测

Intel i5-12450H，D3D11 选中 RTX 4050 Laptop，SM5，1600 × 900 画面输出。日志中 11 个画质组均为 3。关闭垂直同步和纹理流送，离屏运行原项目 -game，自由相机，无 Pawn、HUD 或正式玩法。本次测量不等同打包实走。每机位预热 70 帧，采集 300 帧。按 A1、B1、B2、A2 顺序启动，第二轮反向拍摄。统计所有墙钟帧，1% Low 由最慢 1% 的平均用时换算。CPU 各线程可与 GPU 重叠，不能相加。三角面计数为多通道提交量，场景模型面数另计。GPU 时序异步，B 两轮中 7 次可能复读，0 次历史缺口，三角面均值仅用 3506/3600 个有效样本。

| 条件 | FPS | 1% Low | P95 ms | 游戏 ms | 渲染 ms | RHI ms | GPU ms | 绘制/帧 | 百万三角/帧 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| DL 旧光 · 两轮 | 53.83 | 37.24 | 23.59 | 2.17 | 17.57 | 3.33 | 18.52 | 752 | 36.80 |
| DM 柔光 · 两轮 | 53.97 | 38.99 | 22.91 | 2.12 | 17.51 | 3.21 | 18.46 | 752 | 36.76 |
| DM 柔光与材质 · 单轮 | 54.47 | 40.92 | 22.63 | 1.89 | 17.32 | 2.80 | 18.30 | 752 | 36.73 |
| 关闭植被投影 · 仅测试 | 76.07 | 52.69 | 17.07 | 1.84 | 12.03 | 2.76 | 13.11 | 706 | 22.88 |

| 机位 | A FPS | B FPS | B 1% Low | B GPU ms | B 绘制/帧 | C FPS | 无植被投影 FPS |
|---|---:|---:|---:|---:|---:|---:|---:|
| 花谷 | [51.07](A1/29_Meadow.png) | [50.90](B1/29_Meadow.png) | 40.57 | 19.64 | 852 | [51.54](SurfaceB/29_Meadow.png) | [72.49](Probe/29_Meadow.png) |
| 广场 | [45.61](A1/03_Piazza.png) | [45.72](B1/03_Piazza.png) | 37.78 | 21.86 | 1256 | [46.00](SurfaceB/03_Piazza.png) | [62.21](Probe/03_Piazza.png) |
| 城门 | [49.00](A1/01_Gate.png) | [49.42](B1/01_Gate.png) | 42.23 | 20.23 | 1043 | [49.86](SurfaceB/01_Gate.png) | [68.51](Probe/01_Gate.png) |
| 南岸小路 | [59.71](A1/03_ShoreRoad.png) | [59.93](B1/03_ShoreRoad.png) | 43.89 | 16.51 | 431 | [60.73](SurfaceB/03_ShoreRoad.png) | [84.96](Probe/03_ShoreRoad.png) |
| 海景露台 | [63.97](A1/DL_Sea.png) | [64.39](B1/DL_Sea.png) | 45.16 | 15.35 | 364 | [64.74](SurfaceB/DL_Sea.png) | [91.87](Probe/DL_Sea.png) |
| 教堂 | [58.29](A1/09_Church.png) | [58.12](B1/09_Church.png) | 45.89 | 17.20 | 564 | [58.65](SurfaceB/09_Church.png) | [85.10](Probe/09_Church.png) |

- 旧 DL 曾记录南岸约 32 FPS。使用旧相机计时代码的同机位长窗口对照，旧图 60.78 FPS，新光 60.26 FPS。本轮没有重现当时的持续低帧。测试时段及预热、采集长度与历史不同，不能据此宣称问题解决。
- 只改光对总体速度影响很小。B 有 2640/3600 帧超过 16.67 ms。广场开销最高。诊断副本较 B 每帧 GPU 均值少 5.36 ms，提交量少约 13.88 百万三角。单轮实验说明植被阴影值得优先处理，不能单独解释历史低帧。
- 下一步先按空间切分覆盖范围大的 16 个单档植被批次，对草、树分设远档和投影代理，保留近景投影和草根接触，再查可重复树种的实例化与遮挡。16 批约 462.66 万三角，已共用一个材质，单纯合并材质很难解决顶点开销。若广场仍慢，检查屋顶与外墙的可见性、材质槽和多遍提交。用相同机位和连续移动复测。稳定 60 FPS 为建议目标，尚未达到。

## 原始资料和回退

[采集工具与字段说明](../../../../../Saved/DM_Meter/README.md) · [性能拍摄脚本](Meter.ps1) · [原相机对照脚本](Trial.ps1) · [指标和截图校验](Metrics.json)。各行依次链接日志、姿态表、逐帧表。未开扩展统计的两组对照保留墙钟用时。

| 组 | FPS | 1% Low | 三角面有效帧 | GPU 有效帧 |
|---|---:|---:|---:|---:|
| [A1](A1/Runtime.log) | [53.45](A1/ViewsMeasured.csv) | [36.12](A1/Frames.csv) | 1773 | 1800 |
| [B1](B1/Runtime.log) | [53.87](B1/ViewsMeasured.csv) | [39.84](B1/Frames.csv) | 1750 | 1800 |
| [B2](B2/Runtime.log) | [54.07](B2/ViewsMeasured.csv) | [38.43](B2/Frames.csv) | 1756 | 1800 |
| [A2](A2/Runtime.log) | [54.23](A2/ViewsMeasured.csv) | [39.85](A2/Frames.csv) | 1737 | 1800 |
| [BaseControl](BaseControl/Runtime.log) | [54.43](BaseControl/ViewsMeasured.csv) | [42.07](BaseControl/Frames.csv) | — | — |
| [LightControl](LightControl/Runtime.log) | [54.23](LightControl/ViewsMeasured.csv) | [40.25](LightControl/Frames.csv) | — | — |
| [SurfaceB](SurfaceB/Runtime.log) | [54.47](SurfaceB/ViewsMeasured.csv) | [40.92](SurfaceB/Frames.csv) | 1737 | 1800 |
| [Probe](Probe/Runtime.log) | [76.07](Probe/ViewsMeasured.csv) | [52.69](Probe/Frames.csv) | 1777 | 1800 |

UE 重开两张美术副本，每张静态抽查 5,807 个通道点、2,781 个落脚点、357 个桥基点和 24 条桥孔视线，未发现新增问题。[复核日志](FinalQA.log)保留原大网格导航警告。仅检查室外地图，不作导航、角色或室内验收。

推荐在原 Dispatch 内容浏览器直接打开候选，也可用 [OpenSun.ps1](OpenSun.ps1) 临时指定关卡。主图、启动配置和原角色项目均未改变。[增量包](SolsticeDM.zip)仅含 Content/SolsticeDM 内的 31 个文件，依赖现有项目和 Gate、TownStudyDJ、CliffStudyDK、FacetStudyDL。前代文件与新增包已逐项回读[校验](FinalChecks.json)。回退直接打开原 L_HighSun。若需撤出候选，先关闭编辑器并确认没有后续引用，再将 Content/SolsticeDM 整目录移出 Content 另存。性能插件仅本次命令行加载，位于 Saved/DM_Meter，旧工具仍在 Saved/DF2_1A。
