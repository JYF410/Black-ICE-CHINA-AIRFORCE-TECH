# GUI 维护规范（countrytechtreeview.gui）

> 定于 2026-12-08。以后飞机 mod 每次更新 `interface/countrytechtreeview.gui` 都按本规范执行，不要再在飞机自己的旧文件上原地改。

## 一、核心原则：以最新坦克 mod 的 gui 为底本 + 追加飞机专属元素

### 1. 底本（逐字不改）

```
D:\Steam\steamapps\workshop\content\394360\3463196432\interface\countrytechtreeview.gui
```

这一份 = **黑冰 1851181613 + 飞机设计器 3808452657 + 中系坦克**（当前 28341 行 / 711502 B，UTF-8 无 BOM / LF）。

坦克 mod 自己不包含任何空军内容，保持独立。更新飞机 gui 时，**把这一份整文件复制过来当底本**，不要修改它。

### 2. 追加飞机专属 4 块（整块提取自飞机旧文件）

| 块 | 说明 | 当前行数 |
|---|---|---|
| `chinaair_folder` | 空军科技树容器（含年份、列名、全部 71 个 `<科技>_tree` 格子） | 1098 |
| `chinaair_folder_tab` | 空军文件夹页签按钮（`folder_tabs` 内，x=880） | 7 |
| `techtree_chinaair_folder_item` | 大图标条目模板 | 58 |
| `techtree_chinaair_folder_small_item` | 小图标条目模板 | 46 |

### 3. 绝对不要搬的

- `chi_year_col` + `chi_year1..12`：这是**旧版坦克年份列**，已被坦克新版 `china_tank_year_l_*` / `china_tank_year_r_*` 取代。搬过来会和新版重复/错位。

### 4. 插入位置

- `chinaair_folder`：`countrytechtreeview` 下，与其它 folder 同级（`usair_folder` 之后、`folder_tabs` 之前都可以，功能等价）。
- `chinaair_folder_tab`：`folder_tabs` 容器内（`usair_folder_tab` 或 `trm_armour_chi_folder_tab` 之后均可，位置由 `x=880 y=0` 决定）。
- 两个 item 模板：与坦克的 `techtree_trm_armour_chi_folder_item` / `_small_item` 同级。

## 二、每次改完必做的校验

| 校验项 | 期望值 |
|---|---|
| `trm_armour_chi_folder` 与 `3463196432` 逐字一致 | 是（620 行） |
| 括号配平 `{` / `}` | 相等（当前 8975 / 8975） |
| 坦克科技格 `tech_trm_*_chi_tree` | 64 个 |
| 空军科技格 | 71 个（27 个 `ad_chi_tech_*_tree` + 43 个 `ad_tech_chi_*_tree` + 1 个 `tech_chi_aircraft_tree`） |
| `chinaair_folder` 存在 | 是（容器 1098 行） |
| `chi_year_col` / `chi_year1..12` | 不存在 |
| 编码 | UTF-8 无 BOM、LF 换行 |

参考现状：重建后 **29550 行 / 742660 B**（坦克 gui 底本 28341 行 / 711502 B）。

## 三、工作区与发布

- **工作区 `Black ICE CHINA AIRFORCE TECH` = 最终源**。改完由用户手动覆盖到 `3846728804`。
- 坦克 mod（`3463196432` / 工作区 `中系坦克科技树`）永远不含空军内容，保持独立。

## 四、为什么这么做（背景）

HOI4 对同名 `.gui` 是**整文件覆盖、后加载者全赢、不合并**。

- 坦克 mod = 黑冰 + AD + 坦克（独立）；
- 飞机 mod = 黑冰 + AD + 坦克 + 空军（共享全量文件）。

两个一起启用时，后加载的飞机文件里也带着坦克内容，所以坦克树不会消失；单独启用任一 mod 也都完整。

## 五、参考

- 会话「黑冰科技树GUI更新」（坦克工作区 `中系坦克科技树`）turn 6 / 7 / 8；
- `_DSH/科研UI雷区与经验.md`；
- `_DSH/发布与更新流程.md`。
