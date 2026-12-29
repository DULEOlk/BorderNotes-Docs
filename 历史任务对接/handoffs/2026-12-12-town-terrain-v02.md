# 2026-12-12 小镇 V0.2 地形改版交接

- 子任务 `MAP-BLOCKOUT-001`，父级 `DEMO-EXP-001`。[白模方案 V0.2](<../../总策划文档/05 关卡设计/TOWN_BLOCKOUT_PLAN.md#v02-地形改版目标>) 记录了用户确认的目标截面和分段崖岸。分段数、局部落差和道路切入点为本轮试模参数。
- 独立 UE 5.6.1 工程 `F:/Epic Games/Unreal Projects/BorderTownBlockout`。评审关卡 `/Game/Maps/L_BorderTown_Terrain_V02_Review`，为裸地形、海面与四处地点预留。主山体使用原生可编辑 Dynamic Mesh，1,237 顶点、2,288 三角面，地表高程主数据在 `Tools/TerrainV02/terrain_v02.py`。地图 SHA-256 `33189A4B2768B3F47E820DCBFC076F1ABA12D77D15AF9CE3650A4544DFF439FB`。
- V0.1 保留原样，哈希仍为 `8989EEB6D161375BD020000FE6DF02C5B0C2F031DAE04B5BBC9FF4D49A3D2519`，见[首轮交接](2026-12-12-town-blockout.md)。初次 OBJ 导入版可保存但未显示或响应射线，原 `L_BorderTown_Terrain_V02` 为诊断资产。改用 Geometry Script 将相同数据写入原生地形后，在新的 Review 地图重验。旧链路等待材质编译的进程已停止。Geometry Script 只在独立项目启用。
- Development 命令为 `UnrealEditor-Cmd.exe BorderTownBlockout.uproject -run=pythonscript -script=Tools/TerrainV02/build_coast_native_v02.py -unattended -NoP4 -NullRHI`。构建退出 0，重算法线回落到顶点法线有一条警告。重新加载用 `verify_coast_native_v02.py`，退出 0，0 错误、0 警告。日志 `Saved/Logs/BuildCoastReviewV02.log` 和 `Saved/Logs/VerifyCoastReviewV02.log`。
- 以约 0.5 m 间隔射线采样。三条剖面计 1,178 点，其中 1,099 点命中地形、79 点位于网格外。地形设定的最大偏差为 0.0001 m（日志四舍五入）。A–A 横剖横过海、广场预留和内陆，B–B 沿下层崖岸穿过凹口，C–C 过镇口和内陆上行坡地。该验证覆盖实际高程和地形碰撞，不外推到角色行走。
- 同一关卡通过 `render_coast_native_v02.py` 与 D3D11 导出三个观察角度，退出 0。日志 `Saved/Logs/RenderCoastReviewV02.log`。实图位于 `C:/Users/DULEOLK/.codex/visualizations/2026/12/12/01a26967-96c9-7932-98e2-c56afea4c622/Coast_V02_*.png`，剖面图 `C:/Users/DULEOLK/.codex/visualizations/2026/12/12/01a26967-96c9-7932-98e2-c56afea4c622/Terrain_V02_Sections.png`。已复看总览、崖岸和剖面，现版崖壁仍偏平滑，海面仍用临时灰色平面。美术和人工空间评审待完成。
- 下一步先核对下层岩沟与猎人小屋落点，再分别切一段贴山盘山路和一段沿崖步道。两段几何和通行验过再连线，旧近路折梯随崖缝试定位。主工程地图、启动入口和功能未改。
