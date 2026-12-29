# BM 小镇玩法验证切片

## 目标

在不改当前 BH 地形基线的前提下，把此前已核对过的镇区地基方案叠回定稿崖体，让第一轮玩法可以验证入口、告示板、派遣准备、返回反馈、教堂边缘路线和日终整理位置。

## 本轮实现

- 从 `CliffFoundations.blend` 清理出 20 个镇区网格，去掉跨文件父级关系后再叠回 `BH_BorderTown.blend`。
- 使用 `Masonry Building foundations`、`Masonry Terrace walls and stairs`、三段铺地、七段 Stone 台地和 8 个街区/建筑组合。
- 逐对象隐藏原白色 `N | Complete M town`，使用 `hide_render + hide_set`，保留原地图对象的坐标、拓扑和包围范围。
- 单独建立 `BM | Gameplay anchors` 与 `BM | QA routes`。锚点为空物体，路线仅用于 Blender 检查，不是正式 UE 交互或导航资产。

## 玩法锚点

| 锚点 | 用途 | 对应用例 |
|---|---|---|
| `TOWN_TOWNGATE` | 外部道路进入镇区 | QA-E01、QA-F01 |
| `TOWN_TOWNSQUARE` | 广场中心 | QA-E01、QA-E03 |
| `TOWN_NOTICEBOARD` | 委托发现 | QA-F01 |
| `TOWN_DISPATCHDESK` | 派遣准备 | QA-F01 |
| `TOWN_TAVERNFRONT` | 返回反馈/庆祝位置 | QA-E03、QA-F03 |
| `TOWN_CHURCHCOURT` | 听钟起点 | QA-E02 |
| `TOWN_SEAOVERLOOK` | 临海观景台 | QA-E01、QA-E02 |
| `TOWN_WRITINGDESK` | 记录本整理临时位置 | QA-F02 |
| `TOWN_TOWNEXIT` | 离开镇区 | QA-E01、QA-F03 |

## 通过条件

1. 视觉上保留旧地基、城墙、台阶和广场层次，建筑不悬空，镇区仍落在当前崖体上。
2. 结构复核保持 BH 的 304 个原有网格对象，新增 20 个镇区网格，锚点 9 个，路线 4 条。
3. Blender 独立副本可以重开，旧白模只作为被渲染排除的历史对象，当前地图和 UE 工程不写入。
4. UE 试玩前还要在实际角色尺度下验证 QA-E01、QA-E02、QA-F01、QA-F02、QA-F03。碰撞、导航、室内可进入性、交互触发和派遣状态暂未验证。

## 当前文件

- `BM_TownPlaySlice.blend` 独立镇区玩法验证副本
- `BM_compare.html` 视觉对照
- `BM_town_play_anchors.json` 锚点和路线数据
- `BMqa.log` 静态结构 QA

## 不包含

本轮不写入 `Current_BorderTown.blend`、UE 地图、正式 DataAsset、NPC 行为、对话、钟声、导航网格和最终碰撞。地面、道路、农田和水线沿用当前定稿版本。
