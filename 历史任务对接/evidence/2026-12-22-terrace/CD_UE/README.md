# Dispatch · 全镇连续试玩

[GateLab.uproject](GateLab.uproject) 是独立 UE 5.6.1 C++ 调试工程。当前默认关卡为 [Slice02](Content/Gate/Slice02/L_Slice.umap)，保留 [Slice01](Content/Gate/Slice01/L_Slice.umap) 供回退，城门、街道、委托所、教堂岛、桥、外路、湖海和田地都放在同一个世界里。原工程与下面的局部试作分别保留。

## 打开和行走

双击工程进入编辑器，打开 `/Game/Gate/Slice02/L_Slice` 后按 Play。也可以在本目录的 PowerShell 运行下方任意一行。手动模式用 WASD 移动、鼠标转向、H 切换附近的中文地标提示。自动测试没有提示层。

```powershell
.\Run.ps1 -Mode Manual -Area Slice -Trial 02
.\Run.ps1 -Mode Editor -Area Slice -Trial 02
.\Run.ps1 -Mode Journey -Trial 02
.\Run.ps1 -Mode Town -Trial 02
.\Run.ps1 -Mode Views -Trial 02
.\Release.ps1
```

- `Journey` 从城门坡下开始，进入委托所前间，定位告示板和派遣桌，观察导航角色离场。玩家出镇后原路回广场，经上街、双拱桥、教堂到达观景台。`Town` 在第一次出镇结束。轨迹以胶囊中心记录，坐标为 UE 厘米。与 Blender 米对照时，X、Z 除以 100，Y 取反再除以 100。
- `Views` 和 `Release.ps1` 各有 12 个固定观察点，只移动镜头。Extras 运行期间临时切换机位表，退出后恢复。二者请分开运行。推荐看 [全镇鸟瞰](Evidence/SliceExtras/10_Island.png)、[磨坊与湖泊](Evidence/SliceExtras/01_Lake.png)、[门坡](Evidence/SliceExtras/05_GateRock.png)。
- 本轮角色为独立验证用 Character。胶囊半径 42 cm、半高 96 cm，站立眼高约 165 cm，步速上限 4.2 m/s。仅在连续试验地图将玩家最大可行走坡角改为 48°，处理桥后首阶 45° 倒角。控制器逐帧发出移动输入，途中不传送。NPC 是临时占位造型，使用 AIController 和动态 Recast 网格从前间出发，依次经过门口、广场、城门并离场。告示板目前是带封印的空白纸，只检查站位、视线及物件命中，未接入正式文本、派遣逻辑或剧情。
- 独立测试采用原 FBX 世界位置，碰撞主体使用复杂网格。城门和外围木栏为实体网格，水、装饰、植被不阻挡角色。委托所展示物另开 Camera 通道射线查询。动态导航按各条实测路线分段扩展，仅覆盖路线附近。
- `-Label 新名称` 可自定输出目录。默认使用时间戳，不覆盖历史记录。如果只想复查行走和碰撞，可用以下固定步长模式。每条命令从同一地图对应路段的独立出生点开始。

```powershell
.\Run.ps1 -Mode Tour -Trial 02 -MotionOnly
.\Run.ps1 -Mode Sea -Trial 02 -MotionOnly
.\Run.ps1 -Mode Meadow -Trial 02 -MotionOnly
```

## Slice02 · 1A 独立开发地图

[交接](../DF_Handoff.md) · [分区回放](../DF_review.html) · [冻结包](../DF2_GateLab_UE56.zip) · [独立解出的工程](../DF2_Play/GateLab.uproject)。

目前建议从 DF2_Play 开始开发。原始组装项目保留旧图和相机。`Run.ps1 -Mode Journey -Watch` 可在可见窗口观看实走，去掉 -Watch 默认离屏记录。`Release.ps1` 复拍 02 最后十二张固定机位。早期版本的记录保留如下。

[主路](Evidence/SliceWalk2.log) 578.311 米，导航 18/18，向导 124.549 米。[长线](Evidence/SliceTour2.log) 修正河桥后走完 1,753.299 米，24/24。南岸、花谷与固定机位均已在 02 重测。未签收最终美术，未改主工程。

## Slice01 测试记录 · 2026-12-27

[主路日志](Evidence/SliceWalk.log) 与 [角色轨迹](Evidence/SliceWalk/movement.csv) 记录了有画面的连续步行。3,045 个路径点，19 个停留点，9,135 次地面和净空抽查无异常，18 对相邻导航路径均完整。角色连续移动 578.146 m，实测约 153.69 秒，停留和截图时间计入总时长，0 离地帧。[导航占位角色](Evidence/SliceWalk/Guide_departure.png) 自行移动 124.541 m，见 [AI 轨迹](Evidence/SliceWalk/guide.csv)。[告示](Evidence/SliceWalk/006_Board.png)与[桌面](Evidence/SliceWalk/007_Dispatch.png)射线距目标约 3.73 / 17.73 cm。另见 [上街](Evidence/SliceWalk/015_UpperStreet.png)、[双拱桥](Evidence/SliceWalk/016_TwinBridge.png)、[教堂](Evidence/SliceWalk/017_Chapel.png) 和 [观景台](Evidence/SliceWalk/018_Lookout.png)。

游戏及编辑器使用 UE 5.6.1 Development Editor。主路在本机 D3D11 1440×810 无窗口 `-game` 中运行。日志记录从引擎启动至角色 BeginPlay 约 14.2 秒，随后约 13.2 秒进入开始测线的时点，含预热和导航准备。剔除起停与抓图窗口后，9,403 个移动帧均值 69.63 FPS，中位数 14.561 ms，P95 为 18.201 ms。该数据来自带查询、调试记录和 AI 的单次本机运行，未验证打包、最低配置或手动体验。

[海岸](Evidence/SliceSea.log) 与 [花坡](Evidence/SliceMeadow.log) 分别完成 167.863 / 208.649 m 的固定步长无画面检查。**Slice01 的 [Tour 全线](Evidence/SliceTour.log) 未通过**。山路入口出发后约 119.16 m，索引 1136 的河桥过渡处停住。旧记录保留，未采用横移绕过的试验路线。无画面模式中的时钟统计不得当作 GPU 性能。教堂门口验收站位调整至 X=42.06 m，原门不动；源坐标和修订说明见 [Approach.py](Tools/Approach.py)。同位置的两对参观点在后续路点表内各合并为一个站位。

下述是已有 **01 基线和局部地图** 的记录。若交接入口另指修订版，请按该版本号运行 `-Trial`。本目录的默认配置与地图文件按实际保存版本判断。

---

## 历史对照 · CD 局部地图

[GateLab.uproject](GateLab.uproject) 使用 UE 5.6.1。以下局部测试覆盖城门至农田岔口、西北山路与南岸山脚。原 CC 工程保留，CD 自带一份旧门坡地图用于同机位对照。

## 打开和复测

在本目录的 PowerShell 按需选一行。Manual 为可操作游戏窗口，WASD 行走，鼠标转向。Editor 打开指定地图。其余模式无窗口运行，自动生成带时间戳的新目录。试走使用专门的 UE CharacterMovement 角色，胶囊半径 42 cm、半高 96 cm、最大跨步 45 cm，最高速度 4.2 m/s。每帧向控制器提交移动输入，角色沿路行走、掉头和返回。没有自动跳跃、穿墙或传送。

```powershell
.\Run.ps1 -Mode Editor -Area Gate
.\Run.ps1 -Mode Manual -Area NW
.\Run.ps1 -Mode Manual -Area Shore
.\Run.ps1 -Mode Walk
.\Run.ps1 -Mode Spur
.\Run.ps1 -Mode NW
.\Run.ps1 -Mode Shore
.\Run.ps1 -Mode Before
.\Run.ps1 -Mode Diagnostic
```

可用 `-Trial 01` 选择首版。引擎目录默认为本机 F 盘的 UE 5.6，可用 `-Engine '其他目录\Engine'` 调整。工程内已有本机 Development Editor 二进制。如需重编，先关闭此工程，再用 `.\Tools\Build.ps1 -Label Rebuild`。MSVC 不能读取含中文目录的嵌套响应文件，编译期间脚本把证据父目录临时映射到空闲盘符 V，退出即解除。

## 01 实测

| 区域与地图 | 可见网格 / 槽 / 材质 / 图 | 实走距离 | 回程误差 | 取样点 | 移动帧均值 | P95 帧时 |
|---|---:|---:|---:|---:|---:|---:|
| [门坡](Content/Gate/Gate01/L_Gate.umap) · [实景](Evidence/CD_Walk1/) | 5 / 36 / 21 / 27 | 61.454 m | 15.17 cm | 1,165 | 243.43 FPS | 6.161 ms |
| [农田岔口](Evidence/CD_Spur1/) | 同一张门坡地图 | 43.744 m | 13.83 cm | 186 | 181.88 FPS | 8.448 ms |
| [西北](Content/Gate/NW01/L_NW.umap) · [实景](Evidence/CD_NW1/) | 4 / 7 / 5 / 9 | 108.348 m | 14.34 cm | 834 | 311.96 FPS | 5.717 ms |
| [南岸](Content/Gate/Shore01/L_Shore.umap) · [实景](Evidence/CD_Shore1/) | 4 / 26 / 19 / 24 | 166.755 m | 15.79 cm | 1,284 | 181.77 FPS | 8.060 ms |

[三图独立重载](Evidence/CD_Reopen01.log)核查了静态网格实际导入法线与切线设置、每个可见材质槽绑定、底色 sRGB、法线与粗糙度线性采样和碰撞配置。所有路线均已由角色往返，行进时 0 离地帧。地面、墙、石体与门楼用复杂网格参与静态碰撞。植物合批关闭碰撞。门区的原栏杆用隐藏网格阻挡角色。已知穿栏点确认能命中实体，主路 3,353 次、岔口 1,784 次胶囊检查没有重叠。另按每 5 cm 插样核对 [原栏 FBX](Evidence/CD_RailFBX01.log)，胶囊轴离栏杆最近约 1.85 / 1.47 m。岔路只测试 X 在 74～85.65 m 的路段，离中心线 45 cm 的外测线有 3 点首命中石面。

西北和南岸按各自路网中心与左右各 52 cm 验地面和 2 m 净空，最大相邻高差 3.585 / 1.758 cm。向两侧岩脚发出 Pawn 通道水平射线，分别有 127 / 556、187 / 856 条首先命中独立石体。射线方向也包括空侧，所以该比例不代表通行成功率。

## 相机与材质

[旧版诊断](Evidence/CD_Before1/)与 [Gate01 诊断](Evidence/CD_After2/)各 15 张图，均来自 UE 直接渲染。在岩脚、石坡、门洞三个固定机位分别切换 Lit、Lighting Only、Detail Lighting、BaseColor 和 WorldNormal，见 [固定区域像素抽样](Evidence/CD_After2_screen_samples.csv)。旧石坡有 UV，原材质只给常量颜色。新坡使用铺石色图、法线与粗糙度，拱内按自身底色加入 0.14 倍弱自发光。两版同时改变光照、贴图和模型，画面变化不能归因于单个参数。

城门固定视角与旧版相同，其他视角保留真实胶囊行走误差。西北、南岸 `01_FarFixed` 和 `08_NearFixed` 分别沿用交付的远、近视角，其他六张是运行角色视角。两张固定镜头只移动相机，角色仍在真实路线起终点。

## 数据边界

2026-12-27，Windows 11、i5-12450H、RTX 4050 Laptop，Development Editor 非打包游戏进程，D3D11、1440×810、屏幕比例 100%，关闭垂直同步、纹理流送和光追。地图为局部裁切，远景不包含完整世界。每条路线单次记录。均值按单调时钟的真实间隔计算，剔除每段前 4 帧与截图后短窗口，包含碰撞探测成本。原始 `movement.csv` 保留所有移动帧及取舍，旁边的 `summary.json` 同列含截图与剔除截图后的统计。截图会引发偶发停顿，不可把这些单次局部数据外推为游戏性能保证。

- [门坡原始帧](Evidence/CD_Walk1/movement.csv)、[岔口原始帧](Evidence/CD_Spur1/movement.csv)、[西北原始帧](Evidence/CD_NW1/movement.csv)、[南岸原始帧](Evidence/CD_Shore1/movement.csv)
- [门坡日志](Evidence/CD_Walk1.log)、[岔口日志](Evidence/CD_Spur1.log)、[西北日志](Evidence/CD_NW1.log)、[南岸日志](Evidence/CD_Shore1.log)
- 可执行 `python Tools/Measures.py CD_Walk1 CD_Spur1 CD_NW1 CD_Shore1` 复查采样数、计时、日志和 PNG 分辨率。运行 `.\Tools\Compare.ps1 -After CD_After2` 可对照首版诊断像素。
- 01 导入日志记录门区及山路部分网格近零切线或副法线警告。南岸 Walls 另有近零法线警告。此前的白模局部树干、尖岩、远处切边仍需审图。手动入口已保留，本轮验证使用自动实走，未做人工键鼠体验、导航网格、打包或完整剧情验收。
