# 松岸与花谷 · 可复用资产

2026-12-28 · MAP-BLOCKOUT-001 / DEMO-EXP-001

原工程资源位于 /Game/CypressDO。保留 DN 的手动曝光、天空、日照、雾和调色。复用时优先从 UE 内容浏览器迁移所需模型及已绑定的材质。各 FBX 以米为单位，导出 -Y 朝前、Z 向上。UE 导入时使用源法线和切线、顶点色 Replace，近远两档使用同名和 _Far 后缀。原型可另放，世界坐标批次仅用于本地图。材质覆盖大多保存在关卡的静态网格组件上，需同时参考[绑定记录](Audit.json)。

## 树与花草

- [阔叶树](Trees/DOOak.fbx) / [远档](Trees/DOOak_Far.fbx) 与 [针叶树](Trees/DOFir.fbx) / [远档](Trees/DOFir_Far.fbx) 为根部原点原型。树干和大叶簇取顶点色。叶缘用 [2048² 叶束图集](Trees/DOLeaves.png) 的 RGB 乘顶点色，A 通道阈值 0.39，双面叶片透射。新图中的树为复用同一静态网格的独立对象。未改造成全图 HISM。
- [广场主树](Trees/DOLinden.fbx) / [远档](Trees/DOLinden_Far.fbx) 沿用原有树干与变换。近档 10,670 面，远档 3,292 面。两株坡树 [DOGale](Trees/DOGale.fbx) 为世界坐标组。[树木安装表](Trees/Install.json)、[近远档回读](Trees/Reopen.json)及[南岸和瀑布 36 个原型变换](Trees/Instances.json)对应第一批。另两株靠西岸的旧松由 [Bankside](Falls/SecondCut.json) 裁去，摆位见 [final.py](final.py)。
- [草花批次](Meadow/Manifest.json)按地形分 5 块，每块有远档。四种可单独使用的[海岸草花原型](Meadow/Kit/Kit.json)在 Kit 下。UV1.x 控制原图风摆，根部接近 0，最高 0.88。显式双面草花保留朝上法线；叶片、花心、细茎分槽。[基础草花接地](Meadow/RootCheck.json)、[粉花疏密补植](Meadow/Thrift.json)、[补植根部检查](Meadow/ThriftRootCheck.json)。个别坡侧根部角点高出地面最多约 2.1 cm，同一片草另一端已入地。
- 原五个 FoliageRoad 大批次拆为 [17 个地理分块](Road/Tiles.json)。按连通性保留植物轮廓，近档逐面读回核对原顶点、UV、颜色、法线与切线。远档保留较大石块和较疏的草簇。按块尺寸调整切换点。不可把远档减少的面数直接视作每帧减少量，实际表现看[逐帧汇总](Timings.csv)。

## 断崖、湖泊和瀑布

- [23 个岩体](StrataQA/Folds.json)从旧的 StoneCliffs00 中整组取出 4,468 面。保留的部分见 [Rocks](Rocks/StoneCliffs00.fbx)。补回的岩体以 [DOSecure](StrataQA/DOSecure.fbx) 与[远档](StrataQA/DOSecure_Far.fbx)为准。局部切面沿两组倾斜方向错位，水口、路边、开放边界与台地按区域约束。石材见 [Riven.hlsl](Riven.hlsl)。材质支持世界坐标纹理、坡向、湿润与矿物层理。
- 旧岩件内部本来存在穿插，细分会使同一接触面对应更多三角对。以相同拓扑、位移前为基准，逐岩体回退有新增相交的顶点。最终两档的 unresolved 均为零。[导出复读](StrataQA/Geometry.json)仍可见原有自交，开放边界相对原始边线的最大偏移约 0.012 mm。这项检查不证明整图无穿插。
- [湖岸结构](Falls/DOFallsRock.fbx)、[岛礁](Falls/DOIslet.fbx)、[左岸灌木](Falls/DOFringe.fbx) 的顶点色 R 标湿润，G 标苔层，B 标岩层明度。按 [水体脚本](tide.py) 分开处理落水帘、泡沫与流纹。新 [瀑布](Falls/DOFallsWater.fbx)的 UV0.x 沿水帘宽度，另一轴沿水流。用[地形采集脚本](lake.py)生成[512² 水深与岸线数据](Falls/Bathymetry.png)，按线性数据读取。既有水系、水位与流向保留。使用着色器表现流动，无流体物理。
- [基础岩岸与水帘验证](Falls/Readback.json) / [岛礁与灌木验证](Falls/IsletReadback.json)。首版试图 L_SouthPass、DOHeadlands 和 DOWeathered 留作过程资料，交付图使用 L_Harbour 和 DOSecure。
