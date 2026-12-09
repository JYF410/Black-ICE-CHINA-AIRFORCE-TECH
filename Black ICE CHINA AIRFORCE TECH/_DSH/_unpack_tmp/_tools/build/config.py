# -*- coding: utf-8 -*-
"""中系飞机科技树 —— 构建配置（单一事实来源）

所有"会变的常量"集中在这里：模组路径、父模组路径、文件夹名、国家标志、
科技网格的像素映射、年份布局。改 folder 名或换机器时只改这个文件。
"""

# ---------------------------------------------------------------- 路径
MOD = r"D:\Steam\steamapps\workshop\content\394360\中系飞机科技树"

# 父模组（按加载顺序：黑冰本体 -> BIAD -> 中国坦克科技）
BI = r"D:\Steam\steamapps\workshop\content\394360\1851181613"
BIAD = r"D:\Steam\steamapps\workshop\content\394360\3808452657"
TANK = r"D:\Steam\steamapps\workshop\content\394360\3463196432"

# 安装用：ASCII 目录联接（游戏对含中文的 mod path 兼容性不佳）
MOD_LINK = r"D:\Steam\steamapps\workshop\content\394360\chi_air_tech"
MOD_FILE_NAME = "blackice_chi_air_tech.mod"

# ---------------------------------------------------------------- 标识
FOLDER = "chinaair_folder"          # 科技文件夹 / GUI 容器名
FLAG = "CHI_air"                    # 国家标志：拥有该标志即显示本科技页
ARRAY_FLAG = "CHI_air_arrays_done"  # 研究数组只注册一次的全局标志
ARRAY_EFFECT = "CHI_air_build_research_arrays"
LOG_MARKER = "CHI_AIR_TREE"

# 哪些国家算"中系"
CHINESE_TAGS = ("CHI", "PRC")

# ---------------------------------------------------------------- 布局
# 生成文件对照表（每个常量最终落到哪个 mod 文件、哪个元素）：
#   CHI_air.txt = common/technologies/CHI_air.txt
#                  └ 每个科技的 folder.position（图标在网格里的格子位置）
#   gui          = interface/countrytechtreeview.gui
#                  └ chinaair_folder 容器 / <tech>_tree 网格 / 年份文本 / 列标题 / 条目模板
#   arrays       = common/scripted_effects/zz_CHI_air_research_arrays.txt
#                  └ set_variable global.tech_x@<tech> / tech_y@<tech>（箭头·天数·气泡的锚点）
#   triggers     = common/scripted_triggers/zz_CHI_air_triggers.txt
#                  └ CHI_air_time_estimate 里的 dx/dy（研究天数位置）
#   gfx          = interface/chi_air_technology.gfx
#                  └ spriteType（页签贴图 / 科技图标注册）

# 科技网格：1 格 = 70px；每年 2 行（与 BIAD 国家空军树一致）
SLOT = 70
#   -> gui：每个 gridboxtype 的 slotsize { width height }
#   -> arrays：tech_x = PIXEL_ORIGIN_X + 列x * SLOT（70px/格换算）
YEAR_BASE = 1935
#   -> CHI_air.txt：folder.position.y = (year - YEAR_BASE) * YEAR_STEP + ...
#   -> gui：年份文本 china_air_year_{year} 的起算年份
YEAR_STEP = 2      # 每年占几格（1 格 = 70px）
#   -> CHI_air.txt：folder.position.y 每年累加的格数
#   -> gui：年份文本 china_air_year_{year} 的 y 每年累加 YEAR_STEP*SLOT
DY_STEP = 1        # 同一年第二架往下错开几格（1 格 = 70px）
#   -> CHI_air.txt：同一年第二架 folder.position.y 的额外错开格数
YEAR_LABEL_X = 5  # 年份列（1935~1945）的横向位置
#   -> gui：年份文本 china_air_year_{year} 的 position.x
YEAR_LABEL_Y = 140   # 年份列第一行（1935）的纵向起点
#   -> gui：年份文本 china_air_year_1935 的 position.y（其余年份自动累加）
YEAR_LABEL_RIGHT = True   # 是否在最右边也加一列年份（True/False）
#   -> gui：是否生成右侧年份文本 china_air_year_r_{year}
YEAR_LABEL_X_RIGHT = 5000 # 右侧年份列的横向位置
#   -> gui：右侧年份文本 china_air_year_r_{year} 的 position.x
COL_HEADER_X = 20   # 顶部列标题的横向偏移（正=右移）
COL_HEADER_Y = 55  # 顶部列标题的纵向位置（正=下移）
#   -> gui：列标题文本 china_air_col_{key} 的 position（x = 190+35+列x*70-120+COL_HEADER_X）

# ---- 「研究天数」位置（相对 tech_x / tech_y，可分别调大格/小格）----
DAYS_LARGE_DX = -170   # 「大图标」（203×84）：天数相对 tech_x 的横向偏移
DAYS_LARGE_DY = 4      # 「大图标」：纵向偏移
DAYS_SMALL_DX = -40    # 「小图标」（72×72）：横向偏移
DAYS_SMALL_DY = 4      # 「小图标」：纵向偏移
#   -> triggers：CHI_air_time_estimate 里的 set_temp_variable dx/dy

# ---- 箭头 / 蓝色气泡：这两个已不再由本文件控制（历史遗留，未接线）----
# 箭头(add_to_queue) 位置由引擎硬绑定 tech_x/tech_y，只能靠 PIXEL_ORIGIN_* 整体平移。
# 蓝色「研究中」气泡位置由引擎 tx/ty 决定（黑冰 00_scripted_localisation.txt 里算），
# 也只能靠 PIXEL_ORIGIN_* 平移，改下面 BUBBLE_* 无效。
ARROW_LARGE_DX = 0     # 【未接线】
ARROW_LARGE_DY = 0     # 【未接线】
ARROW_SMALL_DX = 0     # 【未接线】
ARROW_SMALL_DY = 0     # 【未接线】
BUBBLE_LARGE_DX = 101  # 【未接线】
BUBBLE_LARGE_DY = -8   # 【未接线】
BUBBLE_SMALL_DX = 36   # 【未接线】
BUBBLE_SMALL_DY = -8   # 【未接线】

LAYOUT_SHIFT_X = 10
LAYOUT_SHIFT_Y = 0
#   -> 全局平移，同时注入 GRIDBOX_* / ITEM_POS_* / PIXEL_ORIGIN_*（见下）

# ★ 只想「图标 + 天数 + 箭头 + 气泡」一起整体平移，就改这两个（正数=右/下）★
ICON_SHIFT_X = 0
ICON_SHIFT_Y = 0
#   -> 同时注入 GRIDBOX_* / ITEM_POS_* / PIXEL_ORIGIN_*，让图标与 overlay 一起动

GRIDBOX_X = 172 + LAYOUT_SHIFT_X + ICON_SHIFT_X   # 科技格子横向起点
GRIDBOX_Y = 172 + LAYOUT_SHIFT_Y + ICON_SHIFT_Y   # 科技格子纵向起点
#   -> gui：每个 gridboxtype（name = "<tech>_tree"）的 position
ITEM_POS_LARGE = (-66 + ICON_SHIFT_X, -7 + ICON_SHIFT_Y)   # 大格条目模板偏移
ITEM_POS_SMALL = (0 + ICON_SHIFT_X, 0 + ICON_SHIFT_Y)      # 小格条目模板偏移
#   -> gui：条目模板 techtree_chinaair_folder_item / _small_item 的 position

PIXEL_ORIGIN_X = 330 + LAYOUT_SHIFT_X + ICON_SHIFT_X   # 大格锚点（箭头/天数/气泡）
PIXEL_ORIGIN_Y = 165 + LAYOUT_SHIFT_Y + ICON_SHIFT_Y
PIXEL_ORIGIN_X_SMALL = 200 + LAYOUT_SHIFT_X + ICON_SHIFT_X   # 小格锚点
#   -> arrays：tech_x = PIXEL_ORIGIN_X + 列x*SLOT；tech_y = PIXEL_ORIGIN_Y + 行y*SLOT
#      （箭头/天数/气泡全部以 tech_x/tech_y 为锚点，改这里整列 overlay 一起平移）

# 科技页画布尺寸
CANVAS_W = 5200
CANVAS_H = 2500  #YEAR_STEP=4→3640px  YEAR_STEP=3→2730px  YEAR_STEP=2→1820px
#   -> gui：chinaair_folder 容器及其 techtree_stripes 的 size（页面可滚动范围）

# 列定义：名字 -> 文件夹 x 坐标（1 格 = 70px）
# 每列 x 同时影响三处：
#   1) CHI_air.txt 每个科技的 folder.position.x（图标位置）
#   2) arrays 里 tech_x = PIXEL_ORIGIN_X + x*70（箭头/天数/气泡位置）
#   3) gui 里列标题 china_air_col_{key} 的 x（= 190+35+x*70-120）
COLUMNS = {
    # 左侧配件列（发动机/枪炮/挂载）—— 已删配件，这几列目前无科技，保留以备恢复
    "engine_usa": 2,
    "engine_usa_multi": 4,
    "engine_sov": 6,
    "engine_sov_multi": 8,
    "engine_jap": 10,
    "engine_other": 14,
    "gun": 18,
    "ordnance": 22,
    "ordnance_2": 24,
    # 机种列（严格按大类，顺序参考战争雷霆中系树）
    "ftr": 4,           # 战斗机
    "hvy_ftr": 10,       # 重型战斗机
    "cv_ftr": 14,        # 舰载战斗机
    "cas": 18,           # 近距支援机
    "l_bomber": 22,      # 轻型轰炸机
    "tac_bomber": 26,    # 中型轰炸机
    "strat_bomber": 30,  # 重型轰炸机
    "fly_bts": 34,       # 水上飞机
    "recon": 38,         # 侦察机
    "trpt": 42,          # 运输机
}

# ---------------------------------------------------------------- 元数据
MOD_VERSION = "0.9.5"
MOD_NAME_CN = "黑冰：中国空军科技"
MOD_NAME_EN = "Black ICE CHINA AIRFORCE TECH"
SUPPORTED_VERSION = "1.20.*"
DEPENDENCIES = [
    "Blackice HOI IV TEST",
    "BlackICE Aircraft Designer",
    "黑冰：中国国民革命军坦克科技 Black ICE CHINA TANK TECH",
]

# ---------------------------------------------------------------- 诊断开关
# 排查「科技树窗口闪一下打不开」时的二分开关：
#   HIDE_GENERIC_AIR = False 时不重定义 air_techs_folder（中系会同时有两个空军页），
#   用于判断问题是否出在"隐藏通用空军页"这一步。
HIDE_GENERIC_AIR = False

# 文件夹可用性判定：True 只用 CHI_air 标志（与 BIAD 写法一致），
# False 额外允许 original_tag = CHI/PRC。
AVAILABLE_BY_FLAG_ONLY = True
# ---------------------------------------------------------------- 提示事件
# 与坦克科技子模同款：科研界面会缓存布局，首次打开后科技连线/箭头可能不显示，
# 需要存档再读档一次。开一个新局时弹一次提示（仅玩家）。
TIP_EVENT_ENABLED = True
TIP_EVENT_ID = "CHI_air_unlock.1"
TIP_EVENT_NAMESPACE = "CHI_air_unlock"
TIP_FLAG = "CHI_air_unlock_shown"

# 「+」请求页签：解锁前显示 + 页，满足条件点击后授予 CHI_air
REQUEST_FOLDER = "chinaair_request_folder"
# 0.2.0 的"独立请求页文件夹"方案会让引擎报 Window not found、整个科技树打不开，
# 关掉它，改为后续用 scripted GUI 覆盖层实现「+」。
REQUEST_GATE = False
# 中系候选标志：开局给 CHI/PRC 挂上，用于显示「+」请求页（避免在 technology_folders 里用 original_tag）
CANDIDATE_FLAG = "CHI_air_candidate"

# 坦克子模的文件夹：即使坦克子模没启用也注册一份（条件相同），
# 这样它就是「未解锁」而不是「文件夹不存在」，页签自动隐藏，不会留死页签。
TANK_FOLDER = "trm_armour_chi_folder"
TANK_FLAG = "CHI_armor"
# ---------------------------------------------------------------- 页签图标
# 用户自制的中国空军页签贴图（2 帧、每帧 182x61，可直接用 DDS）。
# 文件存在时优先使用；不存在时回退到程序生成的占位 TGA。
TAB_TEXTURE = "gfx/interface/techtree/techtree_chiair_tab.dds"
TAB_FRAMES = 2
# 占位图只在用户尚未提供自制页签时生成；现已使用自制 DDS，不再生成 TGA
GENERATE_TAB_PLACEHOLDER = False
# 封面由用户提供，构建时不要重绘（否则会覆盖掉用户的 thumbnail.png）
GENERATE_THUMBNAIL = False
# ---------------------------------------------------------------- 装甲请求提示修正
# 黑冰的「请求外国装甲科技」触发器里有一句 CHI 专属条件（对美请求需完成国策），
# 它会出现在所有捐赠国图标的提示里。开启后我们覆盖该 block，把这句话包进
# hidden_trigger，逻辑不变、提示里不再显示。
ARMOR_TT_FIX = True
# ---------------------------------------------------------------- 诊断开关
# True 时 countrytechtreeview.gui 原样输出坦克子模版本（不插入中国空军页），
# 用于判断坦克页图标丢失是否由我们的 gui 改动引起。
GUI_MINIMAL = False