# 城门试验记录

2026-12-27。当前证据采用独立关卡 L_DayRails，参见 [主路](WalkRails/)、[岔路](SpurRails/) 和 [运行说明](../README.md)。保留原始日志与截图供定位。

- `WalkFinal`、`SpurFinal`、`Results.json`、`VerifiedHashes.txt` 及 `BeforeFence/` 均为加栏杆碰撞前的历史结果。旧关卡把栏杆可见网格合入了没有碰撞的 Foliage。旧岔路虽结束并返回，独立按原网格检查发现穿栏，**旧支路通过结论已撤销**。旧日志内的 PASS 未检测栏杆，只保留作问题记录。
- `Smoke01` 使用自制标定几何。`Check01`、`Day01` 和 `Spur01` 为导入、预热、灯光及路线试验，均不作为当前验收。
- `Build01–04` 涉及构建工具日志、非 ASCII 目录的 MSVC 响应文件和临时盘符父目录问题。`Tools/Build.ps1` 仅在编译期间借用空闲盘符，完成后解除。最后一次编译见 `../Build09.log`。
- `ImportC1.log` 发现修改静态网格材质数组的副本不能写回。`ImportC2.log` 已逐槽重绑并核对，`RailImport1.log` 说明隐藏代理来源。当前材质与碰撞复核从独立进程重载。
