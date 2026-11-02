# -*- coding: utf-8 -*-
"""在 F 盘公司目录里搜含合同编号字样的文档，试图找到编号规则的说明"""
import os, re, zipfile

ROOTS = [r'F:\060-自由空间公司项目', r'F:\01-境桐设计咨询有限公司', r'F:\2019合同模版(改)']
PAT = re.compile(r'(?:JR|EH|FS|HA)[-\s]?\d{6,8}|编号规则|合同编号说明|编号含义')

def docx_text(p):
    try:
        with zipfile.ZipFile(p) as z:
            xml = z.read('word/document.xml').decode('utf-8', 'ignore')
        xml = re.sub(r'<[^>]+>', '', xml)
        return xml
    except Exception:
        return ''

def xlsx_text(p):
    try:
        with zipfile.ZipFile(p) as z:
            out = []
            for n in z.namelist():
                if n.endswith('.xml') and ('sharedStrings' in n or 'sheet' in n):
                    out.append(re.sub(r'<[^>]+>', ' ', z.read(n).decode('utf-8', 'ignore')))
            return '\n'.join(out)
    except Exception:
        return ''

hits = []
scanned = 0
for root in ROOTS:
    for dp, dn, fn in os.walk(root):
        for f in fn:
            low = f.lower()
            if not low.endswith(('.docx', '.xlsx')):
                continue
            if f.startswith('~$'):
                continue
            p = os.path.join(dp, f)
            scanned += 1
            try:
                t = docx_text(p) if low.endswith('.docx') else xlsx_text(p)
            except Exception:
                continue
            if not t:
                continue
            for m in PAT.finditer(t):
                s = max(0, m.start() - 60)
                frag = re.sub(r'\s+', ' ', t[s:m.start() + 80])
                hits.append((p, frag))
                break

print('扫描文件数:', scanned)
print('命中数:', len(hits))
seen = set()
for p, frag in hits:
    key = frag[:40]
    if key in seen:
        continue
    seen.add(key)
    print('-' * 40)
    print(os.path.basename(p))
    print('  ', frag[:180])
