# 2026-12-12 小镇纯地图白模

## 身份与范围

- `MAP-BLOCKOUT-001`，覆盖 `DEMO-EXP-001` 的空间子范围。Dispatch `main`，HEAD `1bec9e4d`，开工前工作树干净。
- 依据 [白模方案](<../../总策划文档/05 关卡设计/TOWN_BLOCKOUT_PLAN.md>) 的用户红线、三层概念及当前实施范围。用户本轮澄清红线为开场路线，向外箭头标出可看见的景物。海与花海按视线核对，花海步道标为可选。上次验收基线未建立。
- 派遣、声效、剧情、真实 NPC 行为、正式 DataAsset、主工程资产和入口的迁移或替换属于后续阶段。

## 工作区和验证

- 调试工程路径 `F:/Epic Games/Unreal Projects/BorderTownBlockout`。UE 5.6.1 Editor Python 从空关卡建立 `/Game/Maps/L_BorderTown_Blockout`，保存 141 个 Actor。内容为三层台地与海面、三层连接、广场和委托所前间、后间候选、告示牌、离场线及观景标记。地形和其他建筑以简化体块表示。
- `UnrealEditor-Cmd.exe BorderTownBlockout.uproject -run=pythonscript -script=Tools/build_town.py -unattended -NoP4 -NullRHI`。首次生成保存了关卡和 10 个材质。首次查询不存在的材质导致退出 1，已在脚本中先检查存在性。后续重载退出 0。
- 同一命令行形式依次使用 `view_directions.py`、`repair_ramps.py`、`straighten_shortcut.py` 和 `verify_town.py`。第一次几何采样报三处盘山路接缝和一处猎人近路接缝。收窄盘山路折角的平段并拉直猎人近路段后，重新加载并通过。渲染复核后补了六块坡体承托，再重验路线。早期验证脚本的 HitResult 访问错误已经按 UE 的 tuple 接口修正。
- 当前证据 `Saved/Logs/VerifyTownDelivered.log`，Development，NullRHI，退出 0，0 错误、0 警告。沿路线约每 25 cm 采样地面，以及半径 34 cm 的腰部和头部净空，五条共 2,326 点，无阻挡或断地面报告。下层看海、上层看花海、观景台看海三条目标射线清晰通过。
- 下表是采样路径长度。步行时间、玩家输入、镜头手感和人工验收仍需在实机走查记录。

| 首轮要求 | 实测覆盖 | 留待评审 |
| --- | --- | --- |
| 镇口上山到广场 | 204.9 m，827 点 | 各岔口方向辨识与上坡节奏 |
| 广场到告示牌 | 31.1 m，126 点 | 进门第一眼是否能读出告示位置、停留处舒适度 |
| 引导者离场线 | 前间至中层出镇岔口 79.4 m，324 点。其后与镇口至广场测试共享盘山路 | 现有角色镜头与人物会车 |
| 广场到上层观景台 | 144 m，578 点 | 钟楼、花海及观景台的玩家视角 |
| 广场到猎人小屋近路 | 116.7 m，471 点 | 试用直坡约 28%，后续确认采用坡道还是台阶 |

## 停止点与下一步

- 几何路径和视线已在 UE 内验证。UE D3D11 交付截图五张，包含全镇斜俯视、俯视、入口、下层看海和上层看花海。截图位于 `C:/Users/DULEOLK/.codex/visualizations/2026/12/12/01a26967-96c9-7932-98e2-c56afea4c622/Blockout_*.png`，日志 `Saved/Logs/CaptureTownDelivered.log`，出口 0。已打开斜俯视、入口和下层看海图，海面仍是灰色占位。关卡 SHA-256 `8989EEB6D161375BD020000FE6DF02C5B0C2F031DAE04B5BBC9FF4D49A3D2519`。
- 用 Dispatch 的现有角色进行输入试走、计时及人工空间评审仍待完成。先复看红线路线、海与花海视向，按路线逐段走查，再安排迁移。Dispatch 工作区的地图、源码与启动配置未修改。CURRENT 与矩阵同步本子项，父项仍按原验收条件评估。
