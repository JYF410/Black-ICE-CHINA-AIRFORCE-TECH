# 新增一架飞机 / WIP 占位 —— 必填 ID 清单

> 本文件由 2026-12-10 的排查整理。新增任何一架飞机，照着做就不会出现
> 「缺机体 / 缺 gridbox / 气泡错位 / 加载报 unknown equipment」。

---

## 一、必须准备的 10 个 ID

| # | ID | 写到哪个文件 | 说明 |
|---|---|---|---|
| 1 | `<tech>` 科技 id | `common/technologies/CHI_air.txt` | 科技块本体 |
| 2 | `<airframe>` 机体 id | `common/units/equipment/CHI_airframes.txt` | 飞机本体（属性 / 插槽 / 挂件） |
| 3 | `<frame_config>` 机身配置 id | `common/units/equipment/modules/ad_air_modules_CHI_frame_config.txt` | 设计器里的「机身」模块 |
| 4 | `<engine>` 引擎模块 id | `ad_air_modules_CHI_engine.txt` 或复用 BIAD | 引擎槽必需，否则造不出来 |
| 5 | `<weapon>` 武器模块 id | `ad_air_modules_CHI_weapons.txt` 或复用 BIAD | 武器槽 |
| 6 | `GFX_<tech>_medium` | `interface/ad_chi_air_technology.gfx` + 对应 dds | 科技树图标 |
| 7 | `<tech>_tree` gridbox | `interface/countrytechtreeview.gui`（`chinaair_folder` 容器内） | 缺了报 `Found no grid box` |
| 8 | 研究数组条目 | `history/units/ad_research_array_CHI.txt` | 6 行，见下 |
| 9 | **`GFX_EMI_<module>`** | `interface/ad_chi_air_technology.gfx`（机身配置）/ `interface/ad_chi_equipment_icons.gfx`（引擎、武器） | **模块在设计器里的图标**；漏了对应插槽显示空白/问号 |
| 10 | **本地化三件套 + 模块名** | `localisation/simp_chinese/chi_air_l_simp_chinese.yml` | 漏了设计器里直接显示原始 id |

### 第 9 项：机身 / 模块设计器图标（`GFX_EMI_`）

设计器里每个**模块**的图标精灵名固定为 `GFX_EMI_<module_id>`（EMI = Equipment Module Icon），
不是 `GFX_<id>`。按类别分两个 gfx 文件放：

| 类别 | 文件 | 精灵名 |
|---|---|---|
| **机身配置**（frame_config） | `interface/ad_chi_air_technology.gfx` | `GFX_EMI_ad_chi_frame_config_<x>` |
| **引擎 / 机炮 / 机枪** | `interface/ad_chi_equipment_icons.gfx` | `GFX_EMI_ad_chi_engine_<x>` / `GFX_EMI_ad_chi_mg_<x>` 等 |

现成写法（机身配置，`ad_chi_air_technology.gfx`）：

```text
spriteTypes = {
	#霍克III多用途战斗机机身
	spriteType = {
		name = "GFX_EMI_ad_chi_frame_config_hawk3_mr_equipment"
		textureFile = "gfx/interface/equipmentdesigner/planes/modules/frame_config/CHI/ad_frame_config_MR.png"
	}
}
```

> `ad_chi_equipment_icons.gfx` 里每类配件通常**成对注册**：`GFX_<配件科技>_medium`（科技树图标）
> 和 `GFX_EMI_<module>`（设计器图标），指向同一张 png。

- 现成可复用的图：`gfx/interface/equipmentdesigner/planes/modules/frame_config/CHI/`
  下的 `ad_frame_config_LF.png`（轻型战斗机）、`_CAS.png`（近距支援）、`_IT.png`（截击）、`_MR.png`（多用途）
- **机体本体的图**（设计器蓝图卡 / 部队列表）走机体 `picture = <airframe>` →
  需要 `GFX_<airframe>`，注册在 `interface/ad_chi_air_technology.gfx`；
  想用专属立绘就放自己的 dds，例如 `gfx/interface/technologies/air/CHI/CHI_mr_hawk3_1.dds`。

### 第 10 项：本地化（三件套 + 模块名 + 科技名）

```yaml
 <airframe>:0 "<装备名>"
 <airframe>_short:0 "<短名>"
 <airframe>_desc:0 "<简介>"
 <frame_config>:0 "<机身构型名>"        # 机身模块显示名
 <tech>:0 "<科技名>"
 <tech>_desc:0 "<科技简介>"
```

> ⚠️ **本地化引号陷阱**：简介里出现英文双引号 `"` 会**截断字符串**
> （例：`...的"献机祝寿"运动...` 一行出现 4 个 `"`，key 直接解析失败）。
> 内层引号一律用中文全角 `“”`。
>
> ✅ 本地化文件必须是 **UTF-8 带 BOM**、LF 换行（与 gui 相反，别删 BOM）。
> ✅ 同一个 key 不能在一个文件里定义两次（重复 key 会报 duplicate，后者生效）。


### 数组条目模板

```text
set_variable = { global.tech_x@<tech> = <像素X> }
set_variable = { global.tech_y@<tech> = <像素Y> }
set_variable = { global.tech_cost@<tech> = <整数，如 105> }
set_variable = { global.tech_date@<tech> = <解锁年份，如 1935> }
set_variable = { global.tech_small@<tech> = 0 }
if = { limit = { NOT = { is_in_array = { global.chinaair_folder = token:<tech> } } } add_to_array = { global.chinaair_folder = token:<tech> } }
```

**坐标公式（务必与科技块的 `folder.position` 完全一致）**

```
像素X = 327 + 70 × folder_x
像素Y = 165 + 70 × folder_y      （folder_y 用 @1935=2、@1936=4 这类变量值）
```

> ⚠️ 2026-12-10 排查发现：本模组多数 WIP 科技的 `folder.position` 与数组里的
> `tech_x` **不一致**（例如 hawk3 写在 folder x=11，数组却是 1167 = x12）。
> 不一致会让「气泡 / 天数 / 箭头」相对图标整体偏移 70px。新增飞机时务必用上面公式重算。

**`tech_unlocks` 不需要手写**：BIAD 自己也从不赋值、只读取，它由引擎按科技的
`enable_equipments` 自动提供。所以机体 id **必须真的写进 `enable_equipments`**，
否则这个自动数组为空（表现为小方块气泡、无 MIO 槽）。

---

## 二、必须成立的 5 条交叉引用

| # | 检查 | 不成立会怎样 |
|---|---|---|
| 1 | 机体的 `archetype` 在 BIAD 存在 | 机体不显示 / 报错 |
| 2 | 机体的 `picture` 对应 sprite 存在 | 设计器里图片空白（D.510C 就栽在这） |
| 3 | 机体的 `parent`（若写）存在 | 报错 |
| 4 | 每个 `allowed_module_categories` 里的类别都有模块；`required = yes` 的槽至少有一个「科技会解锁」的模块 | 飞机造不出来 |
| 5 | `<frame_config>` 的 `category` == 机体 `ad_airforce_frame_config.allowed_module_categories` 里的值 | 机身槽选不了，设计失败 |

---

## 三、WIP 阶段的三种做法

**A. 完全不出现在科技树**（最省事）
- 不写进 `global.chinaair_folder` 数组
- 不建 gridbox
- 科技块里 `enable_*` 全部注释

**B. 可见但点不动**
```text
allow = { always = no }
```
数组照写（否则不显示）。
⚠️ `always = no` **挡不住加载期 id 校验**：`enable_equipments` 里写了不存在的 id，
照样在 error.log 报 unknown equipment。

**C. 半成品占位（推荐）**
```text
ad_chi_tech_wip_xxx = {
    allow = { always = no }
    # enable_equipments = { ad_chi_xxx_equipment }
    # enable_equipment_modules = { ad_chi_frame_config_xxx }
    ...
}
```
机体 / 模块 / 机身配置写齐后，再取消注释并把 `allow` 改成
`if = { limit = { original_tag = CHI } }`。

---

## 四、新增（非 WIP）飞机的替换顺序

以霍克III 为例，共 10 处：

```
① CHI_air.txt                          ad_chi_tech_hawk3
② CHI_airframes.txt                    ad_chi_hawk3_mr_equipment      （picture = 自己的机体图）
③ ad_air_modules_CHI_frame_config.txt  ad_chi_frame_config_hawk3_mr_equipment
④ 引擎模块（可复用）                    ad_engine_usa_r1690_1x
⑤ 武器模块（可复用）                    ad_mg_m1919_1x / ad_mg_m2_1x
⑥ ad_chi_air_technology.gfx           GFX_ad_chi_tech_hawk3_medium
                                       + GFX_ad_chi_hawk3_mr_equipment（机体图，机体 picture 引用它）
⑦ countrytechtreeview.gui              ad_chi_tech_hawk3_tree
⑧ ad_research_array_CHI.txt            6 行数组条目（用上面公式算坐标）
⑨ ad_chi_air_technology.gfx            GFX_EMI_ad_chi_frame_config_hawk3_mr_equipment（机身配置 EMI）
⑩ chi_air_l_simp_chinese.yml           机体 名称/短名/简介 + 机身模块名 + 科技名/简介
```

另外两处是在既有条目里小改：
- 科技块里的 `path leads_to_tech`（后继科技）
- 后继/前驱的 `tech_dependents@` 数组行

---

## 五、加完后的自检

把 `NEWTECH` / `NEWFRAME` / `NEWCONF` 换成实际 id：

```powershell
$m='C:\Users\JYF\Documents\Paradox Interactive\Hearts of Iron IV\mod\Black ICE CHINA AIRFORCE TECH'
$ids=@('NEWTECH','NEWFRAME','NEWCONF','GFX_NEWTECH_medium','NEWTECH_tree')
foreach($i in $ids){
  $n=(Get-ChildItem -Recurse -File $m -Include *.txt,*.gfx,*.gui | Select-String -SimpleMatch $i | Measure-Object).Count
  "{0,-34} {1} 处" -f $i,$n
}
```

判定标准：
- `<tech>` / `<airframe>` / `<frame_config>`：各 ≥ 2 处（定义 + 引用）
- `GFX_<tech>_medium` / `<tech>_tree` / `GFX_EMI_<frame_config>`：各 ≥ 1 处
- 本地化里 `<airframe>`、`<frame_config>`、`<tech>` 三个 key 都要有

任何一项为 0，就是漏了对应的文件。

### 本地化自检（引号 / 重复 key / BOM）

```powershell
$m='C:\Users\JYF\Documents\Paradox Interactive\Hearts of Iron IV\mod\Black ICE CHINA AIRFORCE TECH'
$f="$m\localisation\simp_chinese\chi_air_l_simp_chinese.yml"
# 1) 找出引号数不等于 2 的 key 行（>2 说明简介里有英文双引号，会截断）
$i=0
Get-Content $f -Encoding UTF8 | ForEach-Object {
  $i++
  if($_ -match '^\s*[A-Za-z0-9_.]+:\d*\s*"'){
    $q=($_ -split '"').Count - 1
    if($q -ne 2){ "quote-bad line ${i} (quotes=$q): $($_.Substring(0,[Math]::Min(60,$_.Length)))" }
  }
}
# 2) 找出重复 key
Get-Content $f -Encoding UTF8 | ForEach-Object { if($_ -match '^\s*([A-Za-z0-9_.]+):\d*\s*"'){ $Matches[1] } } | Group-Object | Where-Object Count -gt 1 | ForEach-Object { "duplicate key: $($_.Name) x$($_.Count)" }
```

两项都必须输出为空。

### 括号配平自检

```powershell
$m='C:\Users\JYF\Documents\Paradox Interactive\Hearts of Iron IV\mod\Black ICE CHINA AIRFORCE TECH'
foreach($f in @('common\units\equipment\CHI_airframes.txt','common\technologies\CHI_air.txt','common\units\equipment\modules\ad_air_modules_CHI_frame_config.txt')){
  $t=Get-Content "$m\$f" -Raw
  "{0,-60} {1}" -f $f, (([regex]::Matches($t,'\{')).Count - ([regex]::Matches($t,'\}')).Count)
}
```
差值必须为 0。

---

## 六、已实现飞机登记表

| 科技 | 机体 | 机身配置 | 引擎 | `GFX_EMI_` 机身图标 | 本地化 | 状态 |
|---|---|---|---|---|---|---|
| `tech_chi_aircraft` | `ad_chi_cr_32_fighter_equipment` | `ad_chi_frame_config_CR32_fighter_equipment` | `ad_engine_ita_fiat_a30_1x` | ✅ | ✅ | ✅ 完整 |
| `tech_chi_aircraft` | `ad_chi_vought_o2u_export_equipment` | `ad_chi_frame_config_vought_o2u_export_equipment` | `ad_engine_usa_r1690_1x` | ✅ | ✅ | ✅ 完整 |
| `ad_chi_tech_D510C` | `ad_chi_D510C_fighter_equipment` | `ad_chi_frame_config_D510C_fighter_equipment` | `ad_chi_engine_12Xbrs` | ✅ | ✅ | ✅ 完整 |
| `ad_chi_tech_gladiator` | `ad_chi_gladiator_fighter_equipment` | `ad_chi_frame_config_gladiator_fighter_equipment` | `ad_chi_engine_mercury_IX` | ✅ | ✅ | ✅ 完整 |
| `ad_chi_tech_hawk3` | `ad_chi_hawk3_mr_equipment` | `ad_chi_frame_config_hawk3_mr_equipment` | `ad_engine_usa_r1690_1x` | ✅ | ✅ | ✅ 完整（2026-12-10） |

> 2026-12-10 补记：霍克III 第一版只做了数据链，漏了「`GFX_EMI_` 机身模块图标 + 本地化 + 专属机体图」
> 这三层显示层，由用户自行补齐。新增飞机时务必按上面 10 项一次做全。
