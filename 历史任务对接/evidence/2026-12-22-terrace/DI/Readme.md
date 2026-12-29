# 海崖小镇 · Dispatch 室外候选关卡

2026-12-28 · MAP-BLOCKOUT-001 / DEMO-EXP-001 · [24 组三版同机位对照](Compare.html) · [全镇俯瞰](Light/13_Townscape.png) · [全地图](Light/12_World.png)

## 在原工程里打开

打开 [Dispatch.uproject](../../../../../Dispatch.uproject)，在内容浏览器进入 **Content / Gate / Exterior**，双击 **L_CliffTown**。默认入口仍是原主菜单。推荐在编辑器的透视视口用 Lit 查看，采用游戏曝光。工程按用户要求保留原全局渲染配置。若需复现本机测试的 D3D11 路径，在当前目录运行 [OpenTown.ps1](OpenTown.ps1)。该脚本只为当前进程选择图形接口和缓存目录，不会改启动地图。

三张地图都在原项目。对照版保留 DH 光照并统一相机曝光。仅材质版的光照参数与对照版相同。最终版另加日光天空、桥台岩座、树冠与水岸，比较光影时也会看到这三处几何变化。摄影插件从 Saved 下的测试目录单独挂载，只有命令行拍摄时启用，地图没有摄影插件或 GateLab 类引用。主角、HUD、任务与 NPC 均未启用。保留原有室内布置和三批室内材质。

## 现场看什么

- [广场](Light/03_Piazza.png) / [树池近景](Light/26_SquareStone.png) / [巷道近景](Light/25_StreetStone.png)。下层街巷采用较小的砂岩，广场按原台面换为暖灰石灰岩。用石材分块、偏色、颗粒、磨边和高度差形成微凹缝，实际地面碰撞保持原样。非金属，单独控制粗糙度、法线强度与高光。主阶、挡墙、教堂前庭和桥面分别绑定材质。
- [临街房屋](Light/02_EntryLane.png) / [主街](Light/20_MainStreet.png) / [教堂](Light/09_Church.png)。灰泥有砂粒与近地旧化。木料采用纵向纤维和节疤，红蓝瓦保留起伏几何，玻璃利用观察方向和掠射反射改变明暗。室外 149 个材质槽改绑，未改原共享材质。
- [桥侧](Light/08_TwinArch.png) / [反面](Light/DI_BridgeReverse.png) / [基脚](Light/DI_PierShoe.png)。原承台下沿 429 个探测点已在地表之下，最浅约 4.74 米。新加分段承台、斜岩座及碎石。两孔 24 条通视线保持，见 [桥墩检测](../CD_Export/DI/Bridge/Contact.json)。[罗盘与桥面](Light/18_Passage.png) 沿用原通行面。
- [城门土路](Light/01_Gate.png) / [花谷](Light/29_Meadow.png) / [瀑布湖岸](Light/DI_HighCascade.png) / [水磨](Light/DI_MillRavine.png)。地面使用世界尺度细节与原分区图集。树冠补强 33 株，新增落水台、接岸岩石、碎屑和草簇。落水带使用有方向的色纹。水花为风格化表面，未做流体模拟。

## 光影设置和性能

最终关卡的 Sun 俯角 41°，Yaw 98°，强度 4.35，光源角 4.15°。接触阴影长度 16 厘米。天空光强度 0.74，实时捕获，体积云底高 2.35 公里、厚度 3.2 公里。高度雾密度 0.0054，49 米开始。全局后期体积在本关卡采用手动曝光补偿 +0.17 EV，关闭物理相机曝光和运动模糊，使用屏幕空间间接光、屏幕空间反射及环境遮蔽。未全局切换 Lumen 或光追。参见 [关卡重开实测](Safety.json) 和 [灯光组装](DI_light.py)、[最终调整](DI_edges.py)。

| 范围 | 地图 | 平均 FPS | 帧时间中位数 ms | P95 ms | 证据 |
|---|---|---:|---:|---:|---|
| 原版 DH | [L_DHReference](../../../../../Content/Gate/Exterior/L_DHReference.umap) | 51.01 | 20.06 | 23.68 | [分镜统计](Base/ViewsMeasured.csv) · [原始帧时间](Base/Frames.csv) · [运行日志](Base/Runtime.log) |
| 仅换室外材质 | [L_Paving](../../../../../Content/Gate/Exterior/L_Paving.umap) | 51.50 | 20.07 | 23.01 | [分镜统计](Materials/ViewsMeasured.csv) · [原始帧时间](Materials/Frames.csv) · [运行日志](Materials/Runtime.log) |
| 材质、光影和室外补强 | [L_CliffTown](../../../../../Content/Gate/Exterior/L_CliffTown.umap) | 49.41 | 20.78 | 24.10 | [分镜统计](Light/ViewsMeasured.csv) · [原始帧时间](Light/Frames.csv) · [运行日志](Light/Runtime.log) |

UE 5.6.1 Development Editor，RTX 4050 Laptop，D3D11，1600 × 900，真实项目 -game 离屏相机，无垂直同步、关闭纹理流送。每个机位等待资产和着色器编译完成，预热 35 帧再记录 60 帧。每版共 1,440 帧。均值用总帧数除以采样总时长，P95 取合并帧时间的第 95 百分位。各机位是静态视角，未计加载和存图。数值不外推到打包版、默认 DX12、开启角色的场景或其他设备。[核对数据](Evidence.json) 记录每张原始 PNG 的 SHA256、相机及分镜性能。

## 验证和回退

[最终关卡检查](CheckC.log) 重开三张候选图，原 52 个网格引用、位置和碰撞类型一致，灯光版共 55 批。沿原始路径做 4,313 次净空和桥基增量检查，发现阻挡 0 处，桥基侵入 0 处。2,283 个落脚点均命中地面。另有 162 条直接射线命中新桥基的阻挡面。此项不验证 NPC 导航或正式角色交互。UE 对部分高面数网格的复杂碰撞仍有警告，后续做性能预算时应单独处理。

1. 随时可关掉候选图，重新打开原来的地图。原启动配置、GameMode、主图和已有玩法数据均未替换。
2. 变更全集在新增的 **Content/Gate/** 目录，共 310 个文件。[新增文件清单](AddedFiles.json) 含哈希。完整撤回时，先关闭 UE，检查之后有无别的关卡引用此目录，在保留新改动的前提下将此目录移出 Content。后续若增加文件或出现同名变动，应先单独备份。无需覆盖其他目录。
3. [候选资源包](Dispatch_CliffTown_Overlay.zip) 只含项目内新增内容，需保持 Content/Gate 路径。可用 [SHA256](Dispatch_CliffTown_Overlay.sha256) 核对。未包含引擎、源码或原项目其它资产。
4. [变更前备份](../../../../../Saved/TownArtReview/Backup/PreTown.zip) 保存当时的 Dispatch.uproject、Config、Source 和 Content。[完整性记录](Integrity.json) 核对原项目 3,275 个文件和迁入的 232 个来源文件。备份在 Saved，清理 Saved 前须另存。摄影脚本仅位于 [独立测试目录](../../../../../Saved/DF2_1A/Audit/TC_Run.ps1)，不影响关卡单独打开。

当前为室外候选。近景石缝局部仍偏深，远山部分轮廓、外围树木和谷底岩块保留简化造型，水磨侧谷的部分次级水流被岩石遮挡。全图最终美术待人工评图。
