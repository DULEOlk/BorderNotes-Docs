# 山海小镇 · 1A 开发副本

适用 UE 5.6.1、Windows x64。此目录可独立复制。开发地图为 /Game/Gate/Slice02/L_Slice，所有网格、材质和贴图都在 Content/Gate/SliceAssets。项目内保留角色控制、测试路线、碰撞和动态导航，无需原 Blender 文件或 Dispatch 内容。首次启动会建立本地缓存。

## 进入地图

双击 GateLab.uproject，在编辑器中按 Play，从坡下出发。鼠标控制视角，WASD 行走，H 切换地标。手动游玩不会自动派出测试 NPC。

本机也可在此目录的 PowerShell 运行以下任一命令。引擎安装在其他位置时追加 -Engine 参数指向 UE 5.6 的 Engine 目录。

```powershell
.\Run.ps1 -Mode Manual
.\Run.ps1 -Mode Journey -Watch
.\Run.ps1 -Mode Tour -MotionOnly
```

第一行手动行走。第二行自动展示城门、广场、委托所、向导、双拱桥和教堂路线，运行完自动退出。第三行无画面验证经河桥、猎人小屋、农田、小镇和教堂的长路线，帧率无效。运行记录在 Evidence 下的新目录。可用 Town 仅走第一次出镇之前的 1A 路段，Meadow 与 Sea 检查花谷和南岸。Release.ps1 用于复拍固定机位，请单独运行。

## 继续开发

复制一份再改。用 UE 内容浏览器的迁移功能连同依赖迁移 L_Slice。手动项目的鼠标键盘和自动测线来自 Source/GateLab。主项目的 GameMode、交互、NPC 与存档需要另行接入。直接迁移地图不会带走 C++、导航参数与 Pawn。若本地引擎要求重编，使用相同版本编译 GateLabEditor 的 Win64 Development 配置。

- Tools/Slice02/Anchors.csv 列出测试站位。坐标是 Blender 米，UE 厘米位置按 (100X, -100Y, 100Z) 换算。Tools/Slice01 仅保留编辑器默认入口读取的同一组主线坐标。试作角色胶囊半径 42、高 192 厘米，可行走坡角 48°。正式角色必须实走重验教堂首阶、门槛和桥口。
- 告示牌与派遣桌仅有可见模型和测试射线目标。向导是导航占位角色。室内完整交互、任务、正式角色和驿站尚未接入。教堂走到门前。
- 此副本供开发和验证。大网格复杂碰撞、远山与瀑布质感、树冠、天空和打包性能仍需处理。压缩包未包含旧分区地图和项目缓存。

