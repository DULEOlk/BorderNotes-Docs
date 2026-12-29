# 海崖小镇 · 室外样板 DH

2026-12-28　｜　MAP-BLOCKOUT-001 · DEMO-EXP-001

[实景对照页](DH_review.html)　·　[Blender 近景总览](DH_grand.jpg)　·　[全镇俯瞰](DH_UE/Evidence/StreetClose/13_Townscape.png)　·　[全地图](DH_UE/Evidence/TownExterior/12_World.png)　·　[运行说明](DH_UE/README.md)

## 打开与回退

| 交付 | 使用范围 |
| --- | --- |
| [UE 美术工程](DH_UE/GateLab.uproject) | UE 5.6.1，默认打开 /Game/Gate/SliceTownB/L_Slice。用编辑器透视视口查看。DF2 对照保留在 /Game/Gate/Slice02/L_Slice |
| [独立工程 ZIP](DH_Exterior_UE56.zip) · [SHA256](DH_Exterior_UE56.sha256) | 988,254,433 字节，275 个文件校验通过。解到空目录，使用本机匹配的引擎，不包含引擎或临时缓存 |
| [Blender 美术源文件](DH_TownB.blend) | 新增模型与原场景，独立保存。UE 的贴图、材质图、日光和阴影设置在上面的 UE 工程中 |
| [材质贴图](CD_Export/DH/) · [新模型](CD_Export/DH_TownB/) · [收边分批](CD_Export/DH_Trim/) · [外立面等材质槽](CD_Export/DH_Remap/) | 最终 UE 使用 DH_Trim 中的 AddedStone00 和 DecoRiser00 代替 DH_TownB 中未拆分的石作。直接使用 UE 工程可保留全部绑定 |
| [机位表一](DH_UE/Tools/SliceViews.csv) · [机位表二](DH_UE/Tools/District.csv) · [逐组核对](DH_pairs.json) | 每组为 1440 × 810 原始 UE 画面，位置、朝向和视场角一致，日光按版本调整。未做截图调色 |

本轮只改外部。未改 Dispatch 主工程，也未接入角色、NPC、导航或派遣系统。未重新布置室内或新增家具。委托所室内主体、家具、陈设三批沿用原资产与材质，室内白模不计入当前验收。独立美术工程保留旧测试场景的相机工具。

## 已做与待看

| 分区 | 本轮变化 | 原图 |
| --- | --- | --- |
| 城门和进城巷 | 压顶、墙脚与坡顶铺装。左墙安排辐条木车、货袋和带箍桶，右侧是柴架和水桶 | [城门](DH_UE/Evidence/TownExterior/01_Gate.png) · [石拱](DH_UE/Evidence/StreetClose/19_Uphill.png) · [街巷](DH_UE/Evidence/TownExterior/02_EntryLane.png) |
| 广场和临街房屋 | 保留 26 栋位置。新增檐托、瓦脊、束帘、石窗台、灯帽，处理窗箱花叶、短藤与庭院树冠。果摊设在西侧，布篷、果筐与陶器有独立色材 | [广场](DH_UE/Evidence/TownExterior/03_Piazza.png) · [铺面](DH_UE/Evidence/TownExterior/04_Frontage.png) · [果摊](DH_UE/Evidence/TownExterior/05_Market.png) |
| 上街、桥和教堂台地 | 修复桥旁墙下黑色空隙，增加承台、嵌石、扶壁和柱脚。桥头浅嵌罗盘，桥栏和主阶各设一对铜灯。保留两孔和中墩 | [上街](DH_UE/Evidence/TownExterior/06_Stairs.png) · [桥侧](DH_UE/Evidence/StreetClose/17_Arches.png) · [罗盘](DH_UE/Evidence/StreetClose/18_Passage.png) · [下庭](DH_UE/Evidence/TownExterior/10_Courts.png) · [教堂](DH_UE/Evidence/TownExterior/09_Church.png) |
| 地面与城墙 | 石材、木材、屋瓦、灰泥等使用新色图、法线与粗糙度。在房基、台脚和树池周围按地面坐标叠加局部磨损，调整日光与远景雾 | [高处俯瞰](DH_UE/Evidence/StreetClose/16_Quarters.png) · [城镇外缘](DH_UE/Evidence/StreetClose/24_Edge.png) |

**待人工审美验收。** 从峡谷看，近侧岩石仍可遮挡部分桥孔。城门旧路标仍有投影。柏树和外围灌丛的近景轮廓、远山大岩面、东侧截边与瀑布白水仍有提升空间。本轮没有宣告全地图达到概念图。约 929 万三角面为整图导入量，含 59.58 万新增三角面，未做全图性能和打包版评测。

## 静态检查

- [UE 校验结果](DH_UE/Evidence/QA_TownB.json) · [验证日志](DH_UE/Evidence/CheckExteriorB.log) · [装配清单](DH_UE/Evidence/SliceTownB_manifest.json)。原 45 批的 40 批复用同一网格，5 批修正材质槽且三角数、包围盒不变。7 批新增，只有主体石作和摊位、街边木构会新增阻挡。装饰和台阶表面使用原有支撑碰撞。
- 原路线 3,045 个点，长路线镇区另抽 1,268 个点。使用半径 42 厘米、半高 91 厘米的测试胶囊，未发现新增占道。2,283 个地面抽查全部命中。两批新增阻挡物的正向检测都能命中。这是静态通道检查，不包含角色接入或人工实走。
- [石作连通](DH_mason_trimcheck.log) 覆盖 2,765 件石构和灯具。[阶梯检查](DH_mason_trimroute2.log) 未发现新增立面超出原踏鼻。[立面](DH_facadeQA.log)、[花箱](DH_bloomsQA.log)、[街边物件](DH_plaza_lane_qa.log) 和 [果摊](DH_plaza_qa.log) 分项核对。
- 蓝图和玩法资产没有写回主工程。若要回退，切回 DF2 对照图或打开原工程即可。
