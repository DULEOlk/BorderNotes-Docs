# DS　城门外的初期营地

**全图实拍**　[全岛](Island/Island.png) · [正俯视](Island/Plan.png) · [海侧](Island/Shore.png) · [主镇](Island/Town.png) · [主镇与营地](Island/CampTown.png) · [机位](Island/ViewsMeasured.csv) · [哈希](Island/Proof.json)

2026-12-29　MAP-BLOCKOUT-001 / DEMO-EXP-001　Dispatch UE 5.6.1

[查看 26 张实景及 10 组对照](Compare.html) · [在本机原工程打开](Open.ps1) · [白模占地](Layout/Plan.png) · [设计与后续范围](<../../../../总策划文档/05 关卡设计/TOWN_ROADSIDE_CAMP.md>)

在原 Dispatch 的内容浏览器打开 `/Game/RoadsteadDS/L_Camp`，在世界大纲中选中 `DSTimber` 后按 F 聚焦。旧版 `/Game/InletDR/L_Reach` 保留原塔。L_Layout 是早期占地试验，含人、马与车的尺寸占位，不含最终开口和结构。默认地图仍是 L_MainMenu。

![木哨塔、货车、木构交接棚和两马位马棚](Final/Forecourt.png)

## 实装与取舍

塔在原台地，四柱石脚，梁架交叉支撑，木梯向院。靠墙侧双马位单坡棚带水槽、缰绳、草料。红篷下是交接桌、货架、木桶、货箱和麻袋。马车按路面倾斜放置，车辕顺行。休息帐抬高脊顶，侧挂灯，灶、木凳和柴垛避开马棚。只搭了初期一顶帐，未建军营。木构、泥地尺寸均为这次试作值。

从 DR 拷贝关卡，只在 DS 创建资源。原塔石身和屋面分布在两个合批中，按相连网格裁出；内栏开口约 28.5 米，临崖护栏保留。重整局部原地形 645 个顶点，恢复顺向车道和棚下平台，将院内杉树移到棚后。局部地表遮罩区分泥地、车辙、湿斑、蹄印与草缘，灶边和棚内留空。六个旧批次局部派生，另设八组新物件。结构使用网格碰撞，细草与碎石不阻挡。

## 复核

- [UE 重载记录](CheckPaths4.log)及[逐项结果](Audit.json)对比 DR 的 177 个静态网格对象与 DS 的 185 个。171 个对象原样，6 个替换为局部修订资源。灯光、曝光、雾、后期记录一致，主镇城门及教堂未换塔。地图检查 0 错误 0 警告。加载时仍有原工程高面数导航几何等警告。
- 原路线 18,963 点、地面 6,322 次、桥墩 357 点及桥拱 24 线无新增问题。原教堂外门等旧命中保留。营地按 [9 条采样线](Routes.json) 取 1,483 点，半径 36 cm、半高 90 cm 的胶囊和地面检查无阻挡或漏地，含马棚至交接棚、院口至塔脚、绕行与帐门。车行线忽略已停好的车本身，中线另用车斗和双辕包围盒测 210 个位置。坡道局部约 54% 坡度，实走舒适性待验。
- [实拍日志](Final/Runtime.log)及[机位](Final/ViewsMeasured.csv)为本机 D3D11 自由相机、1600×900、42 帧预热、每机位记录 18 帧，共 468 帧。共 26 张，10 处可按原机位比较。2026-12-29 用户认可初期营地外观，全岛另评。远坡及崖脚仍可见 DR 的少量浅绿色几何块。未测试玩家控制、马匹、车辆运动、NPC、委托、攀爬或正式性能。
- [版本与图片校验](FinalChecks.json)核对 3,952 份既有文件，差异 0。增量包 [RoadsteadDS.zip](RoadsteadDS.zip) 为 29 个 DS 文件，依赖原项目及前序关卡资源，保留白模与试作版本。还原旧观感直接打开 DR 即可。

## 制作与复核脚本

Blender 5.1.2 用 survey.py、scan.py 和 shape.py 读取与裁切源 FBX，measure.py 生成路径。sheds.py、spire.py、wagon.py 生成局部网格，dress.py 铺设院边陈设，joinery.py 校正地面、高差与木纹并导出 FBX，yard.py 制作地表通道。脚本留作本次制作记录，导入使用对应目录下的 FBX。每次修改已有资产前须检查新工作区。正式视图不使用试作模型目录里的旧版同名 FBX。

UE 命令记录在 [Run.ps1](Run.ps1) 与 [Meter.ps1](Meter.ps1)。最后依次执行 Run.ps1 Finish4 build.py、Run.ps1 CheckPaths4 check.py、Meter.ps1 -Level /Game/RoadsteadDS/L_Camp -TownFrames Final -Warm 42 -Count 18。首轮未通过点和修正记录见[阶段交接](../../../handoffs/2026-12-13-bay.md#camp-ds)。