# -*- coding: utf-8 -*-
import os, shutil
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx_fix import fix_table

TMP = os.path.join(os.path.expanduser("~"), ".openclaw", "workspace", "设计费报价书（模板）-上海保利世博天悦一期.docx")
OUT = os.path.join(os.path.expanduser("~"), "Desktop", "设计费报价书（模板）-上海保利世博天悦一期.docx")

doc = Document()
st = doc.styles["Normal"]
st.font.name = "SimSun"
st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "SimSun")
st.paragraph_format.line_spacing = 1.5
st.paragraph_format.space_after = Pt(0)

sec = doc.sections[0]
sec.top_margin = Cm(2.4); sec.bottom_margin = Cm(2.4)
sec.left_margin = Cm(2.6); sec.right_margin = Cm(2.6)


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
    return para(text, bold=True, size=12, name="SimHei", before=12, after=6, line=1.4)


def b(text, indent=0.74):
    p = doc.add_paragraph()
    r = p.add_run(text)
    setfont(r)
    p.paragraph_format.left_indent = Cm(indent)
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.5
    return p


def table(rows, widths, header=True, sizes=None):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, row in enumerate(rows):
        for j, txt in enumerate(row):
            c = t.cell(i, j)
            c.width = widths[j]
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.4
            p.paragraph_format.space_before = Pt(2)
            p.paragraph_format.space_after = Pt(2)
            bold = header and i == 0
            r = p.add_run(txt)
            setfont(r, "SimHei" if bold else "SimSun", 10, bold)
            if header and i == 0:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    fix_table(t, widths, 15.8)
    return t


W = [Cm(3.4), Cm(5.6), Cm(3.4), Cm(3.6)]

# ================= 标题 =================
para("设 计 费 报 价 书", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=20,
     name="SimHei", before=10, after=6, line=1.2)
para("（Confidential  Confidential  Confidential）", align=WD_ALIGN_PARAGRAPH.CENTER,
     size=9, name="SimSun", after=14, line=1.2)

table([
    ["项目名称", "上海保利世博天悦一期", "报价编号", "BJ-20250905-S1"],
    ["委托方（甲方）", "陆  【全名】", "出具日期", "2025 年 9 月 8 日"],
    ["报价方（乙方）", "上海境桐设计咨询有限公司", "报价有效期", "自出具之日起 15 日内"],
    ["项目地址", "【上海市 ______ 路 ______ 号】", "主创设计师", "杨博仲"],
], W)

# ================= 一 =================
h("一、项目概况与计费面积口径")
b("1. 计费面积口径：面积以【建筑面积】为准，露台、院子、车位、储藏室及不计容附建"
  "默认不计入，如需计入须另行约定；面积误差在 ±3% 以内不作调整，超出部分按实际超出面积结算。")
b("2. 面积构成：")
table([
    ["部位", "建筑面积（㎡）", "计入计费面积", "说明"],
    ["地上部分", "", "□ 是　□ 否", ""],
    ["B1 地下部分", "", "□ 是　□ 否", ""],
    ["露台 / 院子", "", "□ 是　□ 否", ""],
    ["储藏室 / 车位", "", "□ 是　□ 否", ""],
    ["附建（不计容）", "", "□ 是　□ 否", ""],
    ["合计计费面积", "", "—", ""],
], [Cm(3.4), Cm(3.6), Cm(3.6), Cm(5.4)], header=True)

b("3. 本项目设计范围为：【整体室内设计 / 别墅全案（含 B1 地下空间、软装、庭院景观）】"
  "【请勾选或修改】。")

# ================= 二 =================
h("二、设计服务内容")
para("（一）包含以下服务：", indent=0.74, after=4)
table([
    ["阶段", "服务内容", "交付成果", "备注"],
    ["一、空间规划与概念设计", "现场勘测、需求访谈、功能规划、风格定位、概念方案深化",
     "概念方案 ____ 版、平面布置方案", "含现场勘测 ____ 次"],
    ["二、深化设计", "平面、立面、天花、节点、水电点位、家具布置深化",
     "深化方案图、节点大样", ""],
    ["三、施工图绘制", "全套施工图绘制、图纸内部校审、交付甲方及施工方",
     "施工图 ____ 套（电子版）", "含图纸会审 ____ 次"],
    ["四、效果图表现", "空间效果表现，含 B1 空间全景效果图",
     "效果图 ____ 张", "具体张数与空间见下表"],
    ["五、软装设计", "软装方案、软装清单、家具与灯具选型建议",
     "软装方案册、软装清单", "不含代购代订"],
    ["六、现场服务", "开工交底、节点验收、技术答疑",
     "交底与答疑记录", "含现场 ____ 次"],
    ["七、收尾配合", "竣工验收配合、遗留问题处理",
     "验收配合意见", ""],
], [Cm(3.6), Cm(4.6), Cm(4.0), Cm(3.8)], header=True)

para("", after=4)
para("（二）不包含以下事项（需另行计费或由甲方自行委托）：", indent=0.74, after=4)
table([
    ["不含事项", "说明"],
    ["软装代购、代订、代付", "乙方仅提供选型建议与清单，不承担采购行为"],
    ["第三方专业深化", "橱柜、门窗、暖通空调、智能家居、幕墙等厂家深化图纸"],
    ["施工图审查与专项报审", "消防、节能、审图等由第三方收取的费用及周期"],
    ["结构加固、拆改报批", "涉及建筑主体结构变更的报批与施工"],
    ["异地差旅费用", "上海市以外城市差旅由甲方承担"],
    ["软装落地施工", "乙方不承接软装及施工落地工程"],
    ["效果图的软装实物替换", "实际产品与效果图存在色差、材质差异属正常现象"],
], [Cm(4.2), Cm(11.8)], header=True)

# ================= 三 =================
h("三、效果图交付明细")
table([
    ["序号", "空间名称", "张数", "备注"],
    ["1", "B1 空间（整体全景）", "", ""],
    ["2", "客厅", "", ""],
    ["3", "餐厅", "", ""],
    ["4", "主卧", "", ""],
    ["5", "次卧 / 客房", "", ""],
    ["6", "厨房", "", ""],
    ["7", "楼梯 / 玄关", "", ""],
    ["8", "主卫 / 客卫", "", ""],
    ["9", "庭院 / 露台", "", ""],
    ["合计", "", "", "含 ____ 个空间视角；是否提供 360° 全景panorama：□ 是　□ 否"],
], [Cm(2.0), Cm(5.6), Cm(2.0), Cm(6.4)], header=True)

# ================= 四 =================
h("四、设计费报价")
table([
    ["项目", "计算方式", "金额"],
    ["设计费单价", "人民币 ______ 元 / ㎡", "￥ ____________"],
    ["计费面积", "建筑面积 ______ ㎡", ""],
    ["设计费总价（含税）", "单价 × 面积", "￥ ____________"],
    ["设计费总价（大写）", "—", "＿＿＿＿＿＿＿＿＿＿＿＿＿＿＿"],
    ["其他费用", "【如有：______】", "￥ ____________"],
    ["应付总额", "—", "￥ ____________"],
], [Cm(3.6), Cm(6.4), Cm(6.0)], header=True)
para("注：① 上述单价与总价系双方协商确定之唯一价格，双方各自保留，不作拆分或另行解释；"
     "② 最小起收：室内设计 8 万元／套；③ 报价有效期 15 日，逾期未签署的，乙方有权重新核算。",
     indent=0.74, before=6, size=10)

para("", after=4)
para("付款方式：", indent=0.74, after=4, bold=True)
table([
    ["期次", "付款节点", "比例", "金额", "支付条件"],
    ["第一期", "本报价书及主合同签署", "40%", "￥ ____________", "签署后 ____ 日内"],
    ["第二期", "概念方案确认", "30%", "￥ ____________", "甲方书面确认方案后 ____ 日内"],
    ["第三期", "深化方案 / 施工图交付", "20%", "￥ ____________", "成果交付后 ____ 日内"],
    ["第四期", "竣工验收", "10%", "￥ ____________", "工程完工验收合格后 ____ 日内"],
    ["合计", "—", "100%", "￥ ____________", "—"],
], [Cm(1.8), Cm(4.6), Cm(1.8), Cm(3.4), Cm(4.4)], header=True)
para("甲方逾期付款的，乙方有权暂停服务，交付日期相应顺延；乙方应提前 ____ 日书面催告。",
     indent=0.74, before=6)

# ================= 五 =================
h("五、修改、变更与签证")
b("1. 施工图交付前，乙方提供包含设计变更在内的修改共 3 轮（每轮为一次整体反馈）；"
  "超出部分按 ￥ 1,500 / 轮 或设计费总额 5% 计收，由双方选择其一。")
b("2. 现场施工变更（已确认图纸之外的新增、删减或调整），由甲方书面提出并经双方签署"
  "《设计变更确认单》后实施；单次变更增减设计费 ￥ ______ 或按 ____ 元/㎡ 计收。"
  "未取得双方书面确认的变更，乙方不承担实施义务，亦不承担由此产生的后果。")
b("3. 甲方确认图纸以书面（签样、微信、电子邮件等可留存方式）确认为准；"
  "甲方应在收到成果后 5 个工作日内反馈修改意见，逾期未反馈视为确认通过。")

# ================= 六 =================
h("六、报价有效期与其他")
b("1. 本报价自出具之日起 ____ 日内有效；逾期未签署的，乙方有权重新核算价格及交付日期。")
b("2. 本报价与甲乙双方签订的《上海境桐设计咨询有限公司室内空间规划服务合同》"
  "（编号：EH-20250905-A，以下简称“主合同”）及《保密、承诺协议书》"
  "（编号：EH-20250905-S1）共同构成完整的服务文件；三者约定不一致的，"
  "以签署时间在后的书面文件为准。")
b("3. 本报价书在双方签字（盖章）后生效，仅用于本项目，不得用于其他项目。")

# ================= 七 =================
h("七、保密条款（价格保密）")
b("1. 甲方同意，本报价书所载设计费单价、总价及其构成属于保密信息，"
  "未经乙方事先书面同意，不得向本项目双方以外的任何人以口头、书面、"
  "图片或任何其他方式披露、告知、提供或允许他人知悉，"
  "包括但不限于向其他设计单位、同行客户、媒体及社交平台披露。")
b("2. 乙方对甲方的项目地址、户型图纸、家庭结构、身份信息及安防信息负有同等保密义务，"
  "保密期限至主合同终止后 3 年止，构成商业秘密的信息长期有效。")
b("3. 任何一方违反本条约定的，应在 10 日内改正；逾期未改正的，"
  "违约方应向守约方支付违约金人民币 50,000 元，并赔偿守约方因此遭受的全部损失。")
b("4. 双方在对外宣传、案例发布、参展中使用本项目设计成果的，"
  "须事先书面告知对方使用方式与用途，并依《保密、承诺协议书》第五条、第六条执行。")

# ================= 八 =================
h("八、签署确认")
para("甲乙双方已充分阅读并理解本报价书全部条款，达成一致意见，签署本报价书。",
     indent=0.74, after=8)

sig = doc.add_table(rows=2, cols=2)
sig.style = "Table Grid"
sw = [Cm(7.5), Cm(7.5)]
L = ["委托方（甲方）：陆  【全名】",
     "（签字）：______________________",
     "（盖章）：",
     "身份证号：______________________",
     "联系电话：______________________",
     "签署日期：2025 年 9 月 8 日"]
R = ["报价方（乙方）：上海境桐设计咨询有限公司",
     "（盖章）：",
     "法定代表人（或授权代表）：杨博仲",
     "（签字）：______________________",
     "统一社会信用代码：______________",
     "联系电话：15801735292",
     "地址：上海市闵行区梅陇镇虹梅南路 2588 号 A 座 603 室",
     "签署日期：2025 年 9 月 8 日"]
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

fix_table(sig, sw, 15.8)

# ================= 附页：填写提示 =================
doc.add_page_break()
para("【本页为内部填写提示，正式签署前请整页删除】", align=WD_ALIGN_PARAGRAPH.CENTER,
     bold=True, size=11, name="SimHei", after=10)

para("一、签署前必须填写的空白项", bold=True, name="SimHei", after=4)
table([
    ["位置", "待填内容", "备注"],
    ["首部信息表", "报价编号、出具日期、报价有效期、甲乙方名称、项目地址", "编号与主合同编号成系列即可"],
    ["一、面积口径", "计费口径（建筑/套内）、各部位面积、误差补差单价", "★ 最易埋雷项，B1 务必明确计入与否"],
    ["二、服务内容", "各阶段交付版本数、张数、现场次数", "与实际交付能力对齐"],
    ["三、效果图明细", "各空间张数、合计", "B1 全景是重点承诺，需写清张数"],
    ["四、报价", "单价、面积、总价、大写、付款节点日期与金额", "★ 不要出现“原价/优惠价”"],
    ["五、修改变更", "免费修改轮次、超出计费方式", "不限次数会失控"],
    ["八、签署", "双方签字盖章、统一社会信用代码", "盖章用公司章，非合同章"],
], [Cm(3.6), Cm(7.4), Cm(5.0)], header=True)

para("", after=6)
para("二、三条保命红线", bold=True, name="SimHei", after=4)
b("1. 报价书上只允许出现一个真实价格数字（总价）。任何“标准价/原价/折后价”并列写法，"
  "都会让保密条款失效。")
b("2. 《保密、承诺协议书》原稿中“300㎡以下单价 1650-1860 元/㎡”一句必须删除，"
  "该区间只能留在对外公开版价目表上。")
b("3. 面积口径（尤其 B1 计入与否、附建与车位是否计费）必须写死，"
  "否则面积争议会吃掉全部设计费。")

para("", after=6)
para("三、建议同步留档的文件（均不随报价书给客户）", bold=True, name="SimHei", after=4)
b("1. 对外公开版价目表（标准单价 + 服务清单 + 有效期）——用于对外报价与宣传。")
b("2. 本案成交报价书（本文件）——只写单价×面积=总价，独立编号、独立签署、独立保管。")
b("3. 报价台账——记录成本、工时与实际毛利，仅内部留存，是后续调价的依据。")

doc.save(TMP)
try:
    shutil.copyfile(TMP, OUT)
    print("SAVED:", OUT)
except PermissionError:
    print("LOCKED, temp at:", TMP)
print("size", os.path.getsize(TMP))
