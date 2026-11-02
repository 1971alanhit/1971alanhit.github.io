# -*- coding: utf-8 -*-
import os, shutil
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement
from docx_fix import fix_table

NAME = "保密承诺协议书（修订稿）-EH-20250905-S1.docx"
TMP = os.path.join(os.path.expanduser("~"), ".openclaw", "workspace", NAME)
OUT = os.path.join(os.path.expanduser("~"), "Desktop", NAME)

doc = Document()

# ---------- 基础样式 ----------
st = doc.styles["Normal"]
st.font.name = "SimSun"
st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "SimSun")
pf = st.paragraph_format
pf.line_spacing = 1.5
pf.space_after = Pt(0)

sec = doc.sections[0]
sec.top_margin = Cm(2.5); sec.bottom_margin = Cm(2.5)
sec.left_margin = Cm(2.6); sec.right_margin = Cm(2.6)


def setfont(run, name="SimSun", size=10.5, bold=False):
    run.font.name = name
    run.font.size = Pt(size)
    run.font.bold = bold
    run._element.rPr.rFonts.set(qn("w:eastAsia"), name)


def para(text="", align=None, bold=False, size=10.5, name="SimSun",
         first_indent=0.0, space_before=0, space_after=0, line=1.5, style=None):
    p = doc.add_paragraph(style=style)
    if text:
        r = p.add_run(text)
        setfont(r, name, size, bold)
    p.paragraph_format.line_spacing = line
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    if first_indent:
        p.paragraph_format.first_line_indent = Cm(first_indent)
    if align is not None:
        p.alignment = align
    return p


def heading(text):
    return para(text, bold=True, size=12, name="SimHei",
                space_before=12, space_after=6, line=1.4)


def body(text, indent=True):
    return para(text, first_indent=0.74 if indent else 0)


def body_bullet(text):
    p = doc.add_paragraph()
    r = p.add_run(text)
    setfont(r)
    p.paragraph_format.left_indent = Cm(0.74)
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.5
    return p


# ---------- 标题 ----------
para("保 密 、 承 诺 协 议 书", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=18, name="SimHei",
     space_before=24, space_after=18, line=1.2)

# ---------- 首部信息表 ----------
info = [
    ("项目名称", "上海保利世博天悦一期"),
    ("协议编号", "EH-20250905-S1（与主合同 EH-20250905-A 配套）"),
    ("委托方（甲方）", "陆  【请填写全名】"),
    ("受托方（乙方）", "上海境桐设计咨询有限公司"),
    ("签订日期", "2025 年 9 月 8 日"),
]
t = doc.add_table(rows=len(info), cols=2)
t.style = "Table Grid"
t.alignment = WD_TABLE_ALIGNMENT.CENTER
for i, (k, v) in enumerate(info):
    for j, txt in enumerate((k, v)):
        c = t.cell(i, j)
        c.width = Cm(3.6 if j == 0 else 11.4)
        p = c.paragraphs[0]
        p.paragraph_format.line_spacing = 1.4
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(txt)
        setfont(r, "SimHei" if j == 0 else "SimSun", 10.5, bold=(j == 0))

fix_table(t, [Cm(3.6), Cm(11.4)], 15.8)
para("", space_before=6)

# ---------- 主体信息表 ----------
para("双方基本信息", bold=True, size=12, name="SimHei", space_before=6, space_after=6)
base = [
    ("项目", "甲方", "乙方"),
    ("名称", "陆  【请填写全名】", "上海境桐设计咨询有限公司"),
    ("证件号码", "身份证号：_______________", "统一社会信用代码：_______________"),
    ("住所地", "【请填写完整地址，用于争议管辖】", "上海市闵行区梅陇镇虹梅南路 2588 号 A 座 603 室"),
    ("邮政编码", "__________", "201108"),
    ("联系电话", "_______________", "15801735292"),
    ("联系邮箱", "_______________", "_______________"),
    ("代表人", "签字：__________", "法定代表人：杨博仲"),
]
tb = doc.add_table(rows=len(base), cols=3)
tb.style = "Table Grid"
widths = [Cm(2.8), Cm(6.1), Cm(6.1)]
for i, row in enumerate(base):
    for j, txt in enumerate(row):
        c = tb.cell(i, j)
        c.width = widths[j]
        p = c.paragraphs[0]
        p.paragraph_format.line_spacing = 1.4
        p.paragraph_format.space_before = Pt(2)
        p.paragraph_format.space_after = Pt(2)
        r = p.add_run(txt)
        setfont(r, "SimHei" if i == 0 or j == 0 else "SimSun", 10.5, bold=(i == 0 or j == 0))
        if i == 0:
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
fix_table(tb, widths, 15.8)

para("", space_before=10)

# ---------- 引言 ----------
body("依据甲乙双方签订的《上海境桐设计咨询有限公司室内空间规划服务合同》"
     "（编号：EH-20250905-A，以下简称“主合同”）及相关附件，双方友好协商，"
     "就本项目的设计主导、成果交付、售后配合、作品使用、知识产权及保密事项，"
     "达成如下补充条款，本协议经双方签字（盖章）后独立生效。")

# ---------- 一 ----------
heading("一、定义与文件依据")
body_bullet("1.1 “主合同”指甲乙双方于【____年__月__日】签订的《上海境桐设计咨询有限公司"
            "室内空间规划服务合同》（编号：EH-20250905-A）及其全部附件；"
            "合同全称以双方实际签署文本为准。")
body_bullet("1.2 “设计作品”指乙方为本项目完成的设计方案、设计图纸、效果图、软装方案及"
            "与之相关的全部创作成果。")
body_bullet("1.3 “保密信息”指一方以书面、口头、电子或其他形式向另一方披露的、"
            "尚未公开且具有商业价值的信息，包括但不限于设计费金额与优惠、报价、图纸、"
            "方案、效果图、施工资料、甲方住宅地址、户型信息、家庭信息及身份信息。")
body_bullet("1.4 本协议为主合同的补充协议，与主合同具有同等法律效力；本协议约定与主合同"
            "约定不一致的，以本协议为准。")
body_bullet("1.5 本项目的设计费标准、付款节点、免费修改轮次及变更计费方式，"
            "以甲乙双方另行签署的《设计费报价确认单》（编号：BJ-20250905-S1）为准；"
            "本协议不载明任何具体价格。")

# ---------- 二 ----------
heading("二、设计主导与项目组织（乙方承诺）")
body_bullet("2.1 乙方承诺由主创设计师杨博仲先生担任本项目主持总设计师，主导本项目的设计创意、"
            "方案深化与设计效果的整体把控，未经甲方书面同意，乙方不得将上述核心设计工作转包、"
            "分包或以任何形式交由第三方完成。")
body_bullet("2.2 施工图绘制及软装执行工作，由乙方组织协同工作小组完成并指派具体执行人员；"
            "乙方对其自行组织的工作小组的行为向甲方承担全部责任，不因人员指派而免除。"
            "（项目执行人员：软装设计执行——张艳琴；施工图绘制——董延文。）")
body_bullet("2.3 乙方人员发生变更的，应提前 5 日书面告知甲方，并保证接替人员的专业能力"
            "不低于原人员；未经甲方书面同意更换主创设计师的，视为违反本条。")
body_bullet("2.4 乙方无正当理由违反本条约定的，经甲方书面通知后 30 日内仍未改正的，"
            "或构成根本违约的，乙方应无条件退还甲方已支付的全额设计费，并赔偿由此给甲方"
            "造成的直接损失。")

# ---------- 三 ----------
heading("三、设计成果交付")
body_bullet("3.1 乙方承诺提供本项目 B1 空间的整体全景设计效果图。"
            "效果图的具体套数、尺寸、出图时间与文件格式为：【____套，尺寸 ____，"
            "于 ____ 年 __ 月 __ 日前交付，格式 ____】。")
body_bullet("3.2 乙方交付的所有文件应完整、可正常打开，不含病毒或损坏数据；"
            "交付成果经甲方确认或逾期未提出书面异议的，视为交付完成。")

# ---------- 四 ----------
heading("四、施工阶段落地问题协助")
body_bullet("4.1 乙方应对施工过程中出现的与设计有关的落地问题提供技术排解与答疑，"
            "指定对接人为杨博仲先生、董延文设计师（设计相关）与张艳琴（软装相关）。")
body_bullet("4.2 乙方应在收到甲方书面或微信等可留存的书面通知后 48 小时内答复；"
            "需现场处理的，双方另行约定时间。")
body_bullet("4.3 乙方提供本条协助不另行收取费用；协助范围以设计内容的解释、必要修改说明"
            "及现场技术指导为限。")

# ---------- 五 ----------
heading("五、作品拍摄、参展与宣传")
body_bullet("5.1 甲方同意乙方对本项目设计作品进行拍摄，用于作品展示、业绩宣传及参加"
            "国内外各类室内设计比赛与奖项评选。")
body_bullet("5.2 乙方拍摄及使用前，应至少提前 3 日书面（微信等可留存方式）告知甲方"
            "拍摄与使用的具体时间、范围及用途；拍摄不得影响甲方的正常生活与居住隐私。")
body_bullet("5.3 乙方在拍摄、参展及宣传中，不得出现甲方住宅门牌、楼栋信息、窗景外景中可识别"
            "甲方住址的画面，不得拍摄或展示甲方身份证件、门禁卡、智能锁及其他安防设备信息，"
            "不得在未经甲方书面同意的情况下拍摄甲方本人及其家庭成员面部。")
body_bullet("5.4 甲方有权对乙方拟使用的照片与视频进行事前审看，并可对涉及隐私的画面"
            "提出删改要求，乙方应予配合。")

# ---------- 六 ----------
heading("六、知识产权与署名权")
body_bullet("6.1 本项目设计作品的著作权（含署名权、修改权等）归杨博仲先生本人所有，"
            "由乙方代表其持有并行使。著作权登记证书（附件一）仅为权属初步证明，"
            "不作为完整权属依据。")
body_bullet("6.2 甲方自付清全额设计费之日起，取得本项目设计成果在自有空间内无限期、"
            "不可撤销的使用权与复制权。甲方不得将设计成果用于其他项目、转让、"
            "商业出版或超出本项目用途的使用。")
body_bullet("6.3 乙方在行使著作权（含用于宣传、出版、参展、案例发布）时，"
            "应事先书面告知甲方使用的方式与用途，并应注明“设计：杨博仲”；"
            "本协议第五条另有约定的，从其约定。")
body_bullet("6.4 未经杨博仲先生书面同意，任何一方不得擅自对设计作品作实质性修改后"
            "以自己名义发表或用于商业用途；乙方行使著作权不得损害甲方的正常使用权益，"
            "甲方行使使用权不得损害乙方的署名权等合法权益。")
body_bullet("6.5 任何一方认为对方的使用方式可能影响自身权益的，应提前书面告知，"
            "双方协商一致后实施；协商不成的，按本协议第十条处理。")

# ---------- 七 ----------
heading("七、保密条款")
body_bullet("7.1 双方对因履行本协议及主合同而相互披露的保密信息负有保密义务。"
            "未经信息披露方事先书面同意，接收方不得向任何第三方披露、泄露或允许第三方使用，"
            "法律法规、司法或行政机关要求披露的除外。")
body_bullet("7.2 保密范围包括但不限于：设计费金额、优惠幅度与定价策略；设计方案、图纸、"
            "效果图与施工资料；甲方住宅地址、户型、家庭结构、身份信息、智能安防信息；"
            "双方的商业安排与分成方式。")
body_bullet("7.3 接收方仅可在履行本协议及主合同所必需的范围内使用保密信息，"
            "并应将保密信息的知悉范围限制在为履行本合同所必需的员工及经书面同意的"
            "协作人员，接收方应对上述人员的保密行为承担全部责任。")
body_bullet("7.4 保密期限：一般保密信息的保密义务自本协议签署之日起至主合同终止后 3 年止；"
            "构成商业秘密的信息，保密义务长期有效。")
body_bullet("7.5 违约责任：任何一方违反本条约定的，应在 10 日内改正；"
            "逾期未改正的，违约方应向守约方支付违约金人民币 50,000 元，"
            "并赔偿守约方因此遭受的全部损失；损失不足以弥补实际损失的，"
            "违约方应予补足。")
body_bullet("7.6 本条约定的保密义务不因主合同的终止、解除或履行完毕而失效。")

# ---------- 八 ----------
heading("八、设计费价格的特别保密")
body_bullet("8.1 甲方同意，对乙方基于主设计费给予甲方的优惠价格及其实际金额，"
            "不向本协议双方以外的任何人告知、披露或提供，包括但不限于向乙方以外的设计单位、"
            "客户、媒体及社交平台披露。")
body_bullet("8.2 甲方违反本条约定的，应按本协议第 7.5 条承担违约责任。")
body_bullet("8.3 双方确认：本协议正文不列明具体优惠价格与单价区间，"
            "相关内容以双方另行签署的书面确认或主合同约定为准。")

# ---------- 九 ----------
heading("九、其他约定")
body_bullet("9.1 本协议为独立协议书，不作为主合同的附件；本协议签署后单独产生法律效力，"
            "主合同的终止或解除不影响本协议保密条款的效力。")
body_bullet("9.2 本协议未尽事宜，甲乙双方可另行签署书面补充协议，"
            "经双方签字或盖章确认后与本协议具有同等法律效力；"
            "双方在打印件空白处手写补充的内容，须经双方签字或盖章确认方可生效。")
body_bullet("9.3 本协议一式两份，甲乙双方各执一份，具有同等法律效力。")
body_bullet("9.4 本协议自甲乙双方签字（盖章）之日起生效。")
body_bullet("9.5 本协议在履行过程中发生争议的，甲乙双方应及时协商解决；"
            "协商不成的，任何一方均可向甲方住所地人民法院提起诉讼，"
            "败诉方应承担由此产生的诉讼费用及保全费用。")
body_bullet("9.6 本协议正文中以【】标注的内容为待填写项，"
            "双方签字（盖章）前应填写完整；其中甲方姓名、证件号码、住所地、联系电话、"
            "邮政编码等由甲方于签署时填写，未填写部分的效力由双方另行书面确认。")

# ---------- 十 ----------
heading("十、签署")
para("（以下无正文，为签署页）", align=WD_ALIGN_PARAGRAPH.RIGHT, size=10.5, space_before=10)

sig = doc.add_table(rows=2, cols=2)
sig.style = "Table Grid"
sw = [Cm(7.5), Cm(7.5)]
left = [
    "甲方：陆  【请填写全名】",
    "（签字）：______________________",
    "（盖章）：",
    "身份证号：______________________",
    "联系电话：______________________",
    "住所地：________________________",
    "签订日期：2025 年 9 月 8 日",
]
right = [
    "乙方：上海境桐设计咨询有限公司",
    "（盖章）：",
    "法定代表人（或授权代表）：杨博仲",
    "（签字）：______________________",
    "统一社会信用代码：______________",
    "联系电话：15801735292",
    "地址：上海市闵行区梅陇镇虹梅南路 2588 号 A 座 603 室",
    "签订日期：2025 年 9 月 8 日",
]
for j, col in enumerate((left, right)):
    c = sig.cell(0, j)
    c.width = sw[j]
    c.paragraphs[0].text = ""
    r = c.paragraphs[0].add_run(col[0])
    setfont(r, "SimHei", 10.5, bold=True)
    for line in col[1:]:
        p = c.add_paragraph()
        r = p.add_run(line)
        setfont(r)
        p.paragraph_format.line_spacing = 1.8
        p.paragraph_format.space_before = Pt(4)

fix_table(sig, sw, 15.8)
para("", space_before=10)

# ---------- 附件一 ----------
doc.add_page_break()
para("附件一", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=14, name="SimHei", space_after=10)
para("作品著作权登记证书", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=11, name="SimHei", space_after=10)

att = [
    ("作品名称", "上海保利世博天悦一期 室内设计作品（以证书登记名称为准）"),
    ("作品登记号", "86360193164300"),
    ("登记人", "杨博仲（本人）"),
    ("登记机构", "中国版权保护中心"),
    ("登记日期", "【____年__月__日】"),
    ("作品类型", "美术作品（设计作品）"),
]
ta = doc.add_table(rows=len(att), cols=2)
ta.style = "Table Grid"
for i, (k, v) in enumerate(att):
    for j, txt in enumerate((k, v)):
        c = ta.cell(i, j)
        c.width = Cm(3.6 if j == 0 else 11.4)
        p = c.paragraphs[0]
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_before = Pt(3)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(txt)
        setfont(r, "SimHei" if j == 0 else "SimSun", 10.5, bold=(j == 0))
fix_table(ta, [Cm(3.6), Cm(11.4)], 15.8)

para("", space_before=8)
body("注：本附件应附作品登记证书复印件（加盖乙方公章），与正文一并签署。"
     "登记证书仅起权属初步证明作用，著作权归属以本协议第六条约定为准。")

para("", space_before=16)
para("（附件一以下无正文）", align=WD_ALIGN_PARAGRAPH.RIGHT, space_before=10)

doc.save(TMP)
try:
    shutil.copyfile(TMP, OUT)
    print("SAVED:", OUT)
except PermissionError:
    print("LOCKED, temp at:", TMP)
print("size", os.path.getsize(TMP))
