# -*- coding: utf-8 -*-
"""对比「上次基线」与当前文件，判断覆盖层是否需要重新生成。

用法：
    python _DSH/check_overlay_drift.py            # 对比并报告（不改任何文件）
    python _DSH/check_overlay_drift.py --update   # 把当前状态存为新基线

检查项：
  科技增删 / 坐标变化(tech_x,y,small) / gridbox 增删与 x / 锚点缺失或过期 / 图标与本地化缺失
"""
import io
import json
import os
import re
import sys
from collections import Counter

MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARR = os.path.join(MOD, 'history', 'units', 'ad_research_array_CHI.txt')
GUI = os.path.join(MOD, 'interface', 'countrytechtreeview.gui')
ZH = os.path.join(MOD, 'localisation', 'simp_chinese', 'chi_air_l_simp_chinese.yml')
BASELINE = os.path.join(MOD, '_DSH', '_overlay_baseline.json')

SMALL_AX, SMALL_AY, SMALL_H = -105, -71, 72
ENGINE_AX, ENGINE_AY = -113, -71
BIG_AX, BIG_AY, BIG_H = -180, -80, 84

# 起始科技「中华民国空军」的条目是文件夹根卡，gridbox 用 190 且实测已对齐，特例放行
GRIDBOX_EXCEPTIONS = {'tech_chi_aircraft_tree'}


def read(p):
    return io.open(p, encoding='utf-8-sig' if p.endswith('.yml') else 'utf-8').read()


def snapshot():
    arr, gui, yml = read(ARR), read(GUI), read(ZH)

    x = {k: int(v) for k, v in re.findall(r'global\.tech_x@(\w+) = (-?\d+)', arr)}
    y = {k: int(v) for k, v in re.findall(r'global\.tech_y@(\w+) = (-?\d+)', arr)}
    sm = {k: int(v) for k, v in re.findall(r'global\.tech_small@(\w+) = (-?\d+)', arr)}
    ax = {k: int(v) for k, v in re.findall(r'global\.tech_ax@(\w+) = (-?\d+)', arr)}
    ay = {k: int(v) for k, v in re.findall(r'global\.tech_ay@(\w+) = (-?\d+)', arr)}
    py = {k: int(v) for k, v in re.findall(r'global\.tech_py@(\w+) = (-?\d+)', arr)}
    en = {k: int(v) for k, v in re.findall(r'global\.tech_engine@(\w+) = (-?\d+)', arr)}

    i = gui.index('name = "chinaair_folder"')
    j = gui.rindex('containerWindowType', 0, i)
    q, d = gui.index('{', j), 0
    while q < len(gui):
        if gui[q] == '{':
            d += 1
        elif gui[q] == '}':
            d -= 1
            if d == 0:
                break
        q += 1
    gb = {n: [int(px), int(pyy)] for n, px, pyy in
          re.findall(r'gridboxtype = \{\s*name = "(\w+_tree)"\s*position = \{ x = (\d+) y = (\d+) \}', gui[j:q + 1])}

    icons = set()
    idir = os.path.join(MOD, 'interface')
    for f in os.listdir(idir):
        if f.endswith('.gfx'):
            icons |= set(re.findall(r'name = "(GFX_\w+_medium)"', read(os.path.join(idir, f))))
    loc = set(re.findall(r'(?m)^\s*([\w.]+):\d*\s*"', yml))

    return {
        'coords': {k: [x[k], y.get(k), sm.get(k)] for k in x},
        'anchors': {k: [ax.get(k), ay.get(k), py.get(k), en.get(k)] for k in x},
        'gridbox': gb,
        'icons': sorted(icons),
        'loc': sorted(loc),
    }


def main():
    cur = snapshot()
    if '--update' in sys.argv or not os.path.exists(BASELINE):
        io.open(BASELINE, 'w', encoding='utf-8').write(json.dumps(cur, ensure_ascii=False, indent=0))
        print('已保存基线：', BASELINE)
        return

    old = json.load(io.open(BASELINE, encoding='utf-8'))

    o_co, n_co = old['coords'], cur['coords']
    added = sorted(set(n_co) - set(o_co))
    removed = sorted(set(o_co) - set(n_co))
    moved = [(k, o_co[k], n_co[k]) for k in n_co if k in o_co and list(o_co[k]) != list(n_co[k])]

    o_gb, n_gb = old['gridbox'], cur['gridbox']
    gb_add = sorted(set(n_gb) - set(o_gb))
    gb_del = sorted(set(o_gb) - set(n_gb))
    gb_moved = [(k, o_gb[k], n_gb[k]) for k in n_gb if k in o_gb and list(o_gb[k]) != list(n_gb[k])]

    # 同类gridbox是否偏离多数值
    cnt = {'small': Counter(), 'big': Counter()}
    for k, v in n_gb.items():
        c = n_co.get(k[:-5])
        if c and c[2] is not None:
            cnt['small' if c[2] > 0 else 'big'][v[0]] += 1
    mode = {c: (cc.most_common(1)[0][0] if cc else None) for c, cc in cnt.items()}
    gb_wrong = []
    for k, v in n_gb.items():
        if k in GRIDBOX_EXCEPTIONS:
            continue
        c = n_co.get(k[:-5])
        if c and c[2] is not None and mode['small' if c[2] > 0 else 'big'] not in (None, v[0]):
            gb_wrong.append((k, v[0], mode['small' if c[2] > 0 else 'big']))

    o_an, n_an = old['anchors'], cur['anchors']
    anchor_missing = [k for k in n_co if not n_an.get(k) or n_an[k][0] is None]
    anchor_stale = []
    for k, (x, y, s) in n_co.items():
        a = n_an.get(k)
        if not a or a[0] is None:
            continue
        eng = k.startswith('ad_tech_chi_engine_')
        exp_ax = x + (ENGINE_AX if eng else (SMALL_AX if s else BIG_AX))
        exp_ay = y + (ENGINE_AY if eng else (SMALL_AY if s else BIG_AY))
        exp_py = exp_ay + (SMALL_H if (eng or s) else BIG_H)
        if list(a[:3]) != [exp_ax, exp_ay, exp_py]:
            anchor_stale.append((k, a[:3], [exp_ax, exp_ay, exp_py]))

    icons = set(cur['icons'])
    icon_missing = [k for k in n_co if ('GFX_%s_medium' % k) not in icons]
    loc_missing = [k for k in n_co if k not in set(cur['loc'])]

    print('=== 与基线对比 ===')
    print('科技数: %d -> %d' % (len(o_co), len(n_co)))
    if added:
        print('[新增科技 %d] %s' % (len(added), added))
    if removed:
        print('[删除科技 %d] %s' % (len(removed), removed))
    if moved:
        print('[坐标变化 %d] %s' % (len(moved), moved[:6]))
    if gb_add:
        print('[gridbox 新增 %d] %s' % (len(gb_add), gb_add))
    if gb_del:
        print('[gridbox 删除 %d] %s' % (len(gb_del), gb_del))
    if gb_moved:
        print('[gridbox 位置变化 %d] %s' % (len(gb_moved), gb_moved[:6]))
    if gb_wrong:
        print('[gridbox x 偏离同类 %d] %s' % (len(gb_wrong), gb_wrong[:8]))
    if anchor_missing:
        print('[锚点缺失 %d] %s' % (len(anchor_missing), anchor_missing[:8]))
    if anchor_stale:
        print('[锚点过期 %d] %s' % (len(anchor_stale), anchor_stale[:5]))
    if icon_missing:
        print('[缺图标 %d] %s' % (len(icon_missing), icon_missing[:8]))
    if loc_missing:
        print('[缺本地化 %d] %s' % (len(loc_missing), loc_missing[:8]))

    need_sop = bool(added or removed or moved or gb_add or gb_del or gb_moved
                    or gb_wrong or anchor_missing or anchor_stale)
    print()
    if need_sop:
        print('>>> 结论：需要启动「覆盖层定位 SOP」→ 跑 python _DSH/gen_overlay_anchors.py，再按清单校验。')
    elif icon_missing or loc_missing:
        print('>>> 结论：只缺图标/本地化，补资源即可，不需要重算锚点。')
    else:
        print('>>> 结论：与基线一致，不涉及坐标，无需启动 SOP。')


if __name__ == '__main__':
    main()
