# -*- coding: utf-8 -*-
import os, shutil
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx_fix import fix_table

NAME = "空间设计服务流程（正式版）.docx"
TMP = os.path.join(os.path.expanduser("~"), ".openclaw", "workspace", NAME)
DESK = os.path.join(os.path.expanduser("~"), "Desktop", NAME)

INK = RGBColor(0x2B, 0x2B, 0x2B)
GREY = RGBColor(0x77, 0x77, 0x77)
ACCENT = "EFE9E2"
SOFT = "F7F4F1"

doc = Document()
st = doc.styles["Normal"]
st.font.name = "SimSun"
st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "SimSun")
st.paragraph_format.line_spacing = 1.55
st.paragraph_format.space_after = Pt(0)

sec = doc.sections[0]
sec.top_margin = Cm(2.2); sec.bottom_margin = Cm(2.0)
sec.left_margin = Cm(2.3); sec.right_margin = Cm(2.3)


def setfont(run, name="SimSun", size=10.5, bold=False, color=INK):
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


def rule(p, color="C9BFB4", size=8):
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bt = OxmlElement("w:bottom")
    bt.set(qn("w:val"), "single")
    bt.set(qn("w:sz"), str(size))
    bt.set(qn("w:space"), "3")
    bt.set(qn("w:color"), color)
    pbdr.append(bt)
    pPr.append(pbdr)


def para(text="", align=None, bold=False, size=10.5, name="SimSun", color=INK,
         indent=0, before=0, after=0, line=1.55):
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


def h(text, sub=None):
    p = para(text, bold=True, size=13, name="SimHei", before=16, after=4)
    rule(p)
    if sub:
        para(sub, size=9.5, color=GREY, after=7)
    return p


def h2(text):
    return para(text, bold=True, size=11, name="SimHei", before=10, after=4)


def b(text, size=10.5, color=INK, indent=0.74, before=2):
    p = doc.add_paragraph()
    r = p.add_run(text)
    setfont(r, size=size, color=color)
    p.paragraph_format.left_indent = Cm(indent)
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.55
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(before)
    return p


def note(text):
    return para(text, size=9.5, color=GREY, before=4, after=0, line=1.4)


def num(text, size=10.5, color=INK, left=1.15, hang=0.41):
    p = doc.add_paragraph()
    r = p.add_run(text)
    setfont(r, size=size, color=color)
    p.paragraph_format.left_indent = Cm(left)
    p.paragraph_format.first_line_indent = Cm(-hang)
    p.paragraph_format.line_spacing = 1.55
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(2)
    return p


def table(rows, widths, size=10, head_fill=ACCENT, bold_col0=False, align_center_cols=()):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, txt in enumerate(row):
            c = t.cell(i, j)
            c.width = widths[j]
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.4
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            if i == 0:
                shade(c, head_fill)
            elif i % 2 == 0:
                shade(c, SOFT)
            r = p.add_run(txt)
            setfont(r, "SimHei" if i == 0 else "SimSun", size,
                    bold=(i == 0 or (bold_col0 and j == 0)))
            if i == 0 or j in align_center_cols:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fix_table(t, widths, 16.4)
    return t


def footer_pagenum():
    p = sec.footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r = p.add_run("杨博仲设计事务所　·　幽境沐桐设计工作室　|　空间设计服务流程 V1.0　|　第 ")
    setfont(r, size=8.5, color=GREY)
    fld = OxmlElement("w:fldSimple")
    fld.set(qn("w:instr"), "PAGE")
    r2 = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    sz = OxmlElement("w:sz"); sz.set(qn("w:val"), "17"); rpr.append(sz)
    r2.append(rpr)
    t = OxmlElement("w:t"); t.text = "1"; r2.append(t)
    fld.append(r2)
    p._p.append(fld)
    r3 = p.add_run(" 页")
    setfont(r3, size=8.5, color=GREY)


# ==================== 封面 ====================
para("空 间 设 计 服 务 流 程", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=24,
     name="SimHei", before=40, after=6, line=1.2)
para("从 初次咨询 到 竣工落地", align=WD_ALIGN_PARAGRAPH.CENTER, size=12,
     color=GREY, after=10, line=1.2)
p = para("", align=WD_ALIGN_PARAGRAPH.CENTER, after=16)
rule(p, color="8C8C8C", size=6)

para("杨博仲设计事务所　·　幽境沐桐设计工作室", align=WD_ALIGN_PARAGRAPH.CENTER,
     bold=True, size=12, name="SimHei", after=4)
para("上 海　—　台 北", align=WD_ALIGN_PARAGRAPH.CENTER, size=10.5, color=GREY, after=30)

table([
    ["文件性质", "对外正式版", "版本", "V1.0"],
    ["适用对象", "首次委托的业主", "发布日期", "2026 年 03 月"],
    ["服务内容", "室内 · 软装 · 灯光 · 花园设计", "主创设计", "杨博仲"],
], [Cm(3.2), Cm(5.6), Cm(2.6), Cm(4.2)], size=10, bold_col0=True)

para("", after=20)
para("本文件用于说明我方的工作方式与协作流程，帮助您在正式签约前充分了解设计服务的"
     "内容、节奏与彼此的分工。", size=10.5, color=GREY, align=WD_ALIGN_PARAGRAPH.JUSTIFY,
     indent=0.74)

doc.add_page_break()

# ==================== 一 ====================
h("一、我们的服务方式", "四个原则，贯穿整个项目")

table([
    ["原则", "含义"],
    ["主创直管", "方案与施工图由主创设计师本人主导完成，不假手外包；"
                 "协同设计师由工作室统一组织并对其工作质量负责。"],
    ["先谈需求，后谈设计", "签约前完成需求访谈与现场勘察，把生活方式、家庭结构与预算"
                          "讲清楚，再动手做方案。"],
    ["节点透明", "每个阶段有明确的交付物与确认节点，"
                 "您清楚此刻在做什么、交付什么、下一步需要您做什么。"],
    ["落地为本", "设计不止于图纸。施工交底、节点验收与现场答疑贯穿始终，"
                "直到作品真正立起来。"],
], [Cm(3.0), Cm(12.6)], size=10, bold_col0=True)

# ==================== 二 ====================
h("二、服务类型", "可单项委托，也可组合为全案")

table([
    ["服务", "工作内容", "主要交付"],
    ["室内设计", "现场勘测、平面规划、风格定位、深化设计、"
                "平面/立面/天花施工图、水电点位图、节点大样",
     "全案施工图、效果图"],
    ["软装设计", "软装风格定位、家具与灯具选型、软装方案、"
                "饰品配置与软装清单",
     "软装方案、软装清单"],
    ["灯光设计", "灯光场景规划、灯具选型与布置、色温与氛围控制、现场调试指导",
     "灯光布置图、灯具清单"],
    ["花园设计", "花园风格定位、种植与铺装规划、园路与休憩节点设计、景观表现",
     "花园方案图、景观效果图"],
], [Cm(2.4), Cm(8.2), Cm(5.0)], size=10, bold_col0=True)

note("以上为服务范围概述，具体服务深度、交付数量与费用依项目面积与难度另行确认，"
     "以《设计费报价确认单》为准。")

# ==================== 三 ====================
h("三、总体流程", "七大阶段，一份可追踪的时间表")

para("咨询与签约　▸　空间规划　▸　概念方案　▸　深化设计　▸　施工图　▸　"
     "软装 · 灯光 · 花园　▸　施工配合与落地",
     bold=True, size=11, name="SimHei", align=WD_ALIGN_PARAGRAPH.CENTER,
     before=6, after=8, line=1.6)

table([
    ["阶段", "阶段名称", "主要工作", "阶段成果", "参考周期"],
    ["一", "咨询与签约", "需求访谈、服务类型匹配、报价与档期、"
                        "现场勘测、签订设计服务合同",
     "设计服务合同、原始户型图", "2 - 4 周"],
    ["二", "空间规划", "原始户型绘制、动线与采光分析、生活方式调研、"
                      "收纳规划、初版平面方案与研讨",
     "平面方案（2-3 轮优化后确认）", "3 - 4 周"],
    ["三", "概念方案", "风格意向互提与汇整、概念方案、材质与灯光基调、"
                      "概念效果图",
     "概念方案、概念效果图", "3 - 4 周"],
    ["四", "深化设计", "立面、天花、家具布置、水电点位、节点大样深化",
     "深化方案图、节点大样", "4 - 6 周"],
    ["五", "施工图绘制", "全套施工图绘制、内部校审、图纸会审与交底",
     "全案施工图（电子版）", "6 - 10 周"],
    ["六", "软装 · 灯光 · 花园", "软装方案与清单、灯光布置图、花园方案与效果图",
     "软装清单、灯具清单、花园效果图", "4 - 6 周（可并行）"],
    ["七", "施工配合与落地", "开工交底、节点验收、现场技术答疑、竣工验收配合",
     "交底与验收记录", "随施工进度"],
], [Cm(1.2), Cm(2.8), Cm(5.4), Cm(3.4), Cm(2.8)], size=9.5,
    align_center_cols=(0, 4))
note("周期以 250 - 400 ㎡ 常规住宅 / 别墅精装整装为参考，实际依方案确认速度、"
     "现场条件与您方决策节奏调整；阶段五与阶段六可并行推进。")

# ==================== 四 ====================
h("四、各阶段详述")

stages = [
    ("阶段一　咨询与签约", [
        "线上或线下沟通，先听您讲需求：家庭结构、生活习惯、风格偏好、预算范围与计划工期。",
        "匹配服务类型，出具初步报价，预留设计档期（档期一经确认即锁定）。",
        "确定房屋现场勘测时间；如尚未交屋，我们将向开发商索取 CAD 原始建筑图"
        "（平面图与建筑立面图），以便提前启动规划。",
        "现场精确勘测：量房、记录管线与结构、拍照留档、绘制原始户型平面图。",
        "建立专属设计沟通群，统筹设计需求与后续进度。",
        "签订设计服务合同，首期设计款到位后正式进入设计。",
    ]),
    ("阶段二　空间规划与平面方案", [
        "生活方式调研：梳理您一家的作息、收纳习惯、访客与照护需求。",
        "绘制原始户型平面图，作为后续所有图纸的基准底图。",
        "制作初版平面方案，完成户型研讨与优化，通常进行 2 - 3 轮。",
        "同步制定收纳方案与动线优化，保证每一寸面积都有明确用途。",
        "双方互提风格意向图片，由设计方汇整为统一的设计方向。",
        "平面方案确认后，进入概念方案阶段。",
    ]),
    ("阶段三　概念方案与风格方向", [
        "建立 3D 模型，确立空间比例、材质基调与灯光氛围。",
        "确认材质、灯光与细节方向，形成完整的设计概念。",
        "示意概念效果图表现，帮助您直观看到家的样子。",
        "概念方案确认后进入深化设计。",
    ]),
    ("阶段四　深化设计", [
        "深化平面、立面、天花与家具布置，解决施工层面的具体问题。",
        "确认水电点位与设备位置，与您和施工方提前对齐。",
        "完成节点大样，明确收口、材质交接等做法。",
    ]),
    ("阶段五　施工图绘制", [
        "绘制整体空间平面系统施工图、立面系统施工图、水电节点定位图。",
        "全套图纸内部校审，确保尺寸、标注与系统对接无误。",
        "进行图纸会审，与您及施工方逐张讲解并解答疑问。",
        "交付全套施工图电子版，用于施工与预算核算。",
    ]),
    ("阶段六　软装 · 灯光 · 花园", [
        "软装：搭配家具、软装饰品与灯具，出具软装清单与家具饰品选型建议。",
        "灯光：出具灯光布置图与灯具清单，现场调试由我方现场服务覆盖。",
        "花园：完成花园方案与景观效果图，园路、种植与铺装同步深化。",
    ]),
    ("阶段七　施工配合与落地", [
        "开工交底：向施工方讲解设计意图与关键节点做法。",
        "节点验收：重要节点到场确认，发现偏差及时纠正。",
        "现场答疑：施工中的落地问题，由主创与对应设计师在 48 小时内答复。",
        "竣工验收配合：协助处理遗留问题，完成作品交付。",
    ]),
]
for title, items in stages:
    h2(title)
    for i, it in enumerate(items, 1):
        num("%d. %s" % (i, it))

# ==================== 五 ====================
h("五、沟通与确认机制", "让每一步都有据可依")

table([
    ["机制", "内容"],
    ["专属沟通群", "签约后建立项目专属沟通群，方案、图纸与进度统一在群内交付与留痕。"],
    ["确认方式", "以书面确认（签字、微信或邮件等可留存方式）为准，"
                "避免口头理解偏差。"],
    ["反馈时限", "您方收到成果后 5 个工作日内提出修改意见；"
                "逾期未反馈的，视为该节点确认通过，流程自动进入下一阶段。"],
    ["修改轮次", "施工图交付前包含 3 轮修改，每轮为一次整体反馈。"],
    ["现场响应", "施工过程中的落地问题，我方在收到通知后 48 小时内答复。"],
    ["档期管理", "确认档期后即锁定排期，节点交付日期同步排定并对您公开。"],
], [Cm(3.0), Cm(12.6)], size=10, bold_col0=True)

# ==================== 六 ====================
h("六、交付成果清单")

table([
    ["阶段", "交付文件"],
    ["空间规划", "原始户型平面图、平面布置方案、收纳与动线分析说明"],
    ["概念方案", "概念方案图、风格意向汇整、材质与灯光基调说明"],
    ["效果图", "概念效果图、深化效果图、360° 全景效果图（按项目确定）"],
    ["深化设计", "深化平面、立面、天花图、家具布置图、节点大样、水电点位图"],
    ["施工图", "全套施工图（平面系统、立面系统、水电节点定位）"],
    ["软装", "软装方案、家具饰品清单、灯具清单"],
    ["灯光", "灯光布置图、灯具选型与色温说明"],
    ["花园", "花园方案图、种植与铺装平面、景观效果图"],
    ["现场服务", "开工交底记录、节点验收记录、竣工验收配合意见"],
], [Cm(2.8), Cm(12.8)], size=10, bold_col0=True)

# ==================== 七 ====================
h("七、服务边界", "为避免误会，以下事项不在设计服务范围内")

b("1. 第三方专业深化：橱柜、门窗、暖通空调、智能家居、幕墙等由厂家完成的深化图纸。", indent=0.74)
b("2. 施工图审查与专项报审：消防、节能、审图等由第三方收取的费用及相应周期。", indent=0.74)
b("3. 主体结构变更：涉及承重结构加固或拆改的报批与施工。", indent=0.74)
b("4. 异地差旅：上海市外项目产生的差旅费用。", indent=0.74)
b("5. 软装与施工落地施工：我方提供设计方案与选型建议，施工与采购由您或另行委托方执行。", indent=0.74)
b("6. 效果图为表现性成果，实际产品的色差与材质差异属正常现象，最终以实物为准。", indent=0.74)
note("如需我方承担上述部分服务（如软装代购、报审陪同等），将另行报价并签署确认。")

# ==================== 八 ====================
h("八、费用与合同")

b("1. 设计费按项目的计费面积与服务范围核定，具体价格以双方签署的《设计费报价确认单》"
  "为准，其中载明的单价与总价即为该项目的最终价格。")
b("2. 付款节点：合同签署 40%　·　方案确认 30%　·　施工图与效果图交付 20%　·　"
  "竣工验收 10%。")
b("3. 面积以建筑面积计费；露台、院子、车位、储藏室及不计容附建默认不计入，"
  "如需计入另行约定。面积误差在 ±3% 以内不作调整。")
b("4. 现场变更须经双方签署《设计变更确认单》后实施，变更费用另行计算。")
b("5. 本项目设计作品的著作权归主创设计师本人所有，您方享有本项目空间内的完整使用权；"
  "我方在宣传、出版与参展中使用作品时将事先告知，并署名主创设计师姓名。")

# ==================== 九 ====================
h("九、如何开始", "四步，篇幅不长")

table([
    ["步骤", "您需要做的事", "我方产出"],
    ["第一步\n需求自述", "填写《生活方式调研表》，约 30 分钟，"
     "把家里人的习惯、需求和不能妥协的地方写下来。", "接收调研表"],
    ["第二步\n需求面谈", "约 1.5 小时，在工地或工作室均可，"
     "我们会实地查看房屋条件并逐条确认您的答案。", "《需求摘要》与设计方向初判"],
    ["第三步\n方案比选", "确认平面方案与风格方向（此阶段不做深化施工图，"
     "避免方向偏差造成的返工）。", "平面布置方案与风格意向"],
    ["第四步\n签约启动", "确认设计范围与价格，签署《设计费报价书》及"
     "《保密、承诺协议书》，首期款到账后正式启动。", "全套设计文件与现场服务"],
], [Cm(2.6), Cm(8.4), Cm(5.4)], size=10, bold_col0=True)

para("", after=10)
h2("常见问题")

table([
    ["问题", "解答"],
    ["还没交房，可以先做设计吗？",
     "可以。概念方案与平面布局可先行，待交房后现场复核尺寸与实际条件再进入深化，"
     "避免图纸与现场脱节。"],
    ["设计费从什么时候开始计算？",
     "合同签署并支付首期款后正式开始计时，方案阶段的工作量已在报价中列明。"],
    ["中途改变风格或需求怎么办？",
     "每个阶段设有明确的确认节点。节点确认后再做方向性调整，将按设计变更处理，"
     "这是为了让前面的工作不白做。"],
    ["软装、灯光、花园必须一起委托吗？",
     "不需要。四类服务可独立委托、单独计价，也可组合为套餐。您可先做室内，"
     "后期再决定是否延伸。"],
    ["要等家具家电定下来才能开始吗？",
     "不需要。平面方案确定后再提供家电与家具清单反而更准确，"
     "我们会在平面阶段就预留好常见的设备位置。"],
    ["设计完成后如何与施工方对接？",
     "我方提供全套施工图与节点大样，并参与开工交底与关键节点验收，"
     "施工过程中提供落地问题答复。"],
    ["可以指定由某位设计师全程负责吗？",
     "主创设计师全程主责总设计，施工图、软装各配专人，联系方式见文末。"],
    ["服务范围包含上海以外的项目吗？",
     "可以承接，上海市内全程现场服务；上海市外项目差旅费用另计，需另行面谈确认。"],
], [Cm(5.0), Cm(11.4)], size=10, bold_col0=True)

# ==================== 十 ====================
doc.add_page_break()
h("十、联系我们", "感谢您看完这份流程")

h2("三项服务承诺")
b("1. 全程主创负责。主创设计师从头跟到尾，不转包、不随意换人，"
  "您始终知道找的是谁。", indent=0.74)
b("2. 节点留痕。每个阶段有明确的成果与确认记录，方案未确认不进入下一阶段，"
  "避免返工与责任不清。", indent=0.74)
b("3. 落地有人管。施工过程中遇到落地问题，48 小时内答复；"
  "开工交底与关键节点验收我方均到场。", indent=0.74)

para("", after=6)
h2("下一步")
b("1. 填写《生活方式调研表》，可直接在本套文件中打印填写，也欢迎微信直接回复；", indent=0.74)
b("2. 预约需求面谈，在工地或工作室均可，约 1.5 小时；", indent=0.74)
b("3. 我们在收到调研表后 3 个工作日内，与您确认《需求摘要》与初步设计方向。", indent=0.74)
para("本文件为服务流程说明，不含具体价格；实际服务范围与价格以双方签署的"
     "《设计费报价书》及《设计费报价确认单》为准。正式合作前，双方将另行签署"
     "《保密、承诺协议书》。", indent=0.74, size=9.5, color=GREY, after=10)

table([
    ["主创设计师", "杨博仲"],
    ["所属机构", "杨博仲设计事务所　·　幽境沐桐设计工作室"],
    ["联系电话", "15801735292"],
    ["工作室地址", "上海市闵行区梅陇镇虹梅南路 2588 号 A 座 603 室"],
    ["邮政编码", "201108"],
    ["服务城市", "上海　·　台北"],
], [Cm(3.2), Cm(12.4)], size=10, bold_col0=True)

para("", after=14)
p = para("", align=WD_ALIGN_PARAGRAPH.CENTER, after=6)
rule(p, color="C9BFB4")
para("杨博仲设计事务所　·　幽境沐桐设计工作室", align=WD_ALIGN_PARAGRAPH.CENTER,
     bold=True, size=10.5, name="SimHei", after=3)
para("2026", align=WD_ALIGN_PARAGRAPH.CENTER, size=9.5, color=GREY, after=0)

footer_pagenum()
doc.save(TMP)
try:
    shutil.copyfile(TMP, DESK)
    print("SAVED:", DESK)
except PermissionError:
    print("LOCKED, temp at:", TMP)
print("size", os.path.getsize(TMP))
