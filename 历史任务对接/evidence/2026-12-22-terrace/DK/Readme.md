# 教堂下至桥头 · DK 岩壁样段

2026-12-28　｜　MAP-BLOCKOUT-001 / DEMO-EXP-001　｜　[12 组实景对照](Compare.html) · [岩壁断面](Sections.html)

在 [Dispatch 原工程](../../../../../Dispatch.uproject) 中打开 **Content / CliffStudyDK / L_Inlet**。本机可用 [OpenCliff.ps1](OpenCliff.ps1) 以 D3D11 启动编辑器。L_RockCut 仅为过程试切。DJ、DI 和旧主关卡保留。角色、正式玩法、室内和外围海岸等区域均未推进。

## 本轮看图

| 位置 | 旧版 | DK | 复核点 |
| --- | --- | --- | --- |
| 教堂下部 | [DJ](Before/DJ_ChapelLedge.png) | [DK](Final/DJ_ChapelLedge.png) | 旧直线黑缝和贴石已移除，主岩面沿斜层切入 |
| 对岸 | [DJ](Before/DJ_BridgeToe.png) | [DK](Final/DJ_BridgeToe.png) | 墙角下方的错位断面与岩阶草簇 |
| 外轮廓 | [DJ](Before/DK_SeaFace.png) | [DK](Final/DK_SeaFace.png) | 同一段崖壁与平台之间的接合 |
| 反向墙根 | [DJ](Before/DJ_ReverseBank.png) | [DK](Final/DJ_ReverseBank.png) | 砌体和天然岩层交界 |
| 桥孔 | [正向](Final/08_TwinArch.png) | [反向](Final/DI_BridgeReverse.png) | 保留桥拱、中墩和原桥脚 |
| 对岸街面 | [DJ](Before/DK_OnStreet.png) | [DK](Final/DK_OnStreet.png) | 原街面上方 1.65 米，保留栏杆真实遮挡 |
| 海侧转角 | [首次外侧复核](New/DK_Promontory.png) | [修边后](Final/DK_Promontory.png) | 修复旧海崖切边外露的锯齿 |
| 全镇 | [DJ](Before/13_Townscape.png) | [DK](Final/13_Townscape.png) | 以原全镇机位查看影响范围 |

先按四机位检查整体形体。第一轮 Test 偏圆，Later 重切两岸岩阶，Study 调整层理和断面。一次桥孔射线被近侧突起遮住，随后向内收回岩肩，重新检查近远网格。New 为十二机位诊断，Final 才是修边后的交付画面。最终仍只覆盖这一段的 12 个观察点。

## 实际几何

- [裁切清单](Replaced.json) 记录旧地形 4,273 个三角面和旧岩体 10,511 个三角面在副本内移除。移除原 DJCliff 84,740 面整批；DJSeat 只保留原砌筑支撑 2,720 面。旧草块与原高度不符的灌木按组件剔除，墙藤保留。前后精确网格数量以 [UE 重开记录](Audit.json) 为准。
- 从原地形和旧岩外包络建立连续标量场，重塑两岸的斜层、错台与退进关系，再提取相连的单一主岩面。近档 70,314 面，远档 13,567 面，屏幕占比阈值 0.47。过渡带沿原地形下方收口，最小埋深近档 2.25 米、远档 2.09 米。保留的旧海崖 162 条切边经过 [退入复核](Shore.json)，采样最小埋深 1.61 米。
- [四条断面](Sections.json) 总计 688 组有效双向对照。教堂侧和镇侧水平轮廓绝对位移中位数约 0.79 米和 1.67 米。沿相同断面同时存在内削与外伸。外轮廓数据来自导出网格的水平射线，未把光影变化当成几何位移。
- [植物记录](Plants.json) 共 88 处岩生草或灌丛根点，根据实际表面法线、坡度和周围空间选取，合在一个无碰撞装饰批次。岩面苔色由第二套 UV 储存的坡面权重驱动。没有把绿斑做成平面贴片。
- [墙根采样](Seats.csv) 包含 181 个本段内侧接触点。外缘样点中一处 C1 的 90 米标高属于挑出的边线，其内侧有对应的结构基础，未将岩石抬入阶梯。[导出前复核](Contact.json) 记录近远档共用的 24 条桥孔射线、每档 315 个中墩底部探测点和 2,322 个裁切顶点的覆盖检查。

## Dispatch 复验

原项目 [引擎日志](VerifyB.log) 显示重开了 L_TownStudy 和 L_Inlet。DJ 的 80 批网格中 72 批完全相同。保留的批次位置和碰撞类型未改。双拱桥和原承台网格未改。新岩体使用真实三角网格碰撞；植物不附加碰撞。抽测 5,807 个通道点、2,781 个地面点，未发现净空侵入或支撑缺失。桥墩下 357 条短射线均命中新岩体，朝两孔的 24 条观察射线没有被新岩体截断。此项验证中央视线，不代表特定机位能看到完整拱圈。保留原项目复杂碰撞网格警告，不代表已验证角色或导航。

原项目 UE 5.6.1，RTX 4050 Laptop，D3D11，1600 × 900。保留原日光方向、强度和 +0.17 EV。12 组机位均在原 Dispatch 运行，摄影模式不生成 Pawn 或 HUD，每机位预热 35 帧再统计 60 帧。[DJ 运行](Before/Runtime.log) / [DK 运行](Final/Runtime.log) · [机位匹配与性能](Evidence.json)

| 固定镜头 | 平均 FPS | 帧时间中位数 | P95 | 最慢单帧 |
| --- | ---: | ---: | ---: | ---: |
| DJ | 48.59 | 20.61 ms | 22.95 ms | 24.96 ms |
| DK | 49.12 | 20.37 ms | 22.67 ms | 33.36 ms |

均值接近，DK 最慢单帧更长。不据此推定全图实走或打包版性能。局部近看部分断面仍偏圆，背光处的岩缝较深，原挡墙的深色石脚在个别转角还能看到。样板需独立目视确认，未推广至花谷、海岸和西北外山。

## 回退

仍可打开原 [DJ 关卡](../../../../../Content/TownStudyDJ/L_TownStudy.umap)。[新增目录压缩包](CliffStudyDK_Overlay.zip) 依赖现有 [DI](../DI/Readme.md) 与 [DJ](../DJ/Readme.md) 目录。27 个文件逐项校验，见 [哈希清单](Checks.json)。移除候选时关闭编辑器，确认没有后续引用或本地编辑后，仅把 Content/CliffStudyDK 移出工程。原项目 3,275 个文件、DI 310 个文件、DJ 37 个文件与既有清单一致。
