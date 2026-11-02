# -*- coding: utf-8 -*-
"""更新任务目录 README 的在办项目状态表"""
p = r'D:\000-MyAi\01-任务目录\README.MD'
t = open(p, encoding='utf-8').read()

old_tail = "| 012 | 温州鳌江英伦首府11幢06号 | **施工进行中**（只出施工图，无效果图） | 施工配合 |"
new_tail = """| 012 | 温州鳌江英伦首府11幢06号 | **施工进行中**（只出施工图，无效果图） | 施工配合 |
| 013 | 揽海高尔夫A区15号张总David | **停摆** | 不投入 |
| — | 揽海高尔夫B5E | **停摆** | 不投入 |"""

if old_tail in t:
    t = t.replace(old_tail, new_tail)
    print('状态表已更新')

# 008 状态修正
t = t.replace(
    "| 008 | 崇明揽海高尔夫别墅-周总 | 进行中 | 需求确认 |",
    "| 008 | 崇明揽海高尔夫别墅-周总 | **准备开始**（唯一有效的揽海项目） | 需求确认、复尺 |"
)

open(p, 'w', encoding='utf-8', newline='').write(t)
print('done')
