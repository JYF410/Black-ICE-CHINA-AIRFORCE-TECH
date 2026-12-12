# Black ICE CHINA AIRFORCE TECH — AI 工作规范

## 飞机科技制作铁律

**新增或重写任何飞机科技，一律按 `_DSH/飞机科技制作SOP.md` 的 10 步执行**，不得即兴发挥。要点：

1. 配件（发动机 / 枪炮 / 炸弹 / 火箭 / 机身构型）**必须独立建在本模组**，参数可照抄 BIAD；
2. 飞机科技图标**左边相邻一格（x-2、同年份行）必须是它的专属发动机科技**；
3. 挂载与武器科技图标放在科技树**最左边**（枪炮 x=1~3、炸弹 x=6、火箭 x=9）；
4. 每个科技都必须同时具备：科技块 + 研究数组 6 行 + gridbox + `GFX_<id>_medium` 图标 + 本地化；
5. 数组坐标严格用 `tech_x = 327 + 70×列`、`tech_y = 165 + 70×年份索引`；
6. 改完整列布局后，**必须把所有受影响科技的数组坐标一起重算**。

## 🔴 覆盖层定位铁律（新增/修改任何科技图标时立即生效，不必等用户提醒）

**只要本次操作涉及「新增或修改任一科技图标/科技格子」，必须先读
`_DSH/覆盖层定位-反思与新增科技清单.md`，并按以下顺序执行，不得跳步：**

0. **若是用户自己改完让你接手（或你不确定改了哪些），先跑漂移检查**：
   `python _DSH/check_overlay_drift.py`
   - 它会对比 `_DSH/_overlay_baseline.json`，报出：科技增删、`tech_x/y/small` 变化、
     gridbox 增删与 x 偏离、锚点缺失/过期、图标与本地化缺失；
   - 输出末行直接给结论：**需要启动 SOP** / 只缺资源 / 无需处理；
   - 改完确认无误后，用 `--update` 把当前状态存成新基线（**只有确认对齐后才更新基线**）；
1. **三类判定**：发动机（id 含 `_engine_`）/ 其它配件小格（`tech_small = 1`）/ 飞机大卡（`tech_small = 0`）；
2. **gridbox 的 `position.x` 必须对**：飞机 **182**、配件 **190**（差 8px，写错必偏）；
3. **跑锚点脚本**（自动写入 `tech_ax / tech_ay / tech_py / tech_engine`，幂等）：
   `python _DSH/gen_overlay_anchors.py`
   新增科技后**必跑**；只改坐标/尺寸也可跑；先 `--check` 只检查不写入；
4. **天数 / 箭头不用配**：走 `days_click_enabled` 的三段分支（`if 发动机 → else_if 小格 → else 大卡`）；
   **特殊工程解锁的科技**（科技块里 `is_special_project_tech = yes`，如 30mm 阿登机炮）由生成器自动写
   `global.tech_no_research_ui@<科技> = 1`，脚本 GUI 的 `days_visible` / `add_to_queue_visible` 会隐藏它的
   天数气泡和加队列箭头——新增这类科技时**不用手动改 GUI**，跑生成器即可；
5. **校验**：锚点四组各 71 条（数量随科技数变化）、`tech_engine` 里发动机条数正确、
   gui 三个文件括号为 0、`folder.position` 换算等于数组 `tech_x/tech_y`（注意 `y` 可能是字面量）；
6. **提示用户新开一局**：数组改动只有开局加载，scripted GUI 部分不用重启。

排查口诀：**统一偏几像素 → 先看 gridbox 的 x；全跑到左上角 → types 又被写成临时变量/0；
越靠右下偏越多 → 坐标里混进了绝对 `tech_x`；只有某个科技偏 → 查它自己的 gridbox 和数组坐标。**

固定数值（实测对齐，勿随意改）：

| 类别 | `ax` | `ay` | `py` | 天数 `dx/dy` | 箭头 `qx/qy` |
|---|---|---|---|---|---|
| 发动机小格 | `tech_x − 113` | `tech_y − 71` | `ay + 72` | `−108 / −2` | `−75 / −4` |
| 其它配件小格 | `tech_x − 105` | `tech_y − 71` | `ay + 72` | `−108 / −2` | `−70 / −4` |
| 飞机大卡 | `tech_x − 180` | `tech_y − 80` | `ay + 84` | `−180 / +4` | `−8 / 0` |


## GUI（interface/countrytechtreeview.gui）维护铁律

飞机 mod 的 `countrytechtreeview.gui` **必须**按「共享全量文件」方式生成，**不要**在飞机旧文件上原地改：

1. **底本 = 最新坦克 mod 的 gui（逐字不改）**
   `D:\Steam\steamapps\workshop\content\394360\3463196432\interface\countrytechtreeview.gui`
   （= 黑冰 1851181613 + 飞机设计器 3808452657 + 中系坦克）

2. **追加飞机专属 4 块**（从飞机旧文件整块提取）：
   `chinaair_folder` / `chinaair_folder_tab` / `techtree_chinaair_folder_item` / `techtree_chinaair_folder_small_item`

3. **不要搬**：`chi_year_col` / `chi_year1..12`（旧版坦克年份列，已被 `china_tank_year_l/r_*` 取代）。

4. **每次校验**：`trm_armour_chi_folder` 与坦克逐字一致、括号配平、坦克格 64 个、空军格 71 个（当前 71 项科技全部有 `<tech>_tree` gridbox）、`chinaair_folder` 存在、无 `chi_year_col`、UTF-8 无 BOM / LF。

## 发布

- **工作区 `Black ICE CHINA AIRFORCE TECH` = 最终源**；改完由用户手动覆盖到 `3846728804`。
- 坦克 mod（`3463196432`）只含黑冰 + AD + 坦克，永远不含空军内容。

详细规范见 `_DSH/GUI维护规范.md`。
