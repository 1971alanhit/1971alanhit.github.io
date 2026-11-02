# -*- coding: utf-8 -*-
"""抽取合同正文，找编号/居间/介绍人相关线索"""
import os, re
from docx import Document

BASE = r'F:\060-自由空间公司项目\02公司进行中文件'
TARGETS = [
    ('2025-08-15上海浦东保利世博天悦二期', '13合同', 'EH-20250905-A上海保利世博天悦一期空间规划合同.docx'),
    ('2026-08-08温州瑞安黑珍珠景苑', '13合同', 'FS-20260731HA设计合同.docx'),
    ('2026-09-14苏州昆山淀湖桃源别墅-3-29号', '13合同', 'FS-20260923HA设计合同（淀湖别墅-29幢）.docx'),
    ('2026-11-01上海保利世博天悦12-9-101吕先生', '13 合同', 'JR-20261028-A上海保利世博天悦12-9-101空间规划合同.docx'),
]
KW = ['居间', '介绍', '中介', '渠道', '推荐', '编号', '合同号', '甲方代表', '联系人', '电话', '手机']

def full_text(path):
    d = Document(path)
    parts = [p.text for p in d.paragraphs]
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                parts.append(c.text)
    return '\n'.join(parts)

for proj, sub, fn in TARGETS:
    p = os.path.join(BASE, proj, sub, fn)
    print('=' * 60)
    print(fn)
    if not os.path.exists(p):
        print('  文件不存在')
        continue
    txt = full_text(p)
    print(f'  正文字数: {len(txt)}')
    # 关键字命中
    for k in KW:
        for m in re.finditer(k, txt):
            s = max(0, m.start() - 40)
            frag = txt[s:m.start() + 60].replace('\n', ' ')
            print(f'  [{k}] ...{frag}...')
            break
    # 末尾 25 行（通常是签署栏、联系方式）
    lines = [l.strip() for l in txt.split('\n') if l.strip()]
    print('  --- 末尾 ---')
    for l in lines[-18:]:
        print('   ', l[:100])
