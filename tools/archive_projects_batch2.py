# -*- coding: utf-8 -*-
"""
第二批项目归档：海峁防水艺术展厅 / 半岛花园 / 温州瑞安黑珍珠
来源：微信文件缓存 + 桌面散落文件
原则：只复制，不移动、不删除源文件。
"""
import os, re, shutil, hashlib, json
from collections import defaultdict

SOURCES = [
    r'D:\xwechat_files',
    r'C:\Users\Administrator\Desktop',
]
BASE = r'D:\000-MyAi\01-任务目录'

PROJECTS = {
    '009-海峁防水艺术展厅': {
        'pat': re.compile(r'海峁|鳌江|防水艺术'),
        'exclude': re.compile(r'NOPE'),
    },
    '010-半岛花园': {
        'pat': re.compile(r'半岛花园|半岛'),
        'exclude': re.compile(r'半岛餐厅'),
    },
    '011-温州瑞安黑珍珠': {
        'pat': re.compile(r'瑞安|黑珍珠|华龙'),
        'exclude': re.compile(r'NOPE'),
    },
}

DELIVER = re.compile(r'合同|报价|保密|会议记录|预算|清单|变更联系单|验收')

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
    for src in SOURCES:
        for root, dirs, files in os.walk(src):
            # 跳过已归档目录，避免自我复制
            if BASE in root:
                continue
            for fn in files:
                if pat.search(fn) and not exclude.search(fn):
                    out.append(os.path.join(root, fn))
    return out

def dedup(paths):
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
            dropped.append(extra)
    return keep, dropped

report = {}
for proj, cfg in PROJECTS.items():
    files = collect(cfg['pat'], cfg['exclude'])
    keep, dropped = dedup(files)
    root = os.path.join(BASE, proj)
    copied = []
    for h, src in keep:
        rel = kind_of(os.path.basename(src)).replace('/', os.sep)
        dst_dir = os.path.join(root, rel)
        os.makedirs(dst_dir, exist_ok=True)
        name = os.path.basename(src)
        dst = os.path.join(dst_dir, name)
        if os.path.exists(dst):
            base_n, ext = os.path.splitext(name)
            dst = os.path.join(dst_dir, f'{base_n}_{h[:6]}{ext}')
        shutil.copy2(src, dst)
        copied.append(dst)
    total = sum(os.path.getsize(p) for p in copied) / (1024 * 1024)
    report[proj] = {
        'found': len(files), 'unique': len(keep),
        'duplicates': len(dropped), 'copied_mb': round(total, 1),
        'dropped_sample': dropped[:3],
    }

for proj, r in report.items():
    print(f"{proj}: 找到 {r['found']} / 去重 {r['unique']} / 重复 {r['duplicates']} / 复制 {r['copied_mb']} MB")
