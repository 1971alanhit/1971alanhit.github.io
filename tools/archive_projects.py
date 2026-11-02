# -*- coding: utf-8 -*-
"""
三个在办项目归档：保利世博天悦(吕先生) / 淀湖花园别墅 / 崇明揽海高尔夫别墅(周总)
原则：只复制，不移动、不删除源文件（微信缓存是聊天记录，绝不动）。
去重：按内容哈希，同名不同内容保留。
"""
import os, re, shutil, hashlib, json
from collections import defaultdict
from datetime import datetime

SRC = r'D:\xwechat_files'
BASE = r'D:\000-MyAi\01-任务目录'

PROJECTS = {
    '006-保利世博天悦-吕先生': {
        'pat': re.compile(r'保利世博|世博天悦|JR-20261028'),
        'exclude': re.compile(r'保利天栾|保利林语溪|成都保利|拉斐庄园'),
    },
    '007-淀湖花园别墅': {
        'pat': re.compile(r'淀湖'),
        'exclude': re.compile(r'NOPE'),
    },
    '008-崇明揽海高尔夫别墅-周总': {
        'pat': re.compile(r'揽海|览海|阑海'),
        'exclude': re.compile(r'沈总崇明|崇明办公室'),
    },
}

# 交付类文件（合同、报价、保密、会议记录）单独放
DELIVER = re.compile(r'合同|报价|保密|会议记录|预算|清单')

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

def md5(path, chunk=1048576):
    h = hashlib.md5()
    with open(path, 'rb') as f:
        while True:
            b = f.read(chunk)
            if not b:
                break
            h.update(b)
    return h.hexdigest()

def collect(pat, exclude):
    out = []
    for root, dirs, files in os.walk(SRC):
        for fn in files:
            if pat.search(fn) and not exclude.search(fn):
                out.append(os.path.join(root, fn))
    return out

def dedup(paths):
    """同内容只留一份：优先留文件名最短（通常是原始名，不带 (1)），其次留最新的"""
    by_hash = defaultdict(list)
    for p in paths:
        try:
            by_hash[md5(p)].append(p)
        except Exception as e:
            print('HASH-ERR', p, e)
    keep, dropped = [], []
    for h, group in by_hash.items():
        group.sort(key=lambda x: (len(os.path.basename(x)), -os.path.getmtime(x)))
        keep.append((h, group[0]))
        for extra in group[1:]:
            dropped.append((extra, group[0]))
    return keep, dropped

report = {}
for proj, cfg in PROJECTS.items():
    files = collect(cfg['pat'], cfg['exclude'])
    keep, dropped = dedup(files)
    root = os.path.join(BASE, proj)
    copied = []
    for h, src in keep:
        rel = kind_of(os.path.basename(src))
        dst_dir = os.path.join(root, rel.replace('/', os.sep))
        os.makedirs(dst_dir, exist_ok=True)
        name = os.path.basename(src)
        dst = os.path.join(dst_dir, name)
        # 同名不同内容：加短哈希后缀
        if os.path.exists(dst):
            base, ext = os.path.splitext(name)
            dst = os.path.join(dst_dir, f'{base}_{h[:6]}{ext}')
        shutil.copy2(src, dst)
        copied.append(dst)
    total = sum(os.path.getsize(p) for p in copied) / (1024*1024)
    report[proj] = {
        'found': len(files),
        'unique': len(keep),
        'duplicates': len(dropped),
        'copied_mb': round(total, 1),
        'paths': copied,
        'dropped_sample': [(a, b) for a, b in dropped[:3]],
    }

out = os.path.join(BASE, '_归档报告.json')
with open(out, 'w', encoding='utf-8') as f:
    json.dump(report, f, ensure_ascii=False, indent=2)

for proj, r in report.items():
    print(f"{proj}: 找到 {r['found']} / 去重后 {r['unique']} / 重复 {r['duplicates']} / 复制 {r['copied_mb']} MB")
print('报告:', out)
