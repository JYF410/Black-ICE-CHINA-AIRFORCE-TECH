# 飞机科技制作 SOP（标准作业流程）

> 以 **P-47D-23-RA** 的完成为范本固化。以后新增/重写任何一架飞机，按本流程执行即可一次到位。
> 配套文档：`新增飞机ID清单.md`（10 项 id 速查）、`科研UI雷区与经验.md`（UI 层雷区）。

---

## 一、固定规则（不可违背）

1. **所有配件必须独立建在本模组**（`Black ICE CHINA AIRFORCE TECH`），不得直接引用 BIAD 的模块作为本机专属挂载。
   参数可以照抄 BIAD 的同类模块。
2. **飞机科技图标左边相邻必须有一格专属发动机科技图标**（同一行、`x-2` 列）。
3. **挂载与武器科技图标放在科技树最左边**（枪炮 x=1~3、炸弹 x=6、火箭 x=7 等）。
4. 机体槽位里**只列本模组自己会解锁的类别**；BIAD 有、但 CHI 树永不解锁的（如副油箱）不要写进去，否则是死条目。

---

## 二、当前列布局（x 值）

| x | 内容 |
|---|---|
| 1 | 机枪 / 机炮（MAC31、西斯帕诺） |
| 2 | 7.7mm 勃朗宁 |
| 3 | 7.62mm / 12.7mm 勃朗宁 |
| 6 | 航空炸弹（50 / 100 / 500 / 1000 磅） |
| **9** | **航空火箭弹（M8、ROS-82、ROS-132）** |
| **15** | **发动机列（配 x=17 的战斗机）** |
| 17 | 战斗机（D510C、角斗士） |
| **20** | **发动机列（配 x=22 的多用途机）** |
| 22 | 多用途战斗机（鹰III、H-81A-2、P-47D-23-RA） |
| 27 | 战斗机（H-75M、P-40B/E、P-51D） |
| 30 | 起始科技 |
| 33 | 舰载战斗机（A5M、A6M2/3） |
| 39 | 近距支援（Hs123、V-11/12D） |
| 45 | 轻型/中型轰炸（马丁139、B-25C） |
| 49 | 中型轰炸（He111A、G4M2） |
| 53 | 重型轰炸（B-24J） |
| 56 | 水上飞机（PBY-5） |
| 58 | 侦察机（Ki-15、F-5） |
| 60 | 运输机（C-46） |

> 新飞机的发动机列 = 飞机列 `x - 2`。**再加新级别时，整列同步后移，并且必须同步改数组坐标**（见第六节）。
>
> 2026-12-12 作者插入航空火箭弹列（x=9）后，引擎与飞机各列整体右移；数组已同步重算。

---

## 三、坐标公式（数组里必须严格照此写）

```
tech_x = 327 + 70 × folder_x
tech_y = 165 + 70 × 年份索引
```

年份索引表（科技文件里的 `@年份` 变量）：

| 年份 | 索引 | 年份 | 索引 |
|---|---|---|---|
| 1930 | 0 | 1940 | 12 |
| 1935 | 2 | 1941 | 14 |
| 1936 | 4 | 1942 | 16 |
| 1937 | 6 | 1943 | 18 |
| 1938 | 8 | 1944 | 20 |
| 1939 | 10 | 1945 | 22 |
| | | 1946 | 24 |
| | | 1947 | 26 |

`tech_cost` = 科技的 `research_cost` × 100（例：1.05 → 105；0.4 → 40）。
`tech_small`：**飞机 = 0**（203×84 大格）；**配件科技 = 1**（72×72 小格）。

---

## 四、10 步流程

### 第 0 步：查资料，定参数

- 战雷 wiki：`https://wiki.warthunder.com/unit/<vehicle_id>`（武器挂载、发动机、速度）
- 若 wiki 有中文页（biligame）可用，反查 wikitext 更全：
  `https://wiki.biligame.com/warthunder/api.php?action=parse&page=<页名>&format=json&prop=wikitext`
- BIAD 里找最接近的现成机体/模块，抄数值（`D:\Steam\steamapps\workshop\content\394360\3808452657\common\units\equipment`）

产出：一张表 —— 飞机属性、发动机、机枪/机炮、炸弹、火箭。

### 第 1 步：建配件模块（3 个文件）

| 文件 | 放什么 |
|---|---|
| `modules/ad_air_modules_CHI_engine.txt` | 本机专属发动机 |
| `modules/ad_air_modules_CHI_weapons.txt` | 机枪 / 炸弹 / 火箭 |
| `modules/ad_air_modules_CHI_frame_config.txt` | 机体专属「机身构型」 |

模块模板（自命名 category，GUI 分类复用 BIAD 的）：

```text
	#<中文名>
	ad_chi_<模块id> = {
		category = ad_chi_<模块id>
		gui_category = ad_machinegun   # 或 ad_bomb / ad_engine_radial / ad_cannon / ad_frame_config
		sfx = sfx_ui_sd_module_turret  # 发动机用 sfx_ui_sd_module_engine
		add_stats = { ... }
		multiply_stats = { ... }
		build_cost_resources = { steel = 1 }
		xp_cost = 2
	}
```

炸弹/火箭还要带 `allow_mission_type` + `mission_type_stats`（照 BIAD 的 anm65 / m8 抄）。

### 第 2 步：建机体（`common/units/equipment/CHI_airframes.txt`）

```text
	#<中文名>
	ad_chi_<型号>_<角色>_equipment = {
		year = <年份>
		archetype = mr_fighter_equipment   # 多用途；战斗机用 fighter_equipment 等
		priority = <比同列上一架大>
		picture = ad_chi_<型号>_<角色>_equipment
		air_range / air_agility / air_defence / air_superiority / ... （照 BIAD 同型机）
		resources = { air_production = N aluminium = N rubber = 1 }
		module_slots = {
			ad_airforce_body_weapon = { required = no  allowed_module_categories = { <本机自建枪械> } }
			ad_airforce_wing_weapon = { ... }
			ad_airforce_hardpoints  = { ... 炸弹 / 火箭 ... }
			ad_airforce_powerplant  = { required = yes  allowed_module_categories = { <本机自建发动机> } }
			ad_airforce_frame_config = { required = yes  allowed_module_categories = { <本机自建机身> } }
			...
		}
		module_count_limit = { module = <自建模块> count < 2 }
		...
	}
```

**注意**：`module_slots` 里每个类别都必须能在本模组模块文件里找到同名 `category`，或至少由某个 CHI 科技解锁。

### 第 3 步：建科技（`common/technologies/CHI_air.txt`）

飞机科技：

```text
	#<中文名>
	ad_chi_tech_<型号> = {
		allow = { if = { limit = { original_tag = CHI } } }
		enable_equipments = { ad_chi_<机体> }
		enable_equipment_modules = {
			ad_chi_frame_config_<机体>
			<自建枪械>
			<自建炸弹>
		}
		path = { leads_to_tech = <后继飞机> research_cost_coeff = 1 }
		path = { leads_to_tech = ad_tech_chi_engine_<发动机> research_cost_coeff = 1 }
		dependencies = { <前置飞机> = 1 }
		research_cost = 1.05
		start_year = <年份>
		folder = { name = chinaair_folder  position = { x = <飞机列> y = @<年份> } }
		special_project_specialization = { specialization_air }
		ai_will_do = { factor = 1 }
		on_research_complete = { ... }
		categories = { <厂家>_air  light_fighter  air_equipment }
	}
```

发动机科技（**飞机列 x-2，同一年份行**）：

```text
	ad_tech_chi_engine_<型号> = {
		enable_equipment_modules = { ad_chi_engine_<型号> }
		research_cost = 1.09
		start_year = <年份>
		folder = { name = chinaair_folder  position = { x = <飞机列-2> y = @<年份> } }
		special_project_specialization = { specialization_air }
		categories = { air_equipment  ad_air_component }
		ai_will_do = { factor = 1 }
		on_research_complete = { ... }
	}
```

武器科技（最左列）：同发动机科技结构，`force_use_small_tech_layout = yes`，`position = { x = <武器列> y = @<年份> }`。

### 第 4 步：建 gridbox（`interface/countrytechtreeview.gui`）

在 `chinaair_folder` 容器的 gridbox 列表末尾（`containerWindowType = frenchair_folder` 之前）加：

```text
			#<中文名>
			gridboxtype = {
				name = "<科技id>_tree"
				position = { x = 190 y = 172 }
				slotsize = { width = 70 height = 70 }
				format = "UP"
			}
```

**每个科技都必须有一条**，名称必须是 `<科技id>_tree`。

### 第 5 步：写研究数组（`history/units/ad_research_array_CHI.txt`）

每个科技 6 行（放在文件末尾 `}` 之前）：

```text
	set_variable = { global.tech_x@<科技id> = <327+70×列> }
	set_variable = { global.tech_y@<科技id> = <165+70×索引> }
	set_variable = { global.tech_cost@<科技id> = <research_cost×100> }
	set_variable = { global.tech_date@<科技id> = <年份> }
	set_variable = { global.tech_small@<科技id> = <飞机0/配件1> }
	if = { limit = { NOT = { is_in_array = { global.chinaair_folder = token:<科技id> } } } add_to_array = { global.chinaair_folder = token:<科技id> } }
```

链式箭头（可选，但飞机换代建议写）：

```text
	if = { limit = { NOT = { is_in_array = { global.tech_dependents@<前置> = token:<本科技> } } } add_to_array = { global.tech_dependents@<前置> = token:<本科技> } }
	if = { limit = { NOT = { is_in_array = { global.tech_dependents@<本科技> = token:<后继> } } } add_to_array = { global.tech_dependents@<本科技> = token:<后继> } }
```

### 第 6 步：注册图标（2 个 gfx 文件）

| 文件 | 精灵 |
|---|---|
| `interface/ad_chi_air_technology.gfx` | `GFX_<科技id>_medium`（科技树）、`GFX_<机体>`（装备栏）、`GFX_EMI_ad_chi_frame_config_<机体>`（机身） |
| `interface/ad_chi_equipment_icons.gfx` | `GFX_<科技id>_medium`（配件科技图标）、`GFX_EMI_<模块id>`（设计器图标） |

```text
	spriteType = {
		name = "GFX_<名>"
		textureFile = "gfx/interface/...png 或 .dds"
	}
```

贴图优先复用现成资源（BIAD 的模块 png、BI 的飞机 dds），**不要在没贴图时硬造路径**。

### 第 7 步：本地化（中 + 英）

`localisation/simp_chinese/chi_air_l_simp_chinese.yml` 与 `localisation/english/chi_air_l_english.yml`：

```yaml
 <科技id>:0 "科技名"
 <科技id>_desc:0 "科技简介"
 <机体>:0 "装备名"
 <机体>_short:0 "短名"
 <机体>_desc:0 "装备简介"
 <frame_config>:0 "机身构型名"
 <模块id>:0 "配件名"
```

**硬性要求**：
- 文件必须 **UTF-8 带 BOM**；
- 简介里不能出现英文双引号 `"`（会截断），内层引号用中文 `“”`；
- 同一文件里同一 key 只能出现一次。
- **`_desc` 文本内不要写空格**（详见下方专条）。

#### ⚠️ desc 文本内禁止空格（用户实测规则）

HOI4 的 desc 渲染里，**文本之间的空格会被当作换行处理**。中文简介里一旦夹空格
（例如 `1945 年 4 月`、`P-47D-23-RA 采用`、`12.7 毫米`），游戏里就会出现**文本格式错位、
行距混乱、阅读观感交叉**。

**写法规范**：

| ❌ 错误（带空格） | ✅ 正确（无空格） |
|---|---|
| `1945 年 4 月，7 架移交` | `1945年4月，7架移交` |
| `P-47D-23-RA 采用剃刀背座舱` | `P-47D-23-RA采用剃刀背座舱` |
| `装 8 挺 12.7 毫米机枪` | `装8挺12.7毫米机枪` |
| `R-2800-59 双黄蜂` | `R-2800-59双黄蜂` |

规则：
1. **中文与数字 / 英文型号 / 单位之间一律不加空格**（直接相连）；
2. 英文型号内部原有的连字符、空格保持原样（如 `AN-M65A1`、`P-40E` 本身没有空格即可）；
3. **段落换行用 `\n\n`**，不要依靠空格或物理换行；
4. 半角空格只在英文 `_desc` 里按英文语法使用。

> 2026-12-12 用户实测后补充。当日已把历史遗留的 22 条带空格 `_desc` 全部清理完毕
> （只改文本内容，键名/结构/BOM 均未动），此后新写的 desc 一律按本规则。

#### ✍️ 文本风格规范（作者改稿习惯，照做）

**一、命名**（`<key>:0 "…"` 引号里的内容）

| 类型 | 格式 | 实例（作者定稿） |
|---|---|---|
| **飞机科技名** | `<中文厂名><型号><绰号/制式名>` —— **无空格、无角色后缀** | `共和P-47D-23-RA“雷电”`、`寇蒂斯CW-21“恶魔”`、`伏尔提P-66“先锋”`、`共和P-43“枪骑兵”`、`北美P-51D“野马”`、`亨舍尔Hs123`、`亨克尔He111A`、`洛克希德F-5“闪电”`、`寇蒂斯C-46“突击队员”`、`三菱Ki-15`、`马丁139WC`、`北美B-25C米切尔` |
| 机体（装备）名 | `<中文厂名><型号><角色>`（可带角色后缀） | `亨舍尔Hs123俯冲轰炸机`、`北美B-25C米切尔轰炸机`、`寇蒂斯C-46突击队员运输机` |
| 机身构型 | `<机体名>机身构型` | `亨舍尔Hs123俯冲轰炸机机身构型`、`P-51D战斗机机身构型` |
| 发动机 | `<中文厂名><型号><系列名>发动机` | `普惠R-2800-59双黄蜂发动机`、`艾里逊V-1710-33发动机`、`莱特旋风R-1820-F53发动机` |
| 枪炮 | `<口径><名称>机枪×N`（乘号紧贴） | `12.7mm勃朗宁机枪`、`12.7mmM2勃朗宁机枪×4` |
| 炸弹 | `<重量>磅<型号>通用炸弹×N` | `1000磅AN-M65A1通用炸弹×1` |
| 火箭 | `<口径>英寸<型号>火箭弹×N` | `4.5英寸M8火箭弹×6` |

- **科技名不留角色后缀**：写 `亨舍尔Hs123`，不写 `亨舍尔Hs123俯冲轰炸机`；
  写 `洛克希德F-5“闪电”`，不写 `洛克希德F-5闪电侦察机`。
- **科技名里型号内部的空格也要去掉**：`Hs123`、`He111A`（但**描述里保留** `Hs123`、`He111`）。
- **绰号用中文引号 `“”` 的条件**：绰号是**专有名词**（雷电、恶魔、先锋、枪骑兵、野马、
  解放者、卡特琳娜、闪电、突击队员）时加引号；是**型号通行名/制式名**
  （米切尔、一式陆攻、九六式舰战、零式舰战二一型）时直接连写，不加引号。
- **厂名一律用规范中文简称**：**普惠**（不是「普拉特&惠特尼」）、共和、霍克 / 寇蒂斯、
  艾里逊、莱特、布里斯托、伏尔梯、伏尔提、亨舍尔、亨克尔、北美、联合、洛克希德、马丁、三菱、中岛。
- **科技名 = `_short`，两者用完全相同的字符串**（装备名可另用带角色后缀的长名）。
- **描述（`_desc`）里型号自带空格照原样保留**：`Hs123`、`He111`、`Hispano-Suiza 12YCRS V-12`。

**二、注释同步**（模块 / 机体 / 科技文件里的 `#` 注释）

文件里的中文注释必须**与本地化名称写成同一串文字**（作者习惯）：

| 位置 | 实例 |
|---|---|
| 模块前 | `#12.7mm勃朗宁机枪×4`、`#1000磅AN-M65A1通用炸弹×1`、`#4.5英寸M8火箭弹×6` |
| 机体前 | `#共和P-47D-23-RA“雷电”多用途战斗机`、`#霍克H-81A-2多用途战斗机` |
| 科技前 | `#柯蒂斯P-40B`、`#普惠R-2800-59` |

- 名称部分必须与本地化**完全一致**（含 `×N`、空格规则）；
- 允许在名称后用**括号加备注**，如
  `#P-47D-23-RA多用途战斗机机身构型（照 BIAD ad_frame_config_republic_p47d_equipment_1）`；
- 旧条目的注释若尚未重做，可暂留旧写法，随该飞机重做时一并统一。

**三、本地化分区顺序**（作者当前排版）

```
列标题 CHI_air_col_* → 起始科技 tech_chi_aircraft → 武器科技（枪炮 → 炸弹 → 火箭，按口径/重量递增）
→ 飞机（按科技树从左到右）→ 事件 / UI 文本
```

**四、描述模板**（`_desc`）

| 类型 | 结构 |
|---|---|
| 武器科技 | 一句话：`该武器可安装于<机型>、<机型>` |
| 炸弹科技 | 一句话：`<N>磅航空炸弹`；新式可写一句用途说明 |
| 发动机 | `<型号>\n\n发动机类型：…\n功率：…\n排量：…\n缸径×行程：…\n干重：…\n\n<历史说明>` —— **参数行之间用单个 `\n`，板块之间用 `\n\n`** |
| 飞机科技 / 机体 | **2~3 段**历史叙述，`\n\n` 分段：①型号与来历 ②武器与性能 ③服役与结局 |
| 特殊单位 | 首行 `单位类型：<类型>\n\n`，其后接叙述 |

**五、数字与单位**：一律阿拉伯数字，紧贴中文单位 —— `12.7毫米`、`1000磅`、`4.5英寸`、
`2300马力`、`2800转`、`45.9升`。

**六、用词**：历史叙述用书面语，型号首次出现给全称，后续可简称；
不用「普拉特&惠特尼」这类冗长译名，一律用「普惠」。

> **两条统一写法（作者 2026-12-12 决定，已全模组执行）**：
> 1. **炸弹名一律用全角乘号 `×N`**（`50磅航空炸弹×1`、`1000磅AN-M65A1通用炸弹×2`），
>    不再使用半角 `x`；
> 2. **枪炮名一律写「勃朗宁」**（不用「布朗宁」），且模块 / 机体 / gfx / gui 的注释
>    与本地化保持同一写法。

> 2026-12-12 依作者对 P-47D-23-RA 的两次改稿归纳（12:24 与 12:38 版）。
> 仍带空格的只剩 14 个旧飞机科技名（`霍克 H-75M`、`P-40B 战鹰` 这类「型号 + 空格 + 绰号」写法）
> 和 P-47D 的机身构型名。
>
> **处置决定（作者 2026-12-12）**：这些旧条目**暂不单独清理**，等将来重做/补齐对应飞机时，
> 在该飞机的工作里一并按本规范统一（即「重写哪架，就顺手规范化哪架的文本」）。

### 第 8 步：校验（见第五、六节脚本）

### 第 9 步：交付

改完由用户手动覆盖到工坊副本（`3846728804`），进游戏验证：科技出现、图标正确、设计器能装齐配件。

### 第 10 步（可选）：换 3D 模型

想让机场上飞的是特定机型，按**第九节**做四层：`mesh` → `pdxmesh` → `entity` → `graphic_db` 映射。
只换科技图标不算换模型；**模型相关改动必须重启游戏才生效**。

#### 🤖 批量补齐多架飞机时（脚本化）的额外注意

一次性补 5 架以上时用脚本生成最省事，但**必须**：

1. **先整份备份** 11 个目标文件（`%TEMP%\chi_air_backup_<时间戳>\`）；
2. **本地化不要同时追加科技名/简介**——已有 key 会重复，追加后必须去重：
   **名称保留新写法、简介保留原有手写文本**；
3. **新 id 不能与旧 id 仅大小写不同**（`r1820_f53` vs `R1820_F53` 会撞车），
   冲突时加后缀：`r1820_f53_v11`；
4. **火箭/特殊挂载写类别不要写模块 id**（ROS 的 `category` 是 `ad_underwing_extra`，
   写 `ad_chi_rocket_ros82_4x` 会导致该挂载永不显示）；
5. 生成后**必须**跑完第五、六节全部校验项。

> 2026-12-12 用脚本一次补齐 15 架飞机（CAS / 轰炸 / 舰战 / 水上 / 侦察 / 运输），
> 上述 4 个坑全部实际踩到，已修复。

---

## 五、校验清单（每次必跑）

| # | 检查 | 判定 |
|---|---|---|
| 1 | 9 个数据文件括号配平 | 差值全 0 |
| 2 | 每个科技都有 `tech_x` + gridbox + `GFX_<id>_medium` | 三项齐全 |
| 3 | 每个数组条目都有对应科技定义（CXP1001 这类 WIP 除外） | 无孤儿 |
| 4 | 机体槽位类别 / `module_count_limit` / 科技 `enable_equipment_modules` | 全部能解析到模块 |
| 5 | sprite 名重复 / 贴图文件存在（本模组+BIAD+BI+原版） | 无重复、无缺失 |
| 6 | 本地化 BOM / 引号 / 重复 key | 全通过 |
| 7 | **folder 位置 ↔ 数组坐标** | 全一致 |
| 8 | **`.gfx` / `.gui` / `.txt` 开头 3 字节** | **必须无 BOM**（见第七节） |
| 9 | **批量重排 / 批量改写后，与备份逐块 diff** | 无意外丢失字段 |

复用脚本见 `新增飞机ID清单.md` 第五节的 PowerShell 片段。

---

## 六、坐标一致性（最容易翻车的一项）

**症状**：图标在 A 处，气泡/箭头/天数偏到 B 处。

**原因**：图标由 `folder.position`（经 gridbox）决定；气泡/箭头/天数由数组里的 `tech_x/tech_y` 决定。两者必须满足第三节公式。

**排查**：逐个科技对比 `327+70×folder_x` 与数组 `tech_x`。

> ⚠️ **校验脚本的盲区（2026-12-12 踩到）**：起始科技 `tech_chi_aircraft` 的
> `folder.position` 是 `{ x = 31 y = -2 }`——**y 是字面量 `-2` 而不是 `@年份`**。
> 只检查 `y` 匹配 `@\d+` 的脚本会直接跳过它，于是它的数组 `tech_x` 长期停在旧列（2217/列27），
> 而科技块已是 x=31（2497），导致「中华民国空军」这张卡的天数与箭头整体左偏约 280px，
> 而且**每次跑坐标校验都显示"全部一致"**。
>
> 正确做法：`y` 既可能是 `@年份` 也可能是字面量，两种都要换算：
> `y_index = (@年份 → 查表) or (字面量 → 直接取值)`，`tech_y = 165 + 70 × y_index`。

**修法**：批量重写数组里的 `tech_x/tech_y`（不要动其它字段）。改整列布局后**必须**同步重算所有受影响的科技。

---

## 七、已知坑（踩过的）

| 坑 | 现象 | 处理 |
|---|---|---|
| 编辑工具写 .yml 会去掉 BOM | 游戏忽略中文本地化 | 每次改完把 BOM 写回（替换首行 `l_simp_chinese:` → BOM+它） |
| sprite 重名 | 后定义的覆盖前面的，图标可能变错 | 注册前先搜一遍 `GFX_<名>` |
| 机体槽位写了 BIAD 类别但 CHI 树不解锁 | 该槽位永远是空的 | 只列本模组会解锁的类别 |
| 配件科技没写进数组 | 科技树不显示 → 相应挂载永远解锁不了 | 每个科技必写 6 行 |
| 数组坐标用旧值 | 气泡/箭头与图标脱开 | 按第三节公式重算 |
| `body_weapon` 与 `motorkanone` 混用 | 注释与实际槽位不符 | 机头/机翼枪械放 `body_weapon`/`wing_weapon`，发动机轴炮放 `motorkanone` |
| 模块 `category` 抄了 BIAD 的名字 | 与 BIAD 模块混用、或槽位对不上 | 一律 `category = ad_chi_<模块id>`（自命名） |
| `research_cost` 写成整数（如 60） | 实际研究耗时异常 | 用 0.xx 形式，数组里再 ×100 |
| **`_desc` 文本里夹空格** | 游戏里空格被当换行，**文本格式错位、行距混乱、阅读观感交叉** | 中文与数字/型号/单位之间不加空格，段落用 `\n\n`（见第 7 步专条） |
| **批量追加本地化** | 与已有 key 重复（duplicate key 警告，后写的覆盖先写的） | 生成后去重：名称留新版、简介留原版 |
| **新 id 与旧 id 仅大小写不同** | `r1820_f53` 与 `R1820_F53` 撞车，定义/精灵重复 | 冲突时加后缀（`r1820_f53_v11`） |
| **把模块 id 当作槽位类别写** | 该挂载在机库里永远不出现 | 火箭等通用挂载写 `ad_underwing_extra`，不要写模块 id |
| **`.gfx` / `.gui` / `.txt` 被写成带 BOM** | **该文件整体解析失败——里面注册的所有 sprite 全部消失，配件图标在科技树和设计器里变成问号/空白**（2026-12-12 整理 `ad_chi_equipment_icons.gfx` 时踩到，105 个图标全丢） | 这三类文件一律 **UTF-8 无 BOM**；只有 `.yml` 要 BOM。Python 写文件时用 `encoding='utf-8'`，**不要用 `utf-8-sig`**；写完整份检查开头 3 字节不能是 `EF BB BF` |
| **批量重排科技文件会丢块内字段** | 科技块里的 `path` / `dependencies` / `allow` 等整段消失，表现为科技没有前置（2026-12-12 重排 `CHI_air.txt` 时 CXP-1001 丢了 `path` + `dependencies`，变成 1946 年随时可点） | 重排前先备份；重排后**逐块 diff**（把每块去注释、压空白后与备份比对），有差异必须逐条确认是有意改动 |

---

### 7.1 文件编码铁律（血泪）

| 文件类型 | 编码 | BOM |
|---|---|---|
| `common/**/*.txt` | UTF-8 | **无** |
| `interface/*.gfx`、`*.gui` | UTF-8 | **无** |
| `history/**/*.txt`、`localisation/**/*.yml`（txt 部分） | UTF-8 | **无** |
| `localisation/**/*.yml`（本地化） | UTF-8 | **必须带 BOM** |

- 判断命令（PowerShell）：`Get-Content 文件 -Encoding Byte -TotalCount 3 | ForEach-Object { '{0:X2}' -f $_ }`
  - 输出 `23 ...` / `73 70 72`（`spr`）/ `40 54 45`（`@TE`）→ 正常
  - 输出 `EF BB BF` → **有毒，必须去掉**
- 去 BOM：读入后 `$t -replace "^\uFEFF", ""`，再用 `New-Object System.Text.UTF8Encoding($false)` 写回。
- **症状对照**：科技树/设计器里**整批**配件图标同时变问号 → 先查对应 `.gfx` 的 BOM，而不是逐个查 sprite 名。

---

### 7.2 图标文件组织规范（`interface/ad_chi_equipment_icons.gfx`）

一个文件只管**配件图标**（科技树配件 + 设备设计器），飞机科技图标与机体立绘放在 `ad_chi_air_technology.gfx`。

固定 5 个分节，顺序和科技树一致：

```
#装备设计器 / 科技树配件图标
spriteTypes = {
	##航空发动机              ← 27 台，按飞机顺序（12Xbrs → 水星IX → R-1820-F53 → … → R-2800-51）
	##航空机炮                ← MAC31、20mm 西斯帕诺（1x/4x）、7.7/7.62/12.7/12.7×4、30mm 阿登
	##航空炸弹                ← 50/100/250/500/1000/2000 磅、深水炸弹
	##航空火箭                ← M8、ROS-82、ROS-132
	##航空鱼雷                ← 九一式
}
```

每个配件组固定两个 sprite（顺序也是这个）：

| sprite | 命名 | 用途 |
|---|---|---|
| 科技图标 | `GFX_ad_tech_<科技id>_medium` | 科技树格子 |
| 设计器图标 | `GFX_EMI_<模块id>` | 装备设计器槽位 |

- 注释写**中文名**，重名的型号必须加后缀区分（如「（V-11型）」「（F-5型）」「（马丁139型）」）。
- **科技 id 与它解锁的模块 id 必须同名**：`ad_tech_chi_engine_R1820_F53` ↔ `ad_chi_engine_R1820_F53`
  （2026-12-12 修过一次：模块原来叫 `ad_chi_engine_Cyclone_R_1820_F53`，全树唯一一对不同名的）。

### 7.3 命名一致性自查（改完顺手跑）

| 检查 | 判定 |
|---|---|
| 每个模块都有 `GFX_EMI_<模块id>` | 0 缺失 |
| 每个科技都有 `GFX_<科技id>_medium` | 0 缺失 |
| 科技 id 与 `enable_equipment_modules` 里的模块 id | 同名（引擎类必查） |
| 同名中文名不超过 1 个 | 有重复就加型号后缀 |
| 引擎中文名带系列名 | 普惠 R-1830/R-2800 一律「双黄蜂」；R-1830-S3C4G 不要写成 R-1830-33 |

> ⚠️ **清理图标时别只看静态引用（2026-12-12 踩到）**：
> 引擎会按命名约定**动态查找** `GFX_<装备id>_medium`（科技卡上展示该科技解锁的装备小图标）。
> 这类 sprite 在我们的 `.gfx` / `.gui` 里**没有任何显式引用**，静态扫描会误判成"未使用"。
> 当时删掉了 `GFX_ad_chi_cr_32_fighter_equipment_medium` 和
> `GFX_ad_chi_vought_o2u_export_equipment_medium`，结果起始科技「中华民国空军」卡上的
> 菲亚特 C.R.32 与沃特 O2U-1D 图标变成了空军徽章（找不到 sprite → 回退到默认图）。
>
> **规则**：凡是科技 `enable_equipments` 里出现的装备，都可能有 `GFX_<装备id>_medium` 需求；
> 删除前先确认「该装备是否被某个科技的解锁预览用到」。宁可留着，也不要按"未引用"直接删。

---

### 7.4 科技图标上的「天数 / 箭头 / 连线」定位（2026-12-12 全过程记录）

#### 元素与口径

| 作者说 | 实际元素 | 贴图 | 位置 | 由谁控制 |
|---|---|---|---|---|
| **天数** | `days` 按钮 | `GFX_research_time_bg` | 图标左下 | 临时变量 `dx` / `dy` |
| **箭头** | `add_to_queue` 按钮 | `GFX_focus_queue_add` | 图标右下 | 临时变量 `qx` / `qy` |
| **连线** | 科技依赖线 | 引擎绘制 | 图标之间 | 科技 `folder.position`（改不了） |

绘制逻辑全在 `common/scripted_guis/BI_tech_queue_china_air.txt` 的 `properties` + `days_click_enabled`。

#### 关键几何（决定偏移量）

`interface/countrytechtreeview.gui` 里两个卡片模板：

```chi
	# 大卡（有解锁装备的飞机）
	name = "techtree_chinaair_folder_item"
	position = { x = -66 y = -7 }
	size = { width = 203 height = 84 }

	# 小格（纯配件）
	name = "techtree_chinaair_folder_small_item"
	position = { x = 0 y = 0 }
	size = { width = 72 height = 72 }
```

配合 `tech_x = 327 + 70 × 列`：

- **大卡**：左边缘 = `tech_x − 203`，右边缘 = `tech_x` → 天数 `dx = -170`（左下角），箭头 `qx = 0`（右下角）
- **小格**：天数 `dx = -110`，箭头 `qx = -71`（实测值，两套不能通用）
- 垂直方向：大卡 `dy = +4` / `qy = 0`；小格 `dy = 0` / `qy = -4`

#### ⚠️ 本次最大的坑：判断条件永远为假

最初照 BI 原版写：

```chi
limit = { check_variable = { global.tech_unlocks@var:v^num > 0 } }
```

而 **本模组的 `history/units/ad_research_array_CHI.txt` 从未生成过 `tech_unlocks` 数组**
（BI 自己有 1312 条，我们是 0 条）→ 条件**永远为假** → 所有科技都走 `else` 分支 →
**改 `if` 分支的数值完全没反应**，白改了好几轮。

正确做法：用数组里真实存在的 `global.tech_small`：

```chi
				if = {
					limit = { check_variable = { global.tech_small@var:v > 0 } }
					# 小格（配件）
					dx = tech_x - 110    dy = tech_y + 0
					qx = tech_x - 71     qy = tech_y - 4
				}
				else = {
					# 大卡（飞机）
					dx = tech_x - 170    dy = tech_y + 4
					qx = tech_x - 0      qy = tech_y + 0
				}
```

#### 排查顺序（下次「改了没反应」照这个走）

1. **先确认条件能不能成立**：`check_variable` 里引用的数组，在 `ad_research_array_CHI.txt` 里搜索是否存在。不存在 → 该分支是死代码。
2. 确认改的是**正在被调用的那个函数**：脚本 GUI 的 `triggers` 段里，裸写的 `xxx = yes` 不会执行，必须挂成 `<property>_visible` / `_click_enabled`。
3. 确认属性真的读了变量：`properties` 里 `x = dx` / `x = qx`，而不是硬编码的 `global.tech_x`。
4. 最后才怀疑数值大小。

#### 其它已知事实

- **scripted GUI 改动不必重启游戏**：实测在游戏内刷新科技页即可生效（与常见说法不同，记下来省时间）。
- **`tech_unlocks` 已补齐（2026-12-12）**：`ad_research_array_CHI.txt` 末尾按 BI 格式补了 30 条
  `if = { limit = { NOT = { is_in_array = { global.tech_unlocks@<科技> = token:<装备> } } } add_to_array = { global.tech_unlocks@<科技> = token:<装备> } }`，
  覆盖 28 个解锁装备的科技。
  **注意**：脚本 GUI 里那 6 处 `if (tech_unlocks > 0)` 还会连带查 `ROOT.research_mios@var:v`（设计团队），
  我们没给科技分配 MIO，所以「设计团队图标」仍然不会显示——这是数据本身没有，不是 bug。
  天数/箭头的分支判定用的是 `tech_small`，不受影响。
- **新增科技后记得同步补 `tech_unlocks`**，否则该科技的大卡覆盖层又会被判成小格。
- 大卡宽度固定 203，所以同一条偏移对所有飞机都适用；**小格与大卡必须分开算**，不能共用数值。

---

### 7.5 研发中高亮 / 进度条 / 天数 / 箭头 的最终定位方案（2026-12-13 调准，数值已验证）

> 这是 7.4 的续篇：7.4 解决「天数 + 箭头」，本节补上「研发中高亮（active）」和「进度条（progress）」，
> 并记下两类元素**求值时机不同**导致的大坑，以及 8px 的 gridbox 差异。

#### 7.5.1 四个元素分别是什么

| 元素 | 在脚本 GUI 里的名字 | 贴图 | 尺寸 |
|---|---|---|---|
| 研发中高亮（旋转光圈） | `active`（**types**） | `research_active.dds` / `..._small.dds` | 大卡 203×84、小格 72×72 |
| 研发进度条 | `progress`（**types**） | `GFX_research_active_progressbar_long` | 203×6 |
| 天数气泡 | `days`（**properties**） | `GFX_research_time_bg` | 约 40×20 |
| 加队列箭头 | `add_to_queue`（**properties**） | `GFX_focus_queue_add` | 约 30×30 |

#### 7.5.2 关键区别：types 和 properties 求值时机不同

这是踩了十几轮才确定的结论：

- **`properties`（days / add_to_queue）**：可以在 `days_click_enabled` 里用 `set_temp_variable` 算 `dx/dy/qx/qy`，
  然后 `x = dx` 直接生效，**按条目逐次求值**。
- **`types`（active / progress）**：**不读**那些临时变量。写 `x = ax` 会拿到 0 或别的科技残留值，
  表现为「气泡跑到页面左上角 / 左中，而且每个科技位置都不一样」。
- `types` 的 x/y 是**窗口绝对坐标**（写 `0` = 整页左上角），所以必须给它**每个科技自己的绝对坐标**。

#### 7.5.3 最终方案：数组里逐科技预存绝对坐标

在 `history/units/ad_research_array_CHI.txt` 里，给 71 个科技各写 4 个变量：

```chi
	set_variable = { global.tech_ax@<科技> = <tech_x - 偏移> }   # active 高亮的 x
	set_variable = { global.tech_ay@<科技> = <tech_y - 偏移> }   # active 高亮的 y
	set_variable = { global.tech_py@<科技> = <tech_y - 偏移> }   # progress 进度条的 y
	set_variable = { global.tech_engine@<科技> = 0/1 }           # 是否发动机（供 days 分支用）
```

`types` 里：

```chi
			active = {
				image = "[GetResearchActiveOverlay]"
				x = global.tech_ax@var:v
				y = global.tech_ay@var:v
			}
			progress = {
				image = "[GetResearchActiveProgress]"
				frame = ROOT.research_progress@var:v
				x = global.tech_ax@var:v
				y = global.tech_py@var:v
			}
```

`properties` 里（天数 / 箭头）走 `days_click_enabled` 的三段分支：

```chi
			days_click_enabled = {
				if = {      # 发动机（靠 tech_engine 判定）
					limit = { check_variable = { global.tech_engine@var:v > 0 } }
					set_temp_variable = { dx = { value = global.tech_x@var:v  add = -108 } }
					set_temp_variable = { dy = { value = global.tech_y@var:v  add = -2 } }
					set_temp_variable = { qx = { value = global.tech_x@var:v  add = -75 } }
					set_temp_variable = { qy = { value = global.tech_y@var:v  add = -4 } }
				}
				else_if = { # 其它配件小格
					limit = { check_variable = { global.tech_small@var:v > 0 } }
					... dx -108 / dy -2 / qx -70 / qy -4
				}
				else = {    # 飞机大卡
					... dx -180 / dy +4 / qx -8 / qy 0
				}
			}
```

#### 7.5.4 最终数值（实测对齐，直接用）

| 类别 | 数量 | active `ax` | active `ay` | progress `py` | 天数 `dx/dy` | 箭头 `qx/qy` |
|---|---|---|---|---|---|---|
| 发动机小格 | 27 | `tech_x − 113` | `tech_y − 71` | **`ay + 72`**（= `tech_y + 1`） | `-108 / -2` | `-75 / -4` |
| 其它配件小格 | 16 | `tech_x − 105` | `tech_y − 71` | **`ay + 72`**（= `tech_y + 1`） | `-108 / -2` | `-70 / -4` |
| 飞机大卡 | 28 | `tech_x − 180` | `tech_y − 80` | **`ay + 84`**（= `tech_y + 4`） | `-180 / +4` | `-8 / 0` |

> **进度条用「吸附」而不是硬编码**：`py = ay + 图标高`（小格 72、大卡 84），
> 这样进度条顶边永远贴着图标下沿；将来改 `ay` 或换图标尺寸，进度条会自动跟随，不用重调。
> 实测效果：红色进度条正好压在图标的底边上。

> 注意 `tech_x` 是图标/卡片的**右边缘**，`tech_y` 是**基线**，所以减去的是「宽度 + 少量内边距」，不是正好等于图标宽高。

#### 7.5.5 8px 的坑：gridbox 的 `position.x`

调节过程中发现「发动机小格的气泡比其它小格偏右 5~8px」，最后定位到 **gridbox 的 position.x**：

| 类型 | gridbox `position.x` | 数量 |
|---|---|---|
| 飞机大卡 | **182** | 27 |
| 发动机 / 枪炮 / 炸弹等小格 | **190** | 44 |

- 两类天生差 **8px**，这就是「发动机比其它小格偏 8px」的根源（靠 anchor 多减 8 才对上）。
- **CW-21「恶魔」和霍克 H-81A-2 曾经误写成 190**（它们是飞机，应当 182），
  表现就是「这两个科技的气泡单独偏左 8px，像是没跟着一起调」——已修正。
- **铁律**：新增飞机 → gridbox 用 `x = 182`；新增配件 → `x = 190`。

#### 7.5.6 校验清单（改完这四类元素后必查）

1. `ad_research_array_CHI.txt` 里 `tech_ax / tech_ay / tech_py` 各 71 条，`tech_engine` 71 条（其中 27 条 = 1）；
2. `countrytechtreeview.gui` 的 chinaair_folder 内：x=182 的 gridbox 数量 = 飞机数，x=190 = 小格数；
3. `days_click_enabled` 是 `if(tech_engine) → else_if(tech_small) → else` 三段；
4. `types` 的 `active/progress` 只引用 `global.tech_ax/ay/py`，**不要**引用临时变量；
5. 数组改动要**新开一局**才生效（scripted GUI 部分不用重启）。

> 📄 本节的完整反思、五个误区、新增科技的操作清单与排查决策树，
> 见 **`_DSH/覆盖层定位-反思与新增科技清单.md`**。
> 新增科技后只需跑一次 **`python _DSH/gen_overlay_anchors.py`** 自动补齐 `tech_ax/ay/py/engine`。

---


## 八、P-47D-23-RA 实例（速查）

| 项目 | 值 |
|---|---|
| 飞机科技 | `ad_chi_tech_p47d`，(18, @1943) |
| 发动机科技 | `ad_tech_chi_engine_r2800_59`，(16, @1943) |
| 机关炮科技 | `ad_tech_chi_mg_browning_127`，(3, @1935)，解锁 1x/2x/4x |
| 炸弹科技 | `ad_tech_chi_bomb_500lb`(6,@1939)、`ad_tech_chi_bomb_1000lb`(6,@1941) |
| 火箭科技 | `ad_tech_chi_rocket_m8`，(7, @1941) |
| 机体 | `ad_chi_p47d23ra_mr_equipment`（多用途，R-2800-59 必需） |
| 机身 | `ad_chi_frame_config_p47d23ra_mr_equipment` |
| 挂载 | 12.7mm×4（机身+机翼两槽=8 挺）、500 磅×1、1000 磅×1/2、M8 火箭×6 |

---

## 九、替换飞机 3D 模型（2026-12-13 全过程记录）

**症状/需求**：想把某架飞机的**机场模型**换成别的样子（不是科技图标，是天上飞的那个 3D 模型）。

### 9.1 模型系统的四层，缺一层就不生效

```
① gfx/models/units/planes/*.mesh          模型本体（3D 网格，二进制，贴图按文件名内嵌引用）
② gfx/entities/*.gfx  objectTypes/pdxmesh  给网格起名 + 绑 idle 动画
③ gfx/entities/*.asset  entity             把网格包成"实体"（枪口/炸弹/坠毁粒子 + scale）
④ gfx/interface/equipmentdesigner/graphic_db/*.txt   装备 id → 模型池
```

**第 ④ 层是决定性的**。前 ③ 层都写对，不写 ④，游戏照样用黑冰 `00_plane_models.txt` 里的默认模型（`light_plane_entity` / `medium_plane_entity` …），表现就是"改了没反应"。

### 9.2 第 ④ 层的语法（照黑冰）

```chi
default = {
	<装备 id 或机体 archetype> = {
		pool = {
			weight = 1
			models = { <entity 名> }
		}
	}
}
```

- 黑冰的 `00_plane_models.txt` 是**按 archetype** 写的（`fighter_equipment`、`CAS_equipment`…），
  它的 `commonwealth_plane_models.txt` / `ENG_plane_models.txt` 里有**按具体装备 id** 写的覆盖条目（如
  `gladiator_fighter_equipment_1 = { ... }`），外层的 `AST = { }` / `ENG = { }` 是**国家 tag 分块**。
- 两种 key 都合法：写 archetype = 同类全换；写装备 id = 精确到单架（**推荐**，影响面最小）。

> ⚠️ **必须写在 `<TAG> = { }` 国家块里，不要写 `default = { }`**（2026-12-13 踩到）
> 原版 `gfx/interface/equipmentdesigner/graphic_db/00_plane_icons.txt` 里已经有
> `CHI = { small_plane_airframe = { pool = { models = { CHI_light_plane_entity } } } }`，
> **国家块的优先级高于 default**，所以写在 `default` 里的模型映射会被原版 CHI 块盖掉 ——
> 表现就是「代码全对、日志无报错、飞机还是原来的模型」。
> 正确写法（照黑冰 `commonwealth_plane_models.txt` 的 `AST = { gladiator_fighter_equipment_1 = {...} }`）：
>
> ```chi
> CHI = {
> 	ad_chi_hawk3_mr_equipment = { pool = { weight = 5 models = { ad_chi_biplane_entity } } }
> }
> ```

### 9.2.1 设计器里的「(609)」是什么

`equipmentdesignerview.gui` 的模型条目模板（`equipment_designer_3d_model_entry`）里，
名字下面那个数字绑定的是 **`priority`** —— 但引擎填进去的是**该模型对应装备的拥有数量**，
配合「默认模型」勾选框（`USE_DEFAULT_MODEL_IN_EQUIPMENT_DESIGNER`，
提示语是 *"Dynamically use most suitable model option"* / *"Use model of most common equipment"*）用来挑"最常见的那个"。

- **不是权重**。权重是 `graphic_db` 里 `pool = { weight = N }`（黑冰一般 1~5）。
- 例：`霍克III多用途战斗机 (609)` = 你手上有 609 架霍克III；`多用途战斗机 (1)` = 1 架。
- 所以想让新模型成为默认显示，除了写对池子，**还要新开一局**（已有设计的模型在开局时就绑定了，
  读旧档不会重算）。


### 9.3 现成模型包怎么用

工坊 `2995147644`（APM generic plane models）只做了「默认池替换」：

| 内容 | 说明 |
|---|---|
| 16 个 entity | `light_plane_0~6_entity`、`medium_plane_0~5_entity`、`heavy_plane_0~1_entity`、`jet_plane_1_entity` |
| 它的 graphic_db key | **`small_plane_airframe` / `medium_plane_airframe`**（原版命名） |

⚠️ **黑冰用的是自己的机体名**（`fighter_equipment` 等），和原版 `small_plane_airframe` 对不上 →
**这个包直接装上去，黑冰的飞机不会用它**，必须自己写第 ④ 层映射。

各模型对应机型（挑模型时按"像不像"选）：

| entity | 网格 | 原型 |
|---|---|---|
| **`light_plane_2_entity`** | `generic_plane_fighter_hawkerhart_mesh` | **Hawker Hart 双翼机**（唯一双翼） |
| `light_plane_1_entity` | `generic_plane_light_plz_p11_mesh` | PZL P.11 |
| `light_plane_3_entity` | `generic_plane_light_plz_p23_mesh` | PZL P.23 |
| `light_plane_4_entity` | `generic_plane_light_fokker_d_xxi_mesh` | Fokker D.XXI |
| `light_plane_5_entity` | `generic_MEX_light_plane_spartan_8w_zeus_mesh` | Spartan 8W Zeus |
| `light_plane_6_entity` | `generic_plane_light_plz_p50_mesh` | PZL P.50 |
| `medium_plane_2_entity` | `generic_FRA_plane_medium_mesh` | 法国中型机 |
| `medium_plane_5_entity` | `generic_plane_medium_fokker_tv_mesh` | Fokker T.V |
| `heavy_plane_1_entity` | `generic_GER_plane_heavy_mesh` | 德国重型机 |

### 9.4 本模组的落地方案（已实施）

**① 模型文件内嵌，不依赖外部模组**

```
gfx/models/units/planes/generic_plane_fighter_hawkerhart.mesh         86 KB
                               ..._diffuse.dds                       787 KB
                               RAJ_..._normal.dds                     44 KB
                               RAJ_..._specular.dds                   33 KB
```

> ⚠️ **文件名不能改**：`.mesh` 内部按文件名找贴图，重命名网格/贴图会变白模。

**② `gfx/entities/zz_CHI_plane_models.gfx`**

```chi
objectTypes = {
	pdxmesh = {
		name = "ad_chi_biplane_mesh"
		file = "gfx/models/units/planes/generic_plane_fighter_hawkerhart.mesh"
		animation = { id = "idle" type = "fighter_default_idle_animation" }
	}
}
```

**③ `gfx/entities/zz_CHI_plane_models.asset`**（实体名 `ad_chi_biplane_entity`）

必须带全 5 个 state，缺了会「不开火 / 不投弹 / 不爆炸」：

| state | 作用 |
|---|---|
| `fire` | 枪口粒子（`node = "gun1"` / `"gun2"`） |
| `bomb` | 投弹粒子 |
| `idle` | 引擎怠速音 |
| `crash` | 坠毁爆炸粒子（`node = "root"`） |
| `explode` | 完全爆炸 |

外加 `scale`：Hawker Hart 原包是 `0.144`，模型偏大就往下调（如 0.12），偏小往上调。

**④ `gfx/interface/equipmentdesigner/graphic_db/zz_CHI_air_models.txt`**

```chi
CHI = {
	ad_chi_cr_32_fighter_equipment      = { pool = { weight = 5 models = { ad_chi_biplane_entity } } }
	ad_chi_vought_o2u_export_equipment  = { pool = { weight = 5 models = { ad_chi_biplane_entity } } }
	ad_chi_hawk3_mr_equipment           = { pool = { weight = 5 models = { ad_chi_biplane_entity } } }
	ad_chi_gladiator_fighter_equipment  = { pool = { weight = 5 models = { ad_chi_biplane_entity } } }
	ad_chi_hs123_cas_equipment          = { pool = { weight = 5 models = { ad_chi_biplane_entity } } }
}
```

（实际文件是展开的多行写法，便于加注释。）

当前共用双翼机模型的五架：**菲亚特 C.R.32、沃特 O2U-1D、霍克III、角斗士 Mk.I、亨舍尔 Hs 123**（全部是历史上的双翼机）。

### 9.5 坑

| 坑 | 表现 | 对策 |
|---|---|---|
| 漏写第 ④ 层 | 完全没变化，日志也无报错 | graphic_db 映射必须写 |
| 写成 `default = { }` | 也不生效（被原版 `CHI = {}` 块盖掉） | 一定写进 `<TAG> = { }` 国家块 |
| 读旧存档验证 | 还是老模型 | 模型绑定在开局，**必须新开一局** |
| **entity 名和别的模组撞** | 模型错乱/闪退 | 自定义实体统一加 `ad_chi_` 前缀，**不要**直接复用 `light_plane_2_entity` |
| `.mesh` 或贴图改名 | 飞机变白模/花图 | 文件名一律保持原样 |
| 缺 `state` | 能看但不开火/不爆炸 | 抄全 5 个 state |
| 忘了 `animation` | 模型静止不动 | pdxmesh 里 `animation = { id = "idle" type = "fighter_default_idle_animation" }`（轰炸机用 `bomber_default_idle_animation`） |
| 只改 graphic_db 不重开游戏 | 没变化 | 模型相关改动**必须重启游戏**（与 scripted GUI 不同） |

### 9.6 验证

1. 新开一局 → 设计器 → 中国 → 对应机体 → 看模型预览；机场上生成的中队也会一起变。
2. 没变就看 `error.log`：

| 报错 | 原因 |
|---|---|
| `Unknown entity "xxx_entity"` | `.asset` 没加载（路径/括号/文件名） |
| `Unknown pdxmesh` | `.gfx` 里的 pdxmesh 名与 `.asset` 的 `pdxmesh =` 不一致 |
| `Failed to find texture` | 贴图没跟着拷，或改了名 |
| 无报错但没变 | graphic_db 的 key 和 `CHI_airframes.txt` 里的装备 id 不完全一致 |
