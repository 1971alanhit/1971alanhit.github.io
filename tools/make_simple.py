# -*- coding: utf-8 -*-
import os, shutil
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx_fix import fix_table

NAME = "室内设计费报价表（精简版）.docx"
TMP = os.path.join(os.path.expanduser("~"), ".openclaw", "workspace", NAME)
DESK = os.path.join(os.path.expanduser("~"), "Desktop", NAME)

DARK = RGBColor(0x33, 0x33, 0x33)
GREY = RGBColor(0x80, 0x80, 0x80)

doc = Document()
st = doc.styles["Normal"]
st.font.name = "SimSun"
st.font.size = Pt(11)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "SimSun")
st.paragraph_format.line_spacing = 1.45
st.paragraph_format.space_after = Pt(0)

sec = doc.sections[0]
sec.top_margin = Cm(2.0); sec.bottom_margin = Cm(2.0)
sec.left_margin = Cm(2.2); sec.right_margin = Cm(2.2)


def setfont(run, name="SimSun", size=11, bold=False, color=DARK):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    sh = OxmlElement("w:shd")
    sh.set(qn("w:val"), "clear")
    sh.set(qn("w:fill"), hexcolor)
    tcPr.append(sh)


def bottom_rule(p, hexcolor="8C8C8C", size=12):
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    b = OxmlElement("w:bottom")
    b.set(qn("w:val"), "single")
    b.set(qn("w:sz"), str(size))
    b.set(qn("w:space"), "4")
    b.set(qn("w:color"), hexcolor)
    pbdr.append(b)
    pPr.append(pbdr)


def para(text="", align=None, bold=False, size=11, name="SimSun", color=DARK,
         indent=0, before=0, after=0, line=1.45):
    p = doc.add_paragraph()
    if text:
        r = p.add_run(text)
        setfont(r, name, size, bold, color)
    p.paragraph_format.line_spacing = line
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    if indent:
        p.paragraph_format.first_line_indent = Cm(indent)
    if align is not None:
        p.alignment = align
    return p


def h(text):
    p = para(text, bold=True, size=12.5, name="SimHei", before=14, after=7)
    bottom_rule(p)
    return p


def b(text, size=11, color=DARK, indent=0):
    p = doc.add_paragraph()
    r = p.add_run(text)
    setfont(r, size=size, color=color)
    p.paragraph_format.left_indent = Cm(indent)
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.45
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(3)
    return p


def table(rows, widths, size=10.5, head_fill="EFE9E2", bold_col0=False):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, txt in enumerate(row):
            c = t.cell(i, j)
            c.width = widths[j]
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.35
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            if i == 0:
                shade(c, head_fill)
            r = p.add_run(txt)
            setfont(r, "SimHei" if i == 0 else "SimSun", size,
                    bold=(i == 0 or (bold_col0 and j == 0)))
    fix_table(t, widths, 16.6)
    return t


def note(text):
    para(text, size=9.5, color=GREY, before=5, after=0, line=1.35)


# ================= 抬头 =================
para("设 计 服 务 报 价 表", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=20,
     name="SimHei", before=6, after=4, line=1.2)
para("上海境桐设计咨询有限公司　|　主创设计：杨博仲", align=WD_ALIGN_PARAGRAPH.CENTER,
     size=10.5, color=GREY, after=12, line=1.2)

table([
    ["项目名称", "", "报价编号", ""],
    ["委托方", "", "报价日期", ""],
    ["项目地址", "", "有效期", "自报价日起 15 日"],
], [Cm(2.6), Cm(5.2), Cm(2.4), Cm(5.2)], size=10.5, bold_col0=True)

# ================= 一 =================
h("一、服务项目与收费标准")
table([
    ["服务项目", "包含内容", "收费方式", "参考价格"],
    ["室内设计",
     "现场勘测、平面规划、方案深化、平面/立面/天花施工图、水电点位图、节点大样",
     "按建筑面积",
     "1650 - 1860 元/㎡"],
    ["软装设计",
     "软装风格定位、家具与灯具选型、软装方案、软装清单、饰品配置",
     "按建筑面积",
     "200 - 400 元/㎡"],
    ["灯光设计",
     "灯光场景规划、灯具选型与布置图、氛围与色温控制、现场调试指导",
     "按建筑面积",
     "150 - 300 元/㎡"],
    ["花园设计",
     "花园风格定位、种植与铺装规划、园路与休憩节点、景观效果图",
     "按花园面积",
     "200 - 300 元/㎡"],
], [Cm(2.4), Cm(6.6), Cm(2.6), Cm(3.8)], size=10.5, bold_col0=True)

note("上表价格为 100 - 300 ㎡ 主力区间单价，具体项目按下方面积分档单价执行。")

para("面积越大，单价越优惠：", bold=True, size=11, name="SimHei",
     before=10, after=5)
table([
    ["面积区间", "室内设计", "软装设计", "灯光设计", "花园设计"],
    ["100 ㎡ 以下", "2200 - 2600", "300 - 450", "220 - 320", "300 - 450"],
    ["100 - 300 ㎡", "1650 - 1860", "200 - 400", "150 - 250", "200 - 300"],
    ["300 - 500 ㎡", "1450 - 1650", "180 - 300", "120 - 200", "180 - 260"],
    ["500 ㎡ 以上", "1250 - 1450", "150 - 250", "100 - 180", "150 - 220"],
], [Cm(3.0), Cm(3.3), Cm(3.3), Cm(3.3), Cm(3.3)], size=10.5)
note("单位：元/㎡　·　花园设计按花园实际面积分档，不套用建筑面积区间。")

note("说明：① 面积以【建筑面积】为准，露台、院子、车位、储藏室及不计容附建默认不计入；"
     "② 最小起收：室内设计 8 万元／套；③ 具体价格按项目难度与服务范围核定；"
     "④ 本表价格不得与项目实际成交价并列出现。")

# ================= 二 =================
h("二、组合套餐")
table([
    ["套餐", "包含项目", "打包价"],
    ["A　全案设计", "室内设计 + 软装设计", "两项单价合计 × 95%"],
    ["B　全案 + 灯光", "室内设计 + 软装设计 + 灯光设计", "三项单价合计 × 90%"],
    ["C　全案 + 灯光 + 花园", "室内设计 + 软装设计 + 灯光设计 + 花园设计", "四项单价合计 × 85%"],
], [Cm(3.6), Cm(7.4), Cm(4.4)], size=10.5, bold_col0=True)
note("套餐可按需增减；打包优惠不与其它优惠同时适用。")

# ================= 三 =================
h("三、附加服务及专项收费")
table([
    ["项目", "计费方式", "参考价格"],
    ["效果图加做", "按张", "800 - 1500 元 / 张"],
    ["360° 全景效果图", "按空间", "2500 - 5000 元 / 空间"],
    ["节点深化专项", "按项", "800 - 2000 元 / 项"],
    ["软装代购服务", "按代购货款", "货款的 10% - 15%"],
    ["专项顾问 / 陪购", "按人天", "3000 - 8000 元 / 人天"],
    ["现场服务超次", "按人次", "1500 - 3000 元 / 人次"],
    ["第三方报审陪同", "按项目", "2000 - 5000 元 / 项目"],
    ["异地差旅", "按人天", "800 - 1500 元 / 人天（不含交通食宿）"],
], [Cm(4.6), Cm(4.4), Cm(6.4)], size=10.5, bold_col0=True)

# ================= 四 =================
h("四、交付与付款")
table([
    ["期次", "付款节点", "比例"],
    ["第一期", "合同签署", "40%"],
    ["第二期", "概念方案确认", "30%"],
    ["第三期", "施工图 / 效果图交付", "20%"],
    ["第四期", "竣工验收", "10%"],
], [Cm(2.2), Cm(8.6), Cm(4.6)], size=10.5)
b("施工图交付前含 3 轮修改；超出部分按 1500 元/轮 或设计费 5% 计收。", size=10.5)
b("甲方应在收到成果后 5 个工作日内反馈修改意见，逾期未反馈视为确认通过。", size=10.5)
b("甲方逾期付款的，乙方有权暂停服务，交付日期相应顺延。", size=10.5)

# ================= 五 =================
h("五、其他说明")
b("① 本报价须经双方签字（盖章）确认后生效，项目专用价格另签《设计费报价确认单》。", size=10.5)
b("② 本报价所载价格属保密信息，甲方不得向项目双方以外的任何人披露。", size=10.5)
b("③ 乙方对甲方的地址、户型图纸及家庭信息负有同等保密义务。", size=10.5)

# ================= 签署 =================
h("六、签署确认")
sig = doc.add_table(rows=2, cols=2)
sig.style = "Table Grid"
sw = [Cm(7.9), Cm(7.9)]
L = ["委托方（甲方）", "（签字）：____________________",
     "（盖章）：", "联系电话：____________________",
     "签署日期：____ 年 __ 月 __ 日"]
R = ["上海境桐设计咨询有限公司", "（盖章）：",
     "法定代表人 / 授权代表：杨博仲", "（签字）：____________________",
     "签署日期：____ 年 __ 月 __ 日"]
for j, col in enumerate((L, R)):
    c = sig.cell(0, j)
    c.width = sw[j]
    r = c.paragraphs[0].add_run(col[0])
    setfont(r, "SimHei", 10.5, bold=True)
    c.paragraphs[0].paragraph_format.space_after = Pt(5)
    for line in col[1:]:
        p = c.add_paragraph()
        rr = p.add_run(line)
        setfont(rr, size=10.5)
        p.paragraph_format.line_spacing = 1.8
        p.paragraph_format.space_before = Pt(4)

fix_table(sig, sw, 16.6)
doc.save(TMP)
try:
    shutil.copyfile(TMP, DESK)
    print("SAVED:", DESK)
except PermissionError:
    alt = os.path.join(os.path.expanduser("~"), "Desktop", NAME.replace(".docx", "-V2.docx"))
    shutil.copyfile(TMP, alt)
    print("LOCKED ->", alt)
print("size", os.path.getsize(TMP))
