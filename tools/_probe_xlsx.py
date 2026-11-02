# -*- coding: utf-8 -*-
"""不依赖 openpyxl，直接解析 xlsx(zip) 提取文本线索"""
import zipfile, re, os, sys

ROOT = r'F:\060-自由空间公司项目\01公司共享文件'
FILES = ['项目进度表.xlsx', '项目工程-工作进度表.xlsx']

def read_shared(z):
    try:
        return z.read('xl/sharedStrings.xml').decode('utf-8')
    except KeyError:
        return ''

def texts(xml):
    return re.findall(r'<t[^>]*>(.*?)</t>', xml, re.S)

for fn in FILES:
    p = os.path.join(ROOT, fn)
    if not os.path.exists(p):
        print('MISS', fn); continue
    print('=' * 50)
    print(fn)
    try:
        z = zipfile.ZipFile(p)
        ss = texts(read_shared(z))
        print('  共享字符串数:', len(ss))
        # 找合同编号样式的字符串
        pat = re.compile(r'[A-Z]{2}-?\d{8}')
        hits = [s for s in ss if pat.search(s)]
        print('  编号样式命中:', hits[:20])
        # 打印前 60 个字符串看表头
        print('  前 60 项:')
        for s in ss[:60]:
            t = s.strip()
            if t:
                print('   ', t[:80])
        z.close()
    except Exception as e:
        print('  ERR', e)
