# 城门岩脚试玩 · GateLab

UE 5.6.1 独立 C++ 工程。用 [GateLab.uproject](GateLab.uproject) 打开，默认编辑器和游戏关卡均为 [L_DayRails](Content/Gate/StoneC/L_DayRails.umap)。按 Play 从城门坡下出发。键盘 WASD 行走，鼠标转向。自动测试在独立进程中运行，不依赖主项目。

## 打开或复测

在本目录启动 PowerShell，按需运行其中一行。前两行打开交互式窗口，后两行运行无窗口测试，分别生成新的时间戳目录，不覆盖已有证据。

```powershell
.\Run.ps1 -Mode Editor
.\Run.ps1 -Mode Manual
.\Run.ps1 -Mode Walk
.\Run.ps1 -Mode Spur
```

默认使用本机 F 盘的 UE 5.6，也可用 `-Engine '其他路径\Engine'`。现有 Development Editor 二进制已编译。如需重新编译，先关闭此工程，再执行 `.\Tools\Build.ps1 -Label Rebuild`。MSVC 不能读取含中文目录的嵌套响应文件，构建脚本只在编译期间将本目录的父目录映射到空闲盘符 V，结束后解除。

## 本机实测

2026-12-27，Windows 11、i5-12450H、RTX 4050 Laptop GPU，UE 5.6.1 Development Editor 的 `-game -RenderOffscreen` 进程。D3D11，1440×810，屏幕比例 100%，关闭垂直同步、纹理流送和光追。自动脚本驱动独立的 `AGateWalker` 角色，使用 CharacterMovement 逐帧输入前进和掉头，速度上限 4.2 m/s，胶囊半径 42 cm、半高 96 cm，最大跨步 45 cm。保留现有角色与地图之外的工程隔离。本轮没有执行人工键鼠试玩。

| 路线 | 实走距离 | 回到起点的平面误差 | 运动中离地帧 | 胶囊与围栏重叠 | 采样帧均值 | P95 帧时 |
|---|---:|---:|---:|---:|---:|---:|
| [主路往返](Evidence/WalkRails/) | 61.472 m | 15.17 cm | 0 | 0 / 2,571 | 167.82 FPS | 14.844 ms |
| [农田岔口往返](Evidence/SpurRails/) | 43.806 m | 15.59 cm | 0 | 0 / 1,921 | 186.36 FPS | 13.405 ms |

两次从同一出生点出发。主路沿坡上行至门洞，岔路从主路转向农田方向，在 Blender X≈74.07 m 处返回。仅测试 `SpurClear.csv` 中 74＜X＜85.65 m 的岔口段。固定评图视点位于 Blender (84,184,66.272) m、仰角 11°、水平视场角 84°。相邻的角色视点随胶囊落地，与固定机位存在数厘米差异。远景镜头位于 UE (9060,−20300,8160) cm，水平视场角 42°。局部导出没有远方环境，回程和侧视会看到切片边沿。

- 材质与碰撞复核见 [VerifyRails.log](Evidence/VerifyRails.log)。重开后 5 个可见网格、35 个槽位、20 个材质对应准确。地形、石头、草地和土路共 12 个贴图依赖通过核对。底色使用 sRGB，DirectX 法线与粗糙度使用线性采样。叶片读取双面顶点色；FBX 导入提示部分植被切线与副法线接近零，植被材质未接法线贴图。
- 地面、石体、门楼和墙体用复杂网格作静态实体碰撞。Foliage 合批关闭碰撞，原栏杆坐标另导入一份隐藏、不投影的 CC_Rails 实体。旧路线已知穿栏点确认会命中。移动时每帧按不超过 5 cm 的间距补测胶囊。主路 1,165 点、岔路 186 点均有落脚面与 2 m 净空，最大相邻高差分别为 16.383 cm 与 22.105 cm。岔路外侧 45 cm 测线有 3 点落在石面，中心线无此命中。41 条面向岩脚的 Pawn 通道射线有 22 条首先命中独立石体。
- 每条路线仅跑一次。自动抓图和行进时的额外碰撞查询会影响帧时。表中主路 2,248 帧、岔路 1,744 帧，剔除每段前 4 帧和抓图后的短窗口，按单调时钟间隔统计。含抓图停顿的所有行进帧均值分别为 162.07 与 176.70 FPS，最大帧时分别为 197.29 与 189.87 ms。这是本机局部场景的带探测运行数据，不能外推完整游戏、正式存档、导航或打包构建性能。

## 证据和旧版

另在 [CC3 原栏杆几何复核](../CC_fence_final.log) 中，逐帧将 UE 角色胶囊轴上的 19 个点还原至 Blender 坐标。主路 43,206 点、岔路 33,630 点均未进入距原栏杆 42 cm 的范围，最近采样距离分别约为 1.85 m 和 1.47 m。

- [主路游戏日志](Evidence/WalkRails.log)、[主路原始帧](Evidence/WalkRails/movement.csv)、[岔路游戏日志](Evidence/SpurRails.log)、[岔路原始帧](Evidence/SpurRails/movement.csv)
- [固定视角](Evidence/WalkRails/01_GateFixed.png)、[行走中的岩脚](Evidence/WalkRails/03_AtRock.png)、[远景](Evidence/WalkRails/08_Distance.png)、[转入支路](Evidence/SpurRails/03_SpurTurn.png)
- [帧统计](Evidence/RailResults.json)、[输入与输出 SHA256](Evidence/RailHashes.txt)、[历史判定说明](Evidence/STATUS.md)。在本目录执行 `python Tools/Report.py` 可对两次正式记录复查。CSV 中的帧时四舍五入至微秒，重算均值和引擎日志之间可能差 0.01 FPS。
- [原日光版](Content/Gate/StoneC/L_Day.umap) 与 [旧版样段](Content/Gate/StoneA/L_Day.umap) 分开留存。旧版 `SpurFinal` 穿栏，旧通过结论已撤销。当前参考只采用带独立栏杆碰撞的 `L_DayRails` 及其两次记录。
