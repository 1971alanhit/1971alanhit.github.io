# -*- coding: utf-8 -*-
"""012-温州鳌江英伦首府11幢06号 归档
注意：文件名同时含「鳌江」，必须排除海峁防水艺术中心相关件。
"""
import os, re, shutil, hashlib
from collections import defaultdict

SOURCES = [r'D:\xwechat_files', r'C:\Users\Administrator\Desktop']
BASE = r'D:\000-MyAi\01-任务目录'
PROJ = '012-温州鳌江英伦首府11幢06号'

PAT = re.compile(r'英伦')
EXCLUDE = re.compile(r'海峁|防水')

DELIVER = re.compile(r'合同|报价|保密|会议记录|预算|清单|变更|验收|确认')

def kind_of(name):
    ext = os.path.splitext(name)[1].lower()
    if DELIVER.search(name):
        return '03-交付成果'
    if ext in ('.dwg', '.dxf'):
        return '01-原始资料/图纸-CAD'
    if ext in ('.skp', '.skb'):
        return '01-原始资料/模型-SketchUp'
    if ext in ('.pptx', '.ppt'):
        return '01-原始资料/方案汇报'
    if ext in ('.docx', '.doc', '.pdf'):
        return '01-原始资料/方案文本'
    if ext in ('.xlsx', '.xls'):
        return '01-原始资料/表格预算'
    if ext in ('.rar', '.zip', '.7z'):
        return '01-原始资料/压缩包'
    if ext in ('.jpg', '.jpeg', '.png'):
        return '01-原始资料/图片'
    return '01-原始资料/其他'

def md5(p, chunk=1048576):
    h = hashlib.md5()
    with open(p, 'rb') as f:
        for b in iter(lambda: f.read(chunk), b''):
            h.update(b)
    return h.hexdigest()

files = []
for src in SOURCES:
    for root, dirs, fns in os.walk(src):
        if BASE in root:
            continue
        for fn in fns:
            if PAT.search(fn) and not EXCLUDE.search(fn):
                files.append(os.path.join(root, fn))

by_hash = defaultdict(list)
for p in files:
    try:
        by_hash[md5(p)].append(p)
    except Exception as e:
        print('ERR', p, e)

root = os.path.join(BASE, PROJ)
copied, dup = 0, 0
for h, group in by_hash.items():
    group.sort(key=lambda x: (len(os.path.basename(x)), -os.path.getmtime(x)))
    src = group[0]
    dup += len(group) - 1
    rel = kind_of(os.path.basename(src)).replace('/', os.sep)
    d = os.path.join(root, rel)
    os.makedirs(d, exist_ok=True)
    name = os.path.basename(src)
    dst = os.path.join(d, name)
    if os.path.exists(dst):
        b, e = os.path.splitext(name)
        dst = os.path.join(d, f'{b}_{h[:6]}{e}')
    shutil.copy2(src, dst)
    copied += 1

print(f'找到 {len(files)} / 去重 {copied} / 重复 {dup}')
