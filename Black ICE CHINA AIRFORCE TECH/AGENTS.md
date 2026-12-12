# Black ICE CHINA AIRFORCE TECH — AI 工作规范

## 飞机科技制作铁律

**新增或重写任何飞机科技，一律按 `_DSH/飞机科技制作SOP.md` 的 10 步执行**，不得即兴发挥。要点：

1. 配件（发动机 / 枪炮 / 炸弹 / 火箭 / 机身构型）**必须独立建在本模组**，参数可照抄 BIAD；
2. 飞机科技图标**左边相邻一格（x-2、同年份行）必须是它的专属发动机科技**；
3. 挂载与武器科技图标放在科技树**最左边**（枪炮 x=1~3、炸弹 x=6、火箭 x=9）；
4. 每个科技都必须同时具备：科技块 + 研究数组 6 行 + gridbox + `GFX_<id>_medium` 图标 + 本地化；
5. 数组坐标严格用 `tech_x = 327 + 70×列`、`tech_y = 165 + 70×年份索引`；
6. 改完整列布局后，**必须把所有受影响科技的数组坐标一起重算**。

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
