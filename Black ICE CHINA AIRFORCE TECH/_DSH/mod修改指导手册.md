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

## 五、研发耗时（`tech_cost`）

黑冰用的是一套**自定义科研系统**，科技要研究多少天，由研究数组里的 `tech_cost` 决定，不是科技块里的 `research_cost`。

### 5.1 改哪里

文件：`history/units/ad_research_array_CHI.txt`

```chi
	set_variable = { global.tech_cost@ad_chi_tech_hawk3 = 105 }    ← 需要的“研究点”，越大越慢
	set_variable = { global.tech_date@ad_chi_tech_hawk3 = 1935 }   ← 启用年份，决定提前研究惩罚
```

### 5.2 它是怎么算的

| 环节 | 位置 | 作用 |
|---|---|---|
| 每日进度累加 | `common/scripted_effects/dedicated_research_effects.txt` | 把研究速度加到 `current_research_progress` |
| 完成判定 | 同上 | `当前进度 > global.tech_cost@<科技>` 即完成 |
| 天数显示 | `common/scripted_localisation/00_scripted_localisation.txt` 的 `GetResearchDaysRemaining` | `(tech_cost − 当前进度) ÷ 有效速度 × 提前研究倍率` |

所以改 `tech_cost` 会**同时改变实际耗时和图标上天数气泡的数字**。

### 5.3 当前数值参考

| `tech_cost` | 大致对象 |
|---|---|
| 100 ~ 107 | 起始科技、大部分飞机（`1.05 → 105` 的换算） |
| 109 / 110 / 120 / 125 / 130 | 后期机型（P-51D、CXP-1001 等） |
| 27 ~ 54 | 枪炮 / 炸弹 / 火箭等配件（便宜） |

### 5.4 三种调法

| 目标 | 做法 | 影响范围 |
|---|---|---|
| 单个科技快/慢 | 改那一条 `tech_cost` | 只影响它 |
| 某一类统一调 | 该类所有 `tech_cost` × 系数 | 该类全部 |
| 全模组统一基准 | 不动 `tech_cost`，改黑冰 `common/defines/00_defines.lua` 的 `RESEARCH_BASE_DAYS`（黑冰设为 100） | **全模组**，慎改 |

### 5.5 注意事项

1. **`tech_cost` 与科技块的 `research_cost` 要一致**
   科技块里 `research_cost = 1.05` ⇔ 数组里 `tech_cost = 105`。黑冰自研系统只读数组那个，
   只改一边会出现“显示与实际不符”。建议以数组为准，改完把技术块的值 ×100 对齐。
2. **`tech_date` 决定提前研究惩罚**
   `1943` 的科技在 1939 年硬研究会被加惩罚，实际天数远大于 `tech_cost`。
   想放宽除了降 `tech_cost`，也可以提前 `tech_date`（同时改科技块 `start_year`）。
3. **改完要新开一局**：数组只在开局 `on_startup` 加载，读旧档不生效。

### 5.6 校验

| 检查 | 期望 |
|---|---|
| `tech_cost` 条数 | 等于科技数（当前 71） |
| `tech_date` 条数 | 等于科技数 |
| 与 `research_cost × 100` | 抽样一致 |
| 数组括号 | 0 |

---

## 六、天数 / 箭头 / 研发中高亮 / 进度条 / 连线

| 元素 | 是什么 | 位置 | 能不能调 |
|---|---|---|---|
| **天数** | `days` 按钮（`GFX_research_time_bg`） | 图标左下 | 能，`dx/dy` |
| **箭头** | `add_to_queue` 按钮（`GFX_focus_queue_add`） | 图标右下 | 能，`qx/qy` |
| **研发中高亮** | `active`（旋转光圈） | 盖在图标上 | 能，逐科技 `tech_ax / tech_ay` |
| **进度条** | `progress`（红色进度条） | 图标下沿 | 能，逐科技 `tech_py` |
| **连线** | 引擎按 `path`/`dependencies` 画的线 | 图标之间 | **不能**，只能跟着图标走 |

### 6.1 两套机制（最容易搞混）

| 元素 | 写在脚本 GUI 的 | 坐标从哪来 |
|---|---|---|
| 高亮 `active`、进度条 `progress` | `types` 段 | **数组里逐科技的** `global.tech_ax / tech_ay / tech_py` |
| 天数 `days`、箭头 `add_to_queue` | `properties` 段 | `days_click_enabled` 里的临时变量 `dx/dy/qx/qy` |

> `types` **不读** `days_click_enabled` 里设的临时变量，而且用的是**窗口绝对坐标**
> （写 `0` 会跑到科技树页面左上角）。所以高亮和进度条必须用数组里预存好的坐标。

### 6.2 天数 / 箭头：三段分支

文件 `common/scripted_guis/BI_tech_queue_china_air.txt`：

```chi
			days_click_enabled = {
				if = {                      # 发动机
					limit = { check_variable = { global.tech_engine@var:v > 0 } }
					dx = tech_x - 108   dy = tech_y - 2
					qx = tech_x - 75    qy = tech_y - 4
				}
				else_if = {                 # 其它配件小格
					limit = { check_variable = { global.tech_small@var:v > 0 } }
					dx = tech_x - 108   dy = tech_y - 2
					qx = tech_x - 70    qy = tech_y - 4
				}
				else = {                    # 飞机大卡
					dx = tech_x - 180   dy = tech_y + 4
					qx = tech_x - 8     qy = tech_y + 0
				}
			}
```

### 6.3 高亮 / 进度条：数组锚点

`history/units/ad_research_array_CHI.txt` 里每个科技 4 行：

```chi
	set_variable = { global.tech_ax@<科技> = <tech_x − 偏移> }   # 高亮/进度条的 x
	set_variable = { global.tech_ay@<科技> = <tech_y − 偏移> }   # 高亮 y
	set_variable = { global.tech_py@<科技> = <ay + 图标高> }      # 进度条：吸附图标下沿
	set_variable = { global.tech_engine@<科技> = 0/1 }           # 是否发动机
```

**不要手算**，新增或改完科技后跑一次：

```bash
python _DSH/gen_overlay_anchors.py
```

它会按类别自动重算全部锚点（幂等，重复跑不改内容）。

### 6.4 最终数值（实测对齐，勿随意改）

| 类别 | `ax` | `ay` | `py` | 天数 `dx/dy` | 箭头 `qx/qy` |
|---|---|---|---|---|---|
| 发动机小格 | `tech_x − 113` | `tech_y − 71` | `ay + 72` | `−108 / −2` | `−75 / −4` |
| 其它配件小格 | `tech_x − 105` | `tech_y − 71` | `ay + 72` | `−108 / −2` | `−70 / −4` |
| 飞机大卡 | `tech_x − 180` | `tech_y − 80` | `ay + 84` | `−180 / +4` | `−8 / 0` |

**几何依据**：大卡模板 `position=(-66,-7)`、`size=203×84`，卡片右边缘 = `tech_x`；
小格模板 `size=72×72`，基准不同，两套数值不能通用。

### 6.5 8px 的坑（gridbox）

`countrytechtreeview.gui` 里每个科技的 gridbox 有 `position.x`：

| 类型 | `position.x` |
|---|---|
| 飞机大卡 | **182** |
| 发动机 / 枪炮 / 炸弹等小格 | **190** |

两类天生差 8px。写错的后果就是「气泡整体偏 8px」或「只有某个科技偏」（例如 CW-21 曾误写成 190）。
**新增飞机用 182，新增配件用 190。**

### 6.6 排查顺序

| 现象 | 先查 |
|---|---|
| 所有科技统一偏几像素 | **gridbox 的 `position.x`** |
| 全跑到页面左上角 | `types` 又被写成临时变量或 0 |
| 越靠右下偏得越多 | 坐标里混进了绝对 `tech_x` |
| 只有某个科技偏 | 它自己的 gridbox x / 数组坐标 |
| 只有某一类偏（如发动机） | 该类需要单独偏移 |

> ⚠️ **不要用 `tech_unlocks` 做判断**：新增科技时很容易忘记补，漏了就会掉进错误分支。
> 判定统一用 `tech_small`（小格/大卡）和 `tech_engine`（发动机）。

### 6.7 特殊工程解锁的科技（如 30mm 阿登机炮）

这类科技不靠普通研究，而是**特殊工程完成后直接授予**，写法照《黑冰中国坦克科技》：

```chi
	# ① 特殊工程：完成即授予科技
	project_output = {
		country_effects = {
			set_country_flag = chi_air_30mm_cannon_unlocked
			custom_override_tooltip = {
				tooltip = tech_effect|ad_tech_chi_cannon_30mm
				set_technology = {
					ad_tech_chi_cannon_30mm = 1
					popup = yes
				}
			}
		}
	}

	# ② 科技块：只做前置保险，不要写 is_special_project_completed
	ad_tech_chi_cannon_30mm = {
		force_use_small_tech_layout = yes
		allow = {
			has_country_flag = chi_air_30mm_cannon_unlocked
		}
		...
	}
```

**两个坑：**

1. **特殊工程边框要 6 个底色 sprite，缺一个就会回退成大卡片**
   引擎按命名约定查找：`GFX_technology_<文件夹>_special_project_[small_]<状态>_item_bg`，
   状态有 **available / unavailable / researched** 三种，小格和大卡各一套：

   | sprite | 贴图 |
   |---|---|
   | `..._special_project_small_available_item_bg` | `technology_special_project_small_available_item_bg.dds` |
   | `..._special_project_small_unavailable_item_bg` | `technology_special_project_small_unavailable_item_bg.dds` |
   | `..._special_project_small_researched_item_bg` | `technology_special_project_small_researched_item_bg.dds` |
   | `..._special_project_available_item_bg` | `technology_special_project_big_available_item_bg.dds` |
   | `..._special_project_unavailable_item_bg` | `technology_special_project_big_unavailable_item_bg.dds` |
   | `..._special_project_researched_item_bg` | `technology_special_project_big_researched_item_bg.dds` |

   **只定义前两个**（我们原来的情况），研发完成后引擎找不到 `researched` 那一张，
   就会**回退到大卡片模板**——表现就是「研发完成后图标突然变成一个奇怪的长方形」。

2. **这种科技不要写 `allow = { is_special_project_completed = ... }`**
   工程完成时用 `set_technology` 直接授予即可（照坦克模组），科技块里用国家标志做保险。
   天数气泡与加队列箭头由 `global.tech_no_research_ui` 隐藏（生成器自动标记）。

---

## 七、编码规则（血泪）

| 文件 | 编码 | BOM |
|---|---|---|
| `common/**/*.txt`、`history/**/*.txt` | UTF-8 | **无** |
| `interface/*.gfx`、`*.gui` | UTF-8 | **无** |
| `localisation/**/*.yml` | UTF-8 | **必须有 BOM** |

`.gfx` 带 BOM → 整个文件解析失败 → 里面注册的图标**全部**变问号。
判断：`Get-Content 文件 -Encoding Byte -TotalCount 3`，出现 `EF BB BF` 就是有毒。

---

## 八、症状 → 原因对照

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

## 九、校验速查（改完必跑）

1. 所有 `.txt/.gfx/.gui` 括号配平为 0
2. 每个科技：数组 + gridbox + `_medium` 图标 + 本地化，四项齐全
3. 每个模块：`GFX_EMI_<id>` + 名称
4. 每个机体：`picture` 对应的 `GFX_` 存在
5. 坐标：`folder.position` ↔ `tech_x/tech_y` 全一致
   （注意 `y` 可能是 `@年份` 也可能是字面量如 `-2`，两种都要换算，否则会漏检起始科技）
6. 编码：gfx/gui/txt 无 BOM；yml 有 BOM
7. 本地化：无重复 key、无裸引号

---

## 十、绝对不要碰

- `Documents/Paradox Interactive/Hearts of Iron IV/mod/*.mod`、`dlc_load.json`（发布/启用由用户手动做）
- 坦克模组 `3463196432` 的任何文件（它只含黑冰 + AD + 坦克，永远不含空军内容）
- 黑冰/BIAD 本体文件（要覆盖就在本模组里同名文件覆盖）
- `common/scripted_guis` 里 BI 自己的文件（只改我们那份 `BI_tech_queue_china_air.txt`）

---

## 十一、与 v1（PDF）的差异摘要

| v1 说法 | 现状 |
|---|---|
| 天数/箭头位置改 `zz_CHI_air_triggers.txt` 的 `CHI_air_time_estimate` | ❌ 该触发器**从未被调用**，文件已删除 |
| 用 `ui_research_time_estimate` 的 `tech_unlocks` 判断大卡 | ❌ 我们没生成 `tech_unlocks`，条件永远为假 |
| 改 scripted GUI 必须重启游戏 | ❌ 实测游戏内刷新即可生效 |
| `.gfx` 可以带 BOM | ❌ 会整份解析失败，图标全丢 |
| 配件图标都在 `ad_chi_equipment_icons.gfx` | ✅ 仍是，但已按 5 个分节整理 |
| 坐标公式 `327 + 70×列` / `165 + 70×年份` | ✅ 未变 |
