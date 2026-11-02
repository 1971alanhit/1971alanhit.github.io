# -*- coding: utf-8 -*-
import os
from docx import Document

D = r"C:\Users\Administrator\Desktop"
files = [f for f in sorted(os.listdir(D)) if f.endswith(".docx") and any(
    k in f for k in ["空间设计", "生活方式", "保密承诺", "设计费报价书", "报价表"])]

for f in files:
    doc = Document(os.path.join(D, f))
    print("==", f)
    for i, t in enumerate(doc.tables):
        w = [round(c.width.cm, 2) if c.width else 0 for c in t.columns]
        tot = round(sum(w), 2)
        flag = "" if abs(tot - 15.8) < 0.15 or abs(tot - 16.4) < 0.15 or abs(tot - 16.6) < 0.15 or abs(tot - 16.8) < 0.15 else "  <-- 不一致"
        print("   table%d cols=%d %s total=%s%s" % (i, len(w), w, tot, flag))
