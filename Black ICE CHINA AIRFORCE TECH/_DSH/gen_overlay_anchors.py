# -*- coding: utf-8 -*-
"""重新生成所有科技的覆盖层锚点（active / progress / engine 标记）。

用法：
    python gen_overlay_anchors.py            # 生成/更新
    python gen_overlay_anchors.py --check    # 只检查，不写入

它会：
  1. 从 ad_research_array_CHI.txt 读出每个科技的 tech_x / tech_y / tech_small
  2. 按类别（发动机 / 其它小格 / 大卡）算出 tech_ax / tech_ay / tech_py / tech_engine
  3. 覆盖数组里旧的锚点行，保留其它所有内容
  4. 顺带报告：缺 tech_x / tech_y / tech_small 的科技，以及没有对应科技块的锚点

新增飞机或配件后跑一次即可，不用手算坐标。
"""
import io
import os
import re
import sys

MOD = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARR = os.path.join(MOD, 'history', 'units', 'ad_research_array_CHI.txt')
TECH = os.path.join(MOD, 'common', 'technologies', 'CHI_air.txt')

# 三类几何：
#   ax/ay = 研发中高亮（active）左上角
#   h     = 图标高度，进度条吸附在图标下沿：py = ay + h
#   small 分支的天数/箭头不在这里（走 days_click_enabled 的临时变量）
SMALL  = dict(ax=-105, ay=-71, h=72)
ENGINE = dict(ax=-113, ay=-71, h=72)
BIG    = dict(ax=-180, ay=-80, h=84)

check_only = '--check' in sys.argv


def main():
    t = io.open(ARR, encoding='utf-8').read()
    x = {k: int(v) for k, v in re.findall(r'global\.tech_x@(\w+) = (-?\d+)', t)}
    y = {k: int(v) for k, v in re.findall(r'global\.tech_y@(\w+) = (-?\d+)', t)}
    small = {k: int(v) for k, v in re.findall(r'global\.tech_small@(\w+) = (-?\d+)', t)}

    tech_txt = io.open(TECH, encoding='utf-8').read()
    # 找出 is_special_project_tech = yes 的科技（特殊工程解锁，不该显示天数/箭头）
    sp_techs = set()
    for m in re.finditer(r'(?m)^\t(ad_chi_tech_\w+|ad_tech_chi_\w+|tech_chi_aircraft)\s*=\s*\{', tech_txt):
        tid = m.group(1)
        # 用大括号配对取出完整科技块，避免窗口溢到下一个科技
        start = tech_txt.index('{', m.start())
        depth, q = 0, start
        while q < len(tech_txt):
            if tech_txt[q] == '{':
                depth += 1
            elif tech_txt[q] == '}':
                depth -= 1
                if depth == 0:
                    break
            q += 1
        body_txt = tech_txt[start:q + 1]
        if ('is_special_project_tech = yes' in body_txt
                or 'is_special_project_completed' in body_txt
                or 'has_country_flag = chi_air_30mm_cannon_unlocked' in body_txt):
            sp_techs.add(tid)

    missing = [k for k in x if k not in y or k not in small]
    if missing:
        print('!! 这些科技缺 tech_y / tech_small，先补数组再跑：', missing)

    keep = [ln for ln in t.split('\n')
            if not any(('global.tech_%s@' % v) in ln for v in ('ax', 'ay', 'py', 'engine', 'no_research_ui'))]
    body = '\n'.join(keep).rstrip()
    if not body.endswith('}'):
        print('!! 数组文件结尾不是 }，中止')
        return

    out = []
    stats = {'engine': 0, 'small': 0, 'big': 0}
    for k, xx in x.items():   # 保持数组原有顺序，重复运行不改变文件内容
        if k not in y:
            continue
        if k.startswith('ad_tech_chi_engine_'):
            o, cls, eng = ENGINE, 'engine', 1
        elif small.get(k, 0) > 0:
            o, cls, eng = SMALL, 'small', 0
        else:
            o, cls, eng = BIG, 'big', 0
        stats[cls] += 1
        ay = y[k] + o['ay']
        out.append('\tset_variable = { global.tech_ax@%s = %d }' % (k, xx + o['ax']))
        out.append('\tset_variable = { global.tech_ay@%s = %d }' % (k, ay))
        out.append('\tset_variable = { global.tech_py@%s = %d }' % (k, ay + o['h']))
        out.append('\tset_variable = { global.tech_engine@%s = %d }' % (k, eng))
        out.append('\tset_variable = { global.tech_no_research_ui@%s = %d }'
                   % (k, 1 if k in sp_techs else 0))

    new = body[:-1].rstrip('\n') + '\n' + '\n'.join(out) + '\n}\n'
    if new.count('{') != new.count('}'):
        print('!! 括号不配平，中止')
        return

    print('科技数 %d | 发动机 %d / 其它小格 %d / 大卡 %d'
          % (len(x), stats['engine'], stats['small'], stats['big']))
    print('锚点行数 %d | 括号差 %d' % (len(out), new.count('{') - new.count('}')))
    if check_only:
        print('（--check 模式，未写入）')
        return
    io.open(ARR, 'w', encoding='utf-8', newline='\n').write(new)
    print('已写入', ARR)


if __name__ == '__main__':
    main()
