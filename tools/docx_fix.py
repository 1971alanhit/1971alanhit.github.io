# -*- coding: utf-8 -*-
"""表格列宽统一 + 锁定布局，避免 Word 自动调整列宽"""
from docx.shared import Cm
from docx.oxml.ns import qn
from docx.oxml import OxmlElement


def fix_table(t, widths, total_cm):
    """把 widths 等比缩放到版心宽度 total_cm，并锁定表格布局"""
    scale = total_cm / sum(w.cm for w in widths)
    scaled = [w.cm * scale for w in widths]

    t.autofit = False
    tblPr = t._tbl.tblPr

    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)

    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW")
        tblPr.append(tblW)
    tblW.set(qn("w:w"), str(int(total_cm * 567)))
    tblW.set(qn("w:type"), "dxa")

    grid = t._tbl.find(qn("w:tblGrid"))
    if grid is not None:
        for gc, wv in zip(grid.findall(qn("w:gridCol")), scaled):
            gc.set(qn("w:w"), str(int(wv * 567)))

    for row in t.rows:
        for c, wv in zip(row.cells, scaled):
            c.width = Cm(wv)
    return t
