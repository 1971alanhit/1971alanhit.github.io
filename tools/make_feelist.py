# -*- coding: utf-8 -*-
import os, shutil
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn

NAME = "室内设计费报价表（通用版）.docx"
TMP = os.path.join(os.path.expanduser("~"), ".openclaw", "workspace", NAME)
DESK = os.path.join(os.path.expanduser("~"), "Desktop", NAME)

doc = Document()
st = doc.styles["Normal"]
st.font.name = "SimSun"
st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "SimSun")
st.paragraph_format.line_spacing = 1.5
st.paragraph_format.space_after = Pt(0)

sec = doc.sections[0]
sec.top_margin = Cm(2.3); sec.bottom_margin = Cm(2.3)
sec.left_margin = Cm(2.5); sec.right_margin = Cm(2.5)


def setfont(run, name="SimSun", size=10.5, bold=False):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)


def para(text="", align=None, bold=False, size=10.5, name="SimSun",
         indent=0, before=0, after=0, line=1.5):
    p = doc.add_paragraph()
    if text:
        r = p.add_run(text)
        setfont(r, name, size, bold)
    p.paragraph_format.line_spacing = line
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    if indent:
        p.paragraph_format.first_line_indent = Cm(indent)
    if align is not None:
        p.alignment = align
    return p


def h(text):
    return para(text, bold=True, size=12.5, name="SimHei", before=13, after=6, line=1.4)


def b(text, indent=0.74):
    p = doc.add_paragraph()
    r = p.add_run(text)
    setfont(r)
    p.paragraph_format.left_indent = Cm(indent)
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.5
    return p


def table(rows, widths, header=True, size=10, first_col_bold=False):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, txt in enumerate(row):
            c = t.cell(i, j)
            c.width = widths[j]
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.35
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            bold = (header and i == 0) or (first_col_bold and j == 0)
            r = p.add_run(txt)
            setfont(r, "SimHei" if (header and i == 0) else "SimSun", size, bold)
            if header and i == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return t


def note(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    setfont(r, size=9.5)
    p.paragraph_format.line_spacing = 1.35
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(0)
    return p


W3 = [Cm(3.4), Cm(6.1), Cm(6.1)]
W4 = [Cm(2.6), Cm(5.4), Cm(3.6), Cm(3.8)]
W5 = [Cm(2.2), Cm(4.0), Cm(4.6), Cm(2.6), Cm(2.0)]
WC = [Cm(2.6), Cm(5.0), Cm(2.6), Cm(5.4)]

para("室 内 设 计 费 报 价 表", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=21,
     name="SimHei", before=14, after=10, line=1.2)
para("适 用 于 常 规 住 宅 / 别 墅 / 精 装 整 装 设 计 委 托", align=WD_ALIGN_PARAGRAPH.CENTER,
     size=10.5, after=14, line=1.2)

table([
    ["报价单位", "上海境桐设计咨询有限公司", "表册编号", "SD-FEE-2026-01"],
    ["主创设计师", "杨博仲", "版本 / 生效日", "V1.0 ／ ____年__月__日"],
    ["适用范围", "常规住宅、别墅精装整装室内设计", "有效期", "自生效日起 12 个月"],
], WC, header=False, first_col_bold=True)
note("说明：本表为对外通用收费标准，不含任何特定项目信息。具体项目另行签署《设计费报价确认单》，"
     "以确认单载明的价格与服务范围为准。")

h("一、服务分级与适用范围")
table([
    ["等级", "名称", "适用对象", "定位"],
    ["A 级", "精装设计", "毛坯交付、只需解决功能与视觉的业主", "解决“怎么住、怎么好看”"],
    ["B 级", "全案设计", "从户型规划到软装陈设的整体规划", "A 级 + 深化、软装、现场服务"],
    ["C 级", "全案设计 + 软装落地", "追求一次到位、不想自己跑建材市场", "B 级 + 软装代购与陈设"],
    ["D 级", "主创设计 / 私人定制", "大平层、别墅、高端定制、木作与整体家居", "C 级 + 木作与整体家居深化"],
], W4, first_col_bold=True)

para("", after=4)
para("交付物对照：", bold=True, name="SimHei", after=4)
table([
    ["交付内容", "A 级", "B 级", "C 级", "D 级"],
    ["现场勘测与需求访谈", "●", "●", "●", "●"],
    ["功能规划 / 平面布置方案", "●", "●", "●", "●"],
    ["概念方案与风格定位", "●", "●", "●", "●"],
    ["平面 · 立面 · 天花施工图", "●", "●", "●", "●"],
    ["水电点位图", "●", "●", "●", "●"],
    ["节点大样深化", "—", "●", "●", "●"],
    ["效果图", "3 张", "5-8 张", "8-12 张", "按案商定"],
    ["360° 全景效果图", "—", "○", "●", "●"],
    ["软装方案与软装清单", "—", "●", "●", "●"],
    ["家具 / 灯具选型建议", "—", "●", "●", "●"],
    ["现场交底与节点验收", "○", "●", "●", "●"],
    ["软装代购与现场陈设", "—", "—", "●", "●"],
    ["木作 / 整体家居深化", "—", "—", "○", "●"],
    ["全程落地跟进", "—", "○", "●", "●"],
], W5, size=9.5)
note("●＝包含　○＝可选，费用另计　—＝不含")

h("二、设计费收费标准（按计费面积）")
para("计费面积以【建筑面积】为准；别墅的露台、院子、车位、储藏室及不计容附建"
     "【默认不计入】，如需计入须另行约定。", indent=0.74, after=6)
table([
    ["计费面积区间", "参考单价（元/㎡）", "最低设计费", "适用等级", "说明"],
    ["60 ㎡ 以下", "2200 - 2600", "￥ 80,000 起", "B / C / D", "小户型按套核算更划算"],
    ["60 - 100 ㎡", "1900 - 2300", "￥ 80,000 起", "B / C / D", ""],
    ["100 - 150 ㎡", "1750 - 2000", "—", "B / C / D", ""],
    ["150 - 300 ㎡", "1650 - 1860", "—", "B / C / D", "主力区间"],
    ["300 - 500 ㎡", "1450 - 1650", "—", "C / D", "含 B1 等大面积地下空间时适用"],
    ["500 ㎡ 以上", "1250 - 1450", "—", "C / D", ""],
], [Cm(3.2), Cm(3.6), Cm(3.0), Cm(2.6), Cm(4.0)], size=9.5, first_col_bold=True)
note("注：① 表内单价为标准区间，具体项目价格按服务等级、工作量与难度核定；"
     "② 面积误差在 ±3% 以内不作调整，超出部分按实际超出面积结算；"
     "③ B 级服务按上述单价执行，C 级加收 15% - 25%，D 级另行面议；"
     "④ 本表单价不得与项目实际成交价并列出现。")

h("三、附加服务与专项收费")
table([
    ["服务项目", "计费方式", "参考价格", "备注"],
    ["效果图加做", "按张", "￥ 800 - 1,500 / 张", "同风格、同光影延续"],
    ["360° 全景效果图", "按空间", "￥ 2,500 - 5,000 / 空间", ""],
    ["施工图补充套数", "按套", "￥ 1,500 - 3,000 / 套", ""],
    ["节点大样专项深化", "按项", "￥ 800 - 2,000 / 项", "复杂工艺、异形造型"],
    ["软装代购服务", "按代购货款", "货款的 10% - 15%", "含选品、比价、跟单、下单"],
    ["软装代购驻场陈设", "按人天", "￥ 1,500 - 3,000 / 人天", ""],
    ["现场服务超次", "按人次", "￥ 1,500 - 3,000 / 人次", "超出约定次数部分"],
    ["异地差旅", "按人天", "￥ 800 - 1,500 / 人天 + 交通食宿", "上海市外"],
    ["第三方报审陪同", "按项目", "￥ 2,000 - 5,000 / 项目", "不含第三方收取的费用"],
    ["专项顾问 / 陪购", "按人天", "￥ 3,000 - 8,000 / 人天", "含材料、橱柜、门窗等专项"],
    ["设计师现场驻场", "按项目", "另行报价", "长期驻场或监理性质服务"],
], [Cm(4.4), Cm(2.6), Cm(5.0), Cm(4.4)], size=9.5, first_col_bold=True)

h("四、各阶段工作量参考（内部核算用）")
table([
    ["阶段", "主要工作", "参考工期 / 人天", "交付确认节点"],
    ["现场勘测与需求访谈", "量房、拍照、沟通需求、家庭结构梳理", "1 - 2 人天", "需求确认单"],
    ["功能规划与平面方案", "动线、格局、采光、收纳分析，2 - 3 轮比稿", "3 - 5 人天", "平面方案确认"],
    ["概念方案与风格定位", "风格演绎、材质基调、灯光氛围", "3 - 5 人天", "概念方案确认"],
    ["深化设计", "立面、天花、家具布置、节点大样", "5 - 8 人天", "深化方案确认"],
    ["施工图绘制", "全套施工图、内部校审、图纸会审", "8 - 12 人天", "施工图交付签收"],
    ["效果图表现", "建模、材质灯光、渲染、修图", "3 - 6 人天", "效果图交付确认"],
    ["软装方案与清单", "软装风格、选品、清单报价", "2 - 4 人天", "软装方案确认"],
    ["现场服务", "开工交底、节点验收、技术答疑", "按节点，每次 0.5 - 1 天", "现场服务记录"],
    ["收尾配合", "竣工验收、遗留问题处理", "1 - 2 人天", "验收确认"],
], [Cm(4.0), Cm(5.2), Cm(3.2), Cm(4.0)], size=9.5, first_col_bold=True)
note("工期按 150 - 300 ㎡ 常规住宅估算；效果图部分由外部协作团队完成时，"
     "协作成本已含在设计费内。")

h("五、付款节点")
table([
    ["期次", "付款节点", "比例", "支付条件"],
    ["第一期", "合同签署", "40%", "签署后 7 日内支付"],
    ["第二期", "概念方案确认", "30%", "甲方书面确认后 7 日内支付"],
    ["第三期", "深化方案 / 施工图交付", "20%", "成果交付后 7 日内支付"],
    ["第四期", "竣工验收", "10%", "工程完工验收合格后 7 日内支付"],
], [Cm(1.8), Cm(5.2), Cm(1.8), Cm(7.8)], size=10)

h("六、修改、变更与签证")
b("1. 免费修改：施工图交付前提供含设计变更在内的修改共 3 轮（每轮为一次整体反馈）；"
  "超出部分按 ￥ ______ / 轮 或设计费总额 ______ % 计收，由双方选择其一。")
b("2. 现场变更：已确认图纸之外的新增、删减或调整，须经甲乙双方签署《设计变更确认单》后实施；"
  "变更费按 □ 单次 ￥ ______　□ ____ 元/㎡ 结算。")
b("3. 成果确认：甲方收到成果后 5 个工作日内未提出书面修改意见的，视为确认通过；"
  "逾期未反馈造成的返工与工期延误由甲方承担。")
b("4. 工期顺延：甲方确认延迟、资料提供延迟或第三方审批延误的，交付日期相应顺延。")

h("七、报价有效期与价格说明")
b("1. 本表自生效之日起 12 个月内有效；超过有效期或遇设计服务范围重大调整的，"
  "价格可重新核定。")
b("2. 具体项目的设计费以双方签署的《设计费报价确认单》为准；"
  "确认单载明的单价与总价系该项目的唯一价格，双方各自保留，不得拆分或另行解释。")
b("3. 甲方不得将确认单载明的价格信息向项目双方以外的任何人以口头、书面、"
  "图片或任何其他方式披露，包括向其他设计单位、同行客户、媒体及社交平台。")
b("4. 乙方对甲方的项目地址、户型图纸、家庭结构、身份信息及安防信息负有同等保密义务。")

doc.add_page_break()
para("附  页 ： 项 目 专 用 填 写 页", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True,
     size=14, name="SimHei", after=4, line=1.3)
para("（每个项目填一份，随《设计费报价确认单》一并签署）", align=WD_ALIGN_PARAGRAPH.CENTER,
     size=10, after=12)

h("A. 项目基本信息")
table([
    ["项目名称", "", "项目地址", ""],
    ["委托方（甲方）", "", "受托方（乙方）", "上海境桐设计咨询有限公司"],
    ["主创设计师", "杨博仲", "协同设计师", ""],
    ["服务等级", "□ A　□ B　□ C　□ D", "合同编号", ""],
    ["勘测日期", "", "预计交付周期", ""],
], W4, header=False, first_col_bold=True)

h("B. 计费面积")
table([
    ["部位", "建筑面积（㎡）", "计入计费", "备注"],
    ["地上", "", "□ 是 □ 否", ""],
    ["地下 / B1", "", "□ 是 □ 否", ""],
    ["露台 / 院子", "", "□ 是 □ 否", ""],
    ["储藏室 / 车位", "", "□ 是 □ 否", ""],
    ["附建（不计容）", "", "□ 是 □ 否", ""],
    ["合计计费面积", "", "—", ""],
], W4, size=9.5)

h("C. 本项目报价")
table([
    ["项目", "计算方式", "金额"],
    ["设计费单价", "￥ ______ 元 / ㎡", "￥ ____________"],
    ["计费面积", "______ ㎡", ""],
    ["设计费总价", "单价 × 面积", "￥ ____________"],
    ["大写", "—", "＿＿＿＿＿＿＿＿＿＿＿＿"],
    ["附加服务费", "见第三节", "￥ ____________"],
    ["应付总额", "—", "￥ ____________"],
], W3, size=10)

h("D. 交付与付款")
table([
    ["期次", "节点", "比例", "金额", "计划日期"],
    ["第一期", "合同签署", "40%", "￥ ____________", ""],
    ["第二期", "概念方案确认", "30%", "￥ ____________", ""],
    ["第三期", "施工图交付", "20%", "￥ ____________", ""],
    ["第四期", "竣工验收", "10%", "￥ ____________", ""],
], [Cm(1.8), Cm(4.4), Cm(1.6), Cm(3.4), Cm(5.4)], size=9.5)

h("E. 双方签署")
sig = doc.add_table(rows=2, cols=2)
sig.style = "Table Grid"
sw = [Cm(7.5), Cm(7.5)]
L = ["委托方（甲方）：", "（签字）：______________________",
     "（盖章）：", "身份证号：______________________",
     "联系电话：______________________", "签署日期：____ 年 __ 月 __ 日"]
R = ["受托方（乙方）：上海境桐设计咨询有限公司", "（盖章）：",
     "法定代表人 / 授权代表：杨博仲", "（签字）：______________________",
     "统一社会信用代码：______________", "签署日期：____ 年 __ 月 __ 日"]
for j, col in enumerate((L, R)):
    c = sig.cell(0, j)
    c.width = sw[j]
    r = c.paragraphs[0].add_run(col[0])
    setfont(r, "SimHei", 10.5, bold=True)
    c.paragraphs[0].paragraph_format.space_after = Pt(4)
    for line in col[1:]:
        p = c.add_paragraph()
        rr = p.add_run(line)
        setfont(rr, size=10.5)
        p.paragraph_format.line_spacing = 1.9
        p.paragraph_format.space_before = Pt(3)

para("", after=10)
note("本填写页与《设计费报价确认单》配套使用，一式两份，双方各执一份，"
     "与合同具有同等法律效力。")

doc.save(TMP)
try:
    shutil.copyfile(TMP, DESK)
    print("SAVED:", DESK)
except PermissionError:
    alt = os.path.join(os.path.expanduser("~"), "Desktop", "室内设计费报价表（通用版）-V1.1.docx")
    shutil.copyfile(TMP, alt)
    print("LOCKED, saved as:", alt)
print("size", os.path.getsize(TMP))
