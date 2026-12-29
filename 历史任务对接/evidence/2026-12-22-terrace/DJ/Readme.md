# 海崖小镇 · DJ 局部样板

2026-12-28　｜　MAP-BLOCKOUT-001 / DEMO-EXP-001　｜　[24 组原位实景对照](Compare.html)

## 在 Dispatch 查看

在 [Dispatch.uproject](../../../../../Dispatch.uproject) 里打开 **Content / TownStudyDJ / L_TownStudy**。该独立样板引用上一版 Content/Gate 的网格与材质。原关卡 [L_CliffTown](../../../../../Content/Gate/Exterior/L_CliffTown.umap) 仍可打开。默认主菜单保持原有设置。[OpenStudy.ps1](OpenStudy.ps1) 可在本机以测试用的 D3D11 编辑器路径直接进入样板。

本次是镇内室外示范。未改房位、双拱桥、主路、台地和室内。没有接入玩家、角色、NPC 或玩法。花谷和海岸仍沿用 DI。是否推广取决于人工评图。

## 分区查看

| 样板 | DI 原版 | DJ 实景 | 本轮检查点 |
| --- | --- | --- | --- |
| 进城巷 | [原街面](Before/25_StreetStone.png) | [近景](Final/25_StreetStone.png) · [入口](Final/02_EntryLane.png) | 延续原铺装规格，减小深缝范围并降低缝色对比。局部有 472 块浅埋边缘的石板 |
| 广场 | [原树池](Before/03_Piazza.png) | [整树](Final/03_Piazza.png) · [仰看枝叶](Final/43_Boughs.png) · [树池边缘](Final/26_SquareStone.png) | 236 块浅埋磨边石板、椴树枝杈及树池灌丛。树木从旧根点重新建立 |
| 教堂 | [原柏树](Before/09_Church.png) | [门前](Final/09_Church.png) · [近景](Final/44_Cypress.png) | 柏树恢复细叶层次，保留原石盆和门洞 |
| 门窗及木构 | [原门框](Before/41_OakDoor.png) | [门板、铰链和石脚](Final/41_OakDoor.png) · [铺面窗框](Final/42_MerchantWindows.png) | 选取四栋临街建筑。补门框、金属件、檐沟、墙脚与局部旧化 |
| 桥岸岩脚 | [原侧面](Before/DJ_ChapelLedge.png) | [岩层](Final/DJ_ChapelLedge.png) · [挡墙](Final/DJ_BridgeToe.png) | 沿原崖根设置斜向裂层、崩落石、苔藓和小型灌丛。两侧不覆盖桥墩与桥孔 |
| 反向挡墙 | [原版](Before/DJ_ReverseBank.png) · [首轮](Pilot/DJ_ReverseBank.png) | [补墙脚后](Final/DJ_ReverseBank.png) · [桥墩](Final/DI_PierShoe.png) | 对照左下黑色楔形空隙与新增的柱脚、台座和岩楔 |
| 全镇 | [旧俯瞰](Before/13_Townscape.png) | [新俯瞰](Final/13_Townscape.png) | 检查布局、远处树冠和教堂台地轮廓 |

## 树木与材质

在 [15 个原种植点](../CD_Export/DJ/Strip/Trees.json) 替换 2 株椴树和 13 株柏树。4 批旧网格剔除相应树干、叶瓣和此前补叶，删除部分共 163,844 个三角面。原树池、花草和未选择的植被保留在原位。[剔除核对](../CD_Export/DJ/Strip/StripQA.json) · [独立读回](../CD_Export/DJ/Strip/Readback.json)。

[枝干与叶簇](trees.py) 使用分支收细、带弧度和下垂的枝叶组、[16 格叶片图集](Textures/DJ_Fans.png)、双面遮罩与透光着色。三套资产均含独立远景网格，降低远处几何与遮罩负担。另在原广场树池种植 6 丛小灌木。实际近远档选择由 UE 根据屏幕占比决定。

| 网格 | 近景三角面 | 远景三角面 | 远景切换屏幕占比 |
| --- | ---: | ---: | ---: |
| 椴树 | 14,018 | 2,486 | 0.20 |
| 柏树 | 2,632 | 382 | 0.15 |
| 灌丛 | 748 | 306 | 0.10 |

21 株全部使用近景模型时共 66,740 个三角面，全部使用远景模型时为 11,774 个。岩壁、石脚、门窗和实体磨边另增 150,838 个三角面。整关按全部 LOD0 统计从 9,447,060 增至 9,500,794，约增加 0.57%。该统计不代表 GPU 每帧绘制量。详见 [UE 关卡读回](Audit.json)。

## 同机位复测

原项目 UE 5.6.1，RTX 4050 Laptop，D3D11，1600 × 900 离屏测试自由相机，关闭垂直同步和纹理流送，未生成 Pawn 或 HUD。两版使用相同 24 组相机位置、朝向、视场角和投影方式。各预热 35 帧，记录 60 帧再截图。固定曝光 +0.17 EV，保持主光方向；主光强度 4.35 调为 4.12，天空光 0.74 调为 0.865，接触阴影长度 16 厘米调为 11 厘米，云影强度约 0.48 调为 0.25。对照同时包含材质、灯光和几何变化。

| 指标 | DI | DJ |
| --- | ---: | ---: |
| 采样帧数 | 1,440 | 1,440 |
| 全部机位平均 FPS | 48.53 | 48.71 |
| 帧时间中位数 | 20.57 ms | 20.57 ms |
| P95 帧时间 | 23.95 ms | 23.74 ms |
| 树冠与街面组 FPS | 48.29 | 48.46 |
| 桥岸组 FPS | 48.52 | 48.67 |

结果接近，不能推断性能有确定提升。固定镜头未覆盖实际移动时的 LOD 切换、多人负载、全图实走或打包版表现。[原版逐帧](Before/Frames.csv) · [新版逐帧](Final/Frames.csv) · [原版引擎日志](Before/Runtime.log) · [新版引擎日志](Final/Runtime.log) · [机位和截图哈希](Evidence.json)。

## 通道、接地与回退

- [静态复核](Verify.log) 确认保留 23 个原阻挡对象。4,313 个净空采样无阻挡，2,283 次地面探测全部命中。新增装饰不附加碰撞，沿用原有路面与岩体。树轴及树冠下沿单独核对，采样点未见侵入。微几何本身不改变通行碰撞。
- [岩体](../CD_Export/DJ/Cliff/Contact.json) 与 [补强石脚](../CD_Export/DJ/Cliff/SeatContact.json) 均通过连通检查，24 条桥孔通视线未阻挡。[门窗组件](../CD_Export/DJ/Joinery/Contact.json) 437 件均有支撑。
- [DJ 增量包](TownStudyDJ_Overlay.zip) 包含新增的 Content/TownStudyDJ。依赖 [DI 资源包](../DI/Dispatch_CliffTown_Overlay.zip)，不单独充当完整项目。原工程已有 DI 时，不需覆盖原资源。[文件检查](Checks.json) 对比 3,275 个原项目文件与 310 个 DI 文件，均无变化。回退直接打开原图。完整撤回前关闭 UE，确认无其它引用并保留后续编辑，将新增的 TownStudyDJ 目录移出 Content。
- 待评图项包括教堂下近侧斜裂仍有偏直的部分、挡墙转角阴影、近距离仰视时个别叶簇的片状边缘。此前外围区域的岩壁和水岸问题仍单列，不以本轮结果替代验收。
