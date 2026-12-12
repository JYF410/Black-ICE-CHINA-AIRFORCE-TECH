# Black ICE 中国空军科技树 · 模组修改指导手册（修订版 v2）

> **本文件取代 `mod修改指导手册.pdf`（v1）。**
> v1 里关于「天数/箭头位置」「改完必须重启游戏」「脚本触发器直接改」等说法已经**过时或错误**，
> 以本文件与 `飞机科技制作SOP.md` 为准。
>
> - 想**新建/重写一架飞机** → 看 `飞机科技制作SOP.md`（10 步流程）
> - 想**改界面位置、修 bug、查症状** → 看本文件
> - 最后更新：2026-12-12

---

## 一、这个模组是什么

给黑冰（Black ICE）的中国加一整页**独立空军科技树**：飞机科技、机体、发动机、枪炮、炸弹、火箭、鱼雷，
全部是**本模组自建**，不依赖 BI 原来那套空军科技页。

| 依赖模组 | 工坊 id | 提供什么 |
|---|---|---|
| 黑冰本体 BI | `1851181613` | 基础游戏机制、scripted GUI 框架、特殊工程 |
| BlackICE Aircraft Designer (BIAD) | `3808452657` | 机体/模块/配件设计器框架（我们只借参数与贴图库） |
| 中系坦克科技页 | `3463196432` | `countrytechtreeview.gui` 底本 |

本模组目录：`Black ICE CHINA AIRFORCE TECH`，工坊副本 `3846728804`（手动覆盖发布）。

---

## 二、目录与文件职责

| 路径 | 作用 | 改它会影响 |
|---|---|---|
| `common/technologies/CHI_air.txt` | 全部科技定义（飞机 + 配件 + 发动机） | 科技树节点、依赖、解锁 |
| `history/units/ad_research_array_CHI.txt` | 研究数组：坐标、天数、归类 | 天数/箭头/连线位置 |
| `common/units/equipment/CHI_airframes.txt` | 28 个机体 | 设计器里能造的飞机 |
| `common/units/equipment/modules/*.txt` | 发动机 / 枪炮 / 炸弹 / 火箭 / 机身构型 | 设计器里的配件 |
| `interface/countrytechtreeview.gui` | 科技页布局（含每科技的 gridbox） | 图标位置、卡片尺寸 |
| `interface/ad_chi_air_technology.gfx` | 科技图标、机体立绘、机身构型图标 | 图标显示 |
| `interface/ad_chi_equipment_icons.gfx` | 配件图标（科技树 + 设计器） | 配件图标显示 |
| `common/scripted_guis/BI_tech_queue_china_air.txt` | 科技页的点击/天数/箭头覆盖层 | 天数、箭头位置 |
| `common/special_projects/projects/chi_air_projects.txt` | 自定义特殊工程「重型航空机炮」 | 30mm 机炮的研究前置 |
| `common/technology_tags/zz_CHI_air_technology.txt` | `chinaair_folder` 的可用性 | 科技页是否显示 |
| `common/on_actions/zz_CHI_air_startup.txt` | 开局：授予 `CHI_air` 旗、**直接授予起始科技 `tech_chi_aircraft`**、加载研究数组、发提示事件 | 科技树能否正常显示、起始两架飞机是否可用 |
| `localisation/{simp_chinese,english}/chi_air_l_*.yml` | 中英文本 | 名称/简介显示 |
| `events/zz_CHI_air_tip.txt` | 首次进入的提示新闻事件 | 提示弹窗 |
| `_DSH/` | 维护者文档（**不参与加载**） | 无 |

---

## 三、三套「三件套」

### 1. 一个科技

| 要写 | 文件 |
|---|---|
| 科技块 | `common/technologies/CHI_air.txt` |
| 数组 6 行 | `history/units/ad_research_array_CHI.txt` |
| gridbox | `interface/countrytechtreeview.gui` |
| 图标 `GFX_<科技id>_medium` | `interface/ad_chi_air_technology.gfx`（飞机/机体）或 `ad_chi_equipment_icons.gfx`（配件） |
| 中英本地化 | `localisation/…/chi_air_l_*.yml` |

缺任何一件 → 科技不显示、图标问号、或点了没反应。

### 2. 一架飞机机体

| 要写 | 说明 |
|---|---|
| `CHI_airframes.txt` 机体块 | `archetype` 决定角色（见下） |
| 机身构型模块 | `ad_air_modules_CHI_frame_config.txt` |
| `picture =` 立绘 | gfx 里注册 `GFX_<机体id>` |
| 装备本地化 | 名称 / `_short` / `_desc` |

机体 `archetype` 决定游戏里的归类，**不能靠换挂载改变**：

| archetype | 归类 |
|---|---|
| `cv_cas_equipment` | 舰载近距支援 |
| `cv_nav_bomber_equipment` | 舰载鱼雷/海军轰炸 |
| `mr_fighter_equipment` / `fighter_equipment` / `interceptor_equipment` | 战斗机类 |
| `cas_equipment` / `light_bomber_equipment` / `tac_bomber_equipment` / `quad_engine_bomber_equipment` | 对地/轰炸 |
| `flying_boat_equipment` / `scout_plane_equipment` / `transport_plane_equipment` | 特种 |
| `jet_mr_fighter_equipment` | 喷气机 |

> 同一架飞机要同时具备两种角色（例如九七式舰攻的爆击型 / 鱼雷型），做法是
> **做两个机体、各配一个机身构型**，用同一个科技解锁。

### 3. 一个配件模块

每个模块必须有：`category`（自命名 `ad_chi_<模块id>`）、`gui_category`、
`add_stats`、`multiply_stats`、`build_cost_resources`、`xp_cost`，以及
`GFX_EMI_<模块id>` 图标 + 名称本地化。

---

## 四、科技树坐标

```
tech_x = 327 + 70 × 列号
tech_y = 165 + 70 × 年份索引
年份索引：@1935=2  @1936=4  @1937=6  @1938=8  @1939=10  @1940=12
          @1941=14 @1942=16 @1943=18 @1944=20 @1945=22 @1946=24
```

- 科技块里的 `folder.position` 与数组的 `tech_x / tech_y` **必须一致**，否则图标与连线/气泡错位。
- 改整列布局后，**所有受影响科技的数组坐标都要一起重算**。

---

## 五、天数 / 箭头 / 连线（v1 手册写错的地方）

| 元素 | 是什么 | 位置 | 能不能调 |
|---|---|---|---|
| **天数** | `days` 按钮（`GFX_research_time_bg`） | 图标左下 | 能，`dx/dy` |
| **箭头** | `add_to_queue` 按钮（`GFX_focus_queue_add`） | 图标右下 | 能，`qx/qy` |
| **连线** | 引擎按 `path`/`dependencies` 画的线 | 图标之间 | **不能**，只能跟着图标走 |

全部在 `common/scripted_guis/BI_tech_queue_china_air.txt` 的 `days_click_enabled` 里：

```chi
				if = {
					limit = { check_variable = { global.tech_small@var:v > 0 } }   # 小格（配件）
					dx = tech_x - 110    dy = tech_y + 0
					qx = tech_x - 71     qy = tech_y - 4
				}
				else = {                                                          # 大卡（飞机）
					dx = tech_x - 170    dy = tech_y + 4
					qx = tech_x - 0      qy = tech_y + 0
				}
```

**几何依据**：大卡模板 `position=(-66,-7)`、`size=203×84`，所以卡片右边缘 = `tech_x`、
左边缘 = `tech_x−203`；小格模板 `position=(0,0)`、`size=72×72`，基准不同，两套数值不能通用。

> ⚠️ **不要用 `tech_unlocks` 做天数/箭头的判断**：虽然本模组的研究数组已在 2026-12-12 补齐
> `global.tech_unlocks@<科技>`（28 个科技 / 30 条，格式照 BI），但**新增科技时很容易忘记补**，
> 一旦漏掉，那个科技又会掉进小格分支。所以判定统一用数组里必然存在的 `tech_small`。

---

## 六、编码规则（血泪）

| 文件 | 编码 | BOM |
|---|---|---|
| `common/**/*.txt`、`history/**/*.txt` | UTF-8 | **无** |
| `interface/*.gfx`、`*.gui` | UTF-8 | **无** |
| `localisation/**/*.yml` | UTF-8 | **必须有 BOM** |

`.gfx` 带 BOM → 整个文件解析失败 → 里面注册的图标**全部**变问号。
判断：`Get-Content 文件 -Encoding Byte -TotalCount 3`，出现 `EF BB BF` 就是有毒。

---

## 七、症状 → 原因对照

| 症状 | 先查什么 |
|---|---|
| 配件图标**整批**变问号 | 对应 `.gfx` 是否有 BOM |
| 某个科技图标是问号 | 是否注册 `GFX_<科技id>_medium`、贴图路径是否存在 |
| **科技卡上的装备小图标变成徽章/怪图** | 缺 `GFX_<装备id>_medium`（引擎按命名约定动态查找，**静态引用扫描查不出来**） |
| 科技不显示在树上 | 数组是否有该科技 6 行；gui 是否有 `<id>_tree` gridbox |
| 科技显示了但点不了 | `dependencies` 是否指向不存在的科技；`allow` 条件是否永远为假 |
| 改天数/箭头**完全没反应** | `days_click_enabled` 的判断条件是否永远为假（数组里有没有那个变量） |
| 天数/箭头位置偏了 | `dx/qx` 数值；小格与大卡是否用错分支 |
| 天数/箭头和图标对不上 | `folder.position` 与数组 `tech_x/tech_y` 是否一致 |
| 挂载在机库里不出现 | 机体槽位的 `allowed_module_categories` 是否写了**模块 id**（应写 category）；科技是否解锁该模块 |
| 中文简介文字错乱/行距怪 | `_desc` 里是否夹了空格（中文旁不能有空格，段落用 `\n\n`） |
| 中文完全没显示 | `.yml` 是否丢了 BOM |

---

## 八、校验速查（改完必跑）

1. 所有 `.txt/.gfx/.gui` 括号配平为 0
2. 每个科技：数组 + gridbox + `_medium` 图标 + 本地化，四项齐全
3. 每个模块：`GFX_EMI_<id>` + 名称
4. 每个机体：`picture` 对应的 `GFX_` 存在
5. 坐标：`folder.position` ↔ `tech_x/tech_y` 全一致
   （注意 `y` 可能是 `@年份` 也可能是字面量如 `-2`，两种都要换算，否则会漏检起始科技）
6. 编码：gfx/gui/txt 无 BOM；yml 有 BOM
7. 本地化：无重复 key、无裸引号

---

## 九、绝对不要碰

- `Documents/Paradox Interactive/Hearts of Iron IV/mod/*.mod`、`dlc_load.json`（发布/启用由用户手动做）
- 坦克模组 `3463196432` 的任何文件（它只含黑冰 + AD + 坦克，永远不含空军内容）
- 黑冰/BIAD 本体文件（要覆盖就在本模组里同名文件覆盖）
- `common/scripted_guis` 里 BI 自己的文件（只改我们那份 `BI_tech_queue_china_air.txt`）

---

## 十、与 v1（PDF）的差异摘要

| v1 说法 | 现状 |
|---|---|
| 天数/箭头位置改 `zz_CHI_air_triggers.txt` 的 `CHI_air_time_estimate` | ❌ 该触发器**从未被调用**，文件已删除 |
| 用 `ui_research_time_estimate` 的 `tech_unlocks` 判断大卡 | ❌ 我们没生成 `tech_unlocks`，条件永远为假 |
| 改 scripted GUI 必须重启游戏 | ❌ 实测游戏内刷新即可生效 |
| `.gfx` 可以带 BOM | ❌ 会整份解析失败，图标全丢 |
| 配件图标都在 `ad_chi_equipment_icons.gfx` | ✅ 仍是，但已按 5 个分节整理 |
| 坐标公式 `327 + 70×列` / `165 + 70×年份` | ✅ 未变 |
