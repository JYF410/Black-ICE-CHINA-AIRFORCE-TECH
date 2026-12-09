# 方案 C：小格「天数 / 箭头」跟随图标

## 背景

黑冰的科技条目是 scripted GUI 动态列表画的，两个按钮的坐标来自文件夹块的 `properties`：

```
add_to_queue = { x = global.tech_x@var:v   y = global.tech_y@var:v }   # 箭头
days         = { x = dx                    y = dy }                    # 天数
```

`dx/dy` 由触发器 `ui_research_time_estimate`（或我们的 `CHI_air_time_estimate`）给值，
默认按 203×84 大格写死：有解锁图标时 `tech_x-170`，否则 `tech_x-40`；箭头钉在 `tech_x/tech_y`。

72×72 小格套用同一套偏移 → 天数/箭头离开小方块。

## 实现（v1.0.2）

小格科技：`ad_tech_chi_engine_12Xbrs`、`ad_tech_chi_mg_MAC31_2x`、
`ad_tech_chi_cannon_hispano_1_1x`（数组生成时写入 `global.tech_small@<id> = 1`）。

1. **拆队列列表**（`common/scripted_guis/BI_tech_queue_china_air.txt`）
   - 新增 `tech_queue_select_list_small`，`array = add_to_queue_small`，
     `entry_container = "CHI_air_select_small"`；
   - `generate_array_click_enabled` 里三处 `add_to_temp_array = { add_to_queue = v }`
     改为：有 `tech_small` 标记 → `add_to_queue_small`，否则仍进 `add_to_queue`。

2. **小格专用条目容器**（`interface/countrytechtreeview.gui` 末尾）

```
containerWindowType = {
    name = "CHI_air_select_small"
    position = { x = 0 y = 0 }
    size = { width = 100% height = 100% }
    containerWindowType = {
        name = "small_offset"
        position = { x = -60 y = 40 }      # ← 箭头整体偏移（可调）
        buttonType = { name = "add_to_queue" ... }
    }
    buttonType = { name = "days" ... }
}
```

- 箭头仍叫 `add_to_queue`，让 `properties` 继续给它 `tech_x/tech_y`，
  外面再套 `small_offset` 把它整体推到小格右下；
- 天数仍叫 `days`，坐标来自 `dx/dy`，由触发器按小格给值。

3. **触发器**（`common/scripted_triggers/zz_CHI_air_triggers.txt`）

```
if = { limit = { has_variable = global.tech_small@var:v }
    dx = tech_x - 55    dy = tech_y + 44      # ← 小格天数（可调）
}
else = { 原黑冰逻辑（大格不动） }
```

4. **数组**（`history/units/ad_research_array_CHI.txt`）
   按 `CHI_air.txt` 的 `folder position` 重新生成：28 项，
   含 `tech_x/tech_y/cost/date/dependents` 与 3 个 `tech_small` 标记。

## 调参位置

| 想调什么 | 改哪里 | 当前值 |
|---|---|---|
| 小格箭头水平位置 | gui `small_offset` 的 `position.x` | -60 |
| 小格箭头垂直位置 | gui `small_offset` 的 `position.y` | +40 |
| 小格天数水平位置 | 触发器 `dx` 的 `add` | -55 |
| 小格天数垂直位置 | 触发器 `dy` 的 `add` | +44 |

改完直接进游戏看，不需要重新生成其它文件。
