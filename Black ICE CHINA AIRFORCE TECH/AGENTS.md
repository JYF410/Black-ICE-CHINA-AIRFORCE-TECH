# Black ICE CHINA AIRFORCE TECH — AI 工作规范

## GUI（interface/countrytechtreeview.gui）维护铁律

飞机 mod 的 `countrytechtreeview.gui` **必须**按「共享全量文件」方式生成，**不要**在飞机旧文件上原地改：

1. **底本 = 最新坦克 mod 的 gui（逐字不改）**
   `D:\Steam\steamapps\workshop\content\394360\3463196432\interface\countrytechtreeview.gui`
   （= 黑冰 1851181613 + 飞机设计器 3808452657 + 中系坦克）

2. **追加飞机专属 4 块**（从飞机旧文件整块提取）：
   `chinaair_folder` / `chinaair_folder_tab` / `techtree_chinaair_folder_item` / `techtree_chinaair_folder_small_item`

3. **不要搬**：`chi_year_col` / `chi_year1..12`（旧版坦克年份列，已被 `china_tank_year_l/r_*` 取代）。

4. **每次校验**：`trm_armour_chi_folder` 与坦克逐字一致、括号配平、坦克格 64 个、空军格 28 个（25 架飞机 + 起始科技 `tech_chi_aircraft` + 3 个配件科技）、`chinaair_folder` 存在、无 `chi_year_col`、UTF-8 无 BOM / LF。

## 发布

- **工作区 `Black ICE CHINA AIRFORCE TECH` = 最终源**；改完由用户手动覆盖到 `3846728804`。
- 坦克 mod（`3463196432`）只含黑冰 + AD + 坦克，永远不含空军内容。

详细规范见 `_DSH/GUI维护规范.md`。
