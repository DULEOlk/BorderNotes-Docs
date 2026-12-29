# 2026-12-12 用户自建 NewWorld 裸地形

**外观评审更新。** 用户认为此版效果与预期差距大，转入独立的图生三维样段验证。此页保留原关卡改动和技术证据，后续候选见 [Meshy 崖岸样段](2026-12-13-meshy-cliff-trial.md)。

- 子任务 `MAP-BLOCKOUT-001`，父级 `DEMO-EXP-001`。用户指定独立工程 `BorderTownBlockout` 中自己制作的 `/Game/Maps/NewWorld`，按关卡概念图及镇口红点标记的人物大小修比例。先做地形，本轮排除建筑和玩法接入。[当前目标](<../../总策划文档/05 关卡设计/TOWN_BLOCKOUT_PLAN.md#2026-12-12-用户自建-newworld-地形比例>)
- 开工前 Dispatch Git 工作树干净。独立工程原始 `NewWorld.umap` SHA-256 `39D18E47ADC869BB0C4163B1A951A6B82491E3DA7DC40BDA2D01907EAB0EA71B`。UE 读取到一个原生 Landscape，水平范围约 315 × 378 m，121 × 121 碰撞采样原始高程约 −113.16 至 +77.78 m。
- 当前在暂存工程对原 Landscape 编辑层写入改版候选。UE 5.6 临时编辑工具已构建，未加入实际工程。需从磁盘重载、测量三层和岩沟并查看实际输出，再更新源地图。
- 完成条件为实际工程的 `NewWorld` 使用原生 Landscape、只含地形与环境、标明可核对的相对尺度，并有 UE 重载、采样与实际取景证据。

## 交付与验证

- 已写回独立工程原路径 `Content/Maps/NewWorld.umap`，SHA-256 `E02D49383235AB593C07CF435CEC3D94E6EF368760D43993D27E17EC74331CE2`。原地图备份在独立工程 `Saved/Backups/NewWorld-before-2026-12-12/NewWorld.umap`。水平范围沿用约 315 × 378 m，原生 Landscape 编辑层高度已重塑，使用两份新增环境材质，增加海面。
- 以人物身高 1.8 m 为助手采用的尺度假设。实际工程重载后的碰撞高程为镇口 3.67 m、下层 4.23 m、中层 24.68 m、上层 42.76 m、后坡 49.76 m、下层岩沟 −9.78 m，海面 −28 m。人物圆柱仅用于取景，未保存到地图。
- 实际工程正常编辑器延迟 160 帧取景通过，日志 `C:/Users/DULEOLK/.codex/visualizations/2026/12/12/01a26a43-f286-7270-be7e-7382eab12261/TerrainStage/VerifyDelivered.log`。实际输出为同目录上一层 `NewWorld_Overview.png`、`NewWorld_Cliffs.png`、`NewWorld_Entrance.png`，已打开总览和崖岸复核。早期 commandlet 图仅天空，不能作为外观证据。
- 剩余问题为后坡台面仍偏平、崖面有网格条纹、部分组件取景时仍显示着色器编译占位。形体与比例仍待用户评审，道路和角色输入试走未验收。未声明 MAP-BLOCKOUT-001 或 DEMO-EXP-001 完成。
- 临时 C++ Landscape 编辑工具只在暂存工程，实际工程无需该插件即可打开关卡。Dispatch Git 工作树干净。未提交或推送。
