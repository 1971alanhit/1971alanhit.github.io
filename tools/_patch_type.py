# -*- coding: utf-8 -*-
"""给各项目 README 的「关键信息」补 项目类型 字段"""
import os, re

BASE = r'D:\000-MyAi\01-任务目录'
TYPES = {
    '006-保利世博天悦-吕先生': ('住宅 R', 'Residential Design → 合同 JR-'),
    '007-淀湖花园别墅': ('住宅 R', 'Residential Design → 合同 JR-'),
    '008-崇明揽海高尔夫别墅-周总': ('住宅 R', 'Residential Design → 合同 JR-'),
    '009-海峁防水艺术展厅': ('商业 C', 'Commercial space design → 合同 JC-'),
    '010-半岛花园': ('住宅 R', 'Residential Design → 合同 JR-'),
    '011-温州瑞安黑珍珠': ('住宅 R', 'Residential Design → 合同 JR-'),
    '012-温州鳌江英伦首府11幢06号': ('住宅 R', 'Residential Design → 合同 JR-'),
    '013-揽海高尔夫A区15号张总David-停摆': ('住宅 R', 'Residential Design → 合同 JR-'),
}

for proj, (tname, note) in TYPES.items():
    p = os.path.join(BASE, proj, 'README.MD')
    if not os.path.exists(p):
        print('MISS', proj)
        continue
    t = open(p, encoding='utf-8').read()
    if '项目类型' in t:
        print('SKIP(已有)', proj)
        continue
    line = f'- **项目类型：** {tname}（{note}）\n'
    # 插在「## 关键信息」下一行之后（空行之后）
    m = re.search(r'## 关键信息\s*\n\s*\n', t)
    if m:
        t = t[:m.end()] + line + t[m.end():]
    else:
        # 没有「关键信息」章节，插在「## 目录说明」之前
        m2 = re.search(r'## 目录说明', t)
        if m2:
            t = t[:m2.start()] + '## 关键信息\n\n' + line + '\n' + t[m2.start():]
        else:
            t = t.rstrip() + '\n\n## 关键信息\n\n' + line
    open(p, 'w', encoding='utf-8', newline='').write(t)
    print('OK', proj)
