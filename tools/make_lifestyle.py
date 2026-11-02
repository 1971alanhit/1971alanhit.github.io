# -*- coding: utf-8 -*-
import os, shutil
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

NAME = "生活方式调研表（客户填写）.docx"
TMP = os.path.join(os.path.expanduser("~"), ".openclaw", "workspace", NAME)
DESK = os.path.join(os.path.expanduser("~"), "Desktop", NAME)

INK = RGBColor(0x2B, 0x2B, 0x2B)
GREY = RGBColor(0x77, 0x77, 0x77)
ACCENT = "EFE9E2"
SOFT = "F7F4F1"
LINE = "C9BFB4"
TOTAL_W = 16.8   # 版心宽度：A4 21 - 左右页边距 2.1 x 2

doc = Document()
st = doc.styles["Normal"]
st.font.name = "SimSun"
st.font.size = Pt(10.5)
st.element.rPr.rFonts.set(qn("w:eastAsia"), "SimSun")
st.paragraph_format.line_spacing = 1.5
st.paragraph_format.space_after = Pt(0)

sec = doc.sections[0]
sec.top_margin = Cm(2.0); sec.bottom_margin = Cm(1.9)
sec.left_margin = Cm(2.1); sec.right_margin = Cm(2.1)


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


def rule(p, color=LINE, size=8):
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
         indent=0, before=0, after=0, line=1.5):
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
    p = para(text, bold=True, size=12.5, name="SimHei", before=14, after=3)
    rule(p)
    if sub:
        para(sub, size=9.5, color=GREY, after=6)
    return p


def fixed_layout(t, widths):
    """锁定表格布局，防止 Word 自动调整列宽"""
    t.autofit = False
    tblPr = t._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW")
        tblPr.append(tblW)
    tblW.set(qn("w:w"), str(int(sum(w.cm for w in widths) * 567)))
    tblW.set(qn("w:type"), "dxa")
    grid = t._tbl.find(qn("w:tblGrid"))
    if grid is not None:
        for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
            gc.set(qn("w:w"), str(int(w.cm * 567)))


def table(rows, widths, size=9.5, head_fill=ACCENT, bold_col0=False, center_cols=(),
          header=True, min_row_h=None):
    t = doc.add_table(rows=len(rows), cols=len(rows[0]))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    fixed_layout(t, widths)
    for i, row in enumerate(rows):
        for j, txt in enumerate(row):
            c = t.cell(i, j)
            c.width = widths[j]
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.4
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            if header and i == 0:
                shade(c, head_fill)
            elif i % 2 == 0:
                shade(c, SOFT)
            r = p.add_run(txt)
            setfont(r, "SimHei" if (header and i == 0) else "SimSun", size,
                    bold=((header and i == 0) or (bold_col0 and j == 0)))
            if (header and i == 0) or j in center_cols:
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if min_row_h:
        for i in range(1, len(rows)):
            tr = t.rows[i]
            tr.height = Cm(min_row_h)
    return t


def form(rows, label_w=4.6, size=9.5):
    """两列填写表：左标签，右填写内容"""
    w = [Cm(label_w), Cm(TOTAL_W - label_w)]
    t = doc.add_table(rows=len(rows), cols=2)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    fixed_layout(t, w)
    for i, (k, v) in enumerate(rows):
        for j, txt in enumerate((k, v)):
            c = t.cell(i, j)
            c.width = w[j]
            p = c.paragraphs[0]
            p.paragraph_format.line_spacing = 1.45
            p.paragraph_format.space_before = Pt(3)
            p.paragraph_format.space_after = Pt(3)
            if i % 2 == 0:
                shade(c, SOFT)
            r = p.add_run(txt)
            setfont(r, "SimHei" if j == 0 else "SimSun", size, bold=(j == 0))
    return t


def bullet(text, size=10.5, color=INK, indent=0.74, before=2):
    p = doc.add_paragraph()
    r = p.add_run(text)
    setfont(r, size=size, color=color)
    p.paragraph_format.left_indent = Cm(indent)
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(before)
    return p


def note(text):
    return para(text, size=9.5, color=GREY, before=4, after=0, line=1.4)


def blank_lines(n=3, size=10.5):
    for _ in range(n):
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.9
        r = p.add_run("＿" * 34)
        setfont(r, size=size, color=RGBColor(0xAA, 0xAA, 0xAA))


# ==================== 抬头 ====================
para("生 活 方 式 调 研 表", align=WD_ALIGN_PARAGRAPH.CENTER, bold=True, size=21,
     name="SimHei", before=6, after=4, line=1.2)
para("前期需求沟通　|　请填写", align=WD_ALIGN_PARAGRAPH.CENTER, size=11, color=GREY,
     after=10, line=1.2)

table([
    ["表号", "LS-2026-01", "版本", "V1.0"],
    ["项目名称", "", "填表人", ""],
    ["填表日期", "", "联系方式", ""],
], [Cm(2.4), Cm(6.0), Cm(2.4), Cm(6.0)], size=10, bold_col0=True)

para("", after=8)
h("填写说明")
bullet("1. 本表用于签约前的需求沟通，目的是了解您一家的真实生活习惯，而不是考试。"
   "请据实填写，越具体越好。")
bullet("2. 可手写勾选，也可电子填写后回传。不确定的可以留空，我们会在面谈时补齐。")
bullet("3. 「是否需要」「习惯如何」比「喜欢什么风格」更重要——前者决定空间能不能用，后者决定好不好看。")
bullet("4. 填妥后请回传或面谈时带上，我们会据此整理《需求摘要》并与您逐条确认，再进入平面方案设计。")

# ==================== 一 ====================
h("一、基本信息")
form([
    ("项目名称", ""),
    ("房屋地址", ""),
    ("房屋性质", "□ 新建毛坯　□ 精装交付　□ 老房改造　□ 局部改造　□ 其他：__________"),
    ("建筑面积 / 户型", "建筑面积 ______ ㎡　·　______ 室 ______ 厅 ______ 卫"),
    ("交付状态", "□ 未交付（预计 ____ 年 __ 月交房）　□ 已交付未装修　□ 正在装修"),
    ("预计入住时间", "____ 年 __ 月"),
    ("本表填写人", "姓名 ______________　与业主关系 ______________"),
])

# ==================== 二 ====================
h("二、家庭成员构成")
table([
    ["成员", "关系", "年龄", "身高", "日常作息", "特殊需求"],
    ["本人", "", "", "", "", ""],
    ["配偶", "", "", "", "", ""],
    ["子女 1", "", "", "", "", ""],
    ["子女 2", "", "", "", "", ""],
    ["父母 / 老人", "", "", "", "", ""],
    ["其他", "", "", "", "", ""],
], [Cm(2.2), Cm(2.2), Cm(1.6), Cm(1.8), Cm(4.6), Cm(4.4)], size=9.5,
    center_cols=(0, 2, 3), min_row_h=0.75)
note("特殊需求示例：需无障碍动线、扶手、防滑、监护、起夜照明、紧急呼叫等。")

# ==================== 三 ====================
h("三、空间与功能需求")
table([
    ["空间", "使用人数", "主要功能", "优先级", "特殊要求"],
    ["玄关", "", "", "□ 必须 □ 重要 □ 可选", ""],
    ["客厅", "", "", "□ 必须 □ 重要 □ 可选", ""],
    ["餐厅", "", "", "□ 必须 □ 重要 □ 可选", ""],
    ["厨房", "", "", "□ 必须 □ 重要 □ 可选", ""],
    ["主卧", "", "", "□ 必须 □ 重要 □ 可选", ""],
    ["次卧 / 客房", "", "", "□ 必须 □ 重要 □ 可选", ""],
    ["儿童房", "", "", "□ 必须 □ 重要 □ 可选", ""],
    ["老人房", "", "", "□ 必须 □ 重要 □ 可选", ""],
    ["书房 / 居家办公", "", "", "□ 必须 □ 重要 □ 可选", ""],
    ["储藏间", "", "", "□ 必须 □ 重要 □ 可选", ""],
    ["洗衣房", "", "", "□ 必须 □ 重要 □ 可选", ""],
    ["阳台 / 露台", "", "", "□ 必须 □ 重要 □ 可选", ""],
    ["花园 / 院子", "", "", "□ 必须 □ 重要 □ 可选", ""],
], [Cm(2.8), Cm(1.8), Cm(4.6), Cm(3.8), Cm(3.8)], size=9.5,
    center_cols=(0, 1, 3), min_row_h=0.62)

# ==================== 四 ====================
h("四、作息与日常习惯")
form([
    ("通常起床时间", "____ 点　　通常就寝时间　____ 点"),
    ("白天在家时段", "□ 很少在家　□ 白天有人　□ 老人全天在家　□ 居家办公为主"),
    ("夜间活动", "□ 无　□ 偶尔起夜　□ 频繁起夜（需感应照明）　□ 夜间工作/娱乐"),
    ("做饭频率", "□ 每日 3 餐　□ 每日 1-2 餐　□ 周末较多　□ 几乎不开火　□ 请阿姨做"),
    ("餐饮偏好", "□ 中餐为主　□ 西餐为主　□ 中西并重　□ 烘焙 / 咖啡"),
    ("备餐与岛台", "□ 需要独立备餐区　□ 需要中岛并餐桌一体　□ 不需要"),
    ("健身习惯", "□ 无　□ 需要健身区　□ 使用跑步机等器材　□ 需预留空间：__________"),
    ("居家办公", "□ 不需要　□ 偶尔　□ 每周 1-2 天　□ 每天　需独立房间：□ 是 □ 否"),
    ("影音娱乐", "□ 无特别需求　□ 需要投影幕　□ 需要环绕音响 / 声学处理　□ 常看电视"),
    ("访客频率", "□ 很少　□ 偶尔　□ 较多　常接待人数 ______ 人"),
    ("家务分工", "□ 全由家人承担　□ 请阿姨 / 钟点工（频率：__________）　□ 其他：__________"),
])

# ==================== 五 ====================
h("五、厨房、餐厅与食材储藏")
form([
    ("厨房形式", "□ 封闭厨房　□ 开放厨房　□ 中西厨分离　□ 中西厨并列"),
    ("主要电器", "□ 冰箱（双门 / 对开 / 嵌入式）　□ 烤箱　□ 蒸箱　□ 洗碗机　□ 净水器　"
                "□ 咖啡机　□ 微波炉　□ 料理机　□ 其他：__________"),
    ("食材储藏", "□ 不需要　□ 需要食品储藏室　□ 需要步入式储藏间　□ 普通柜体即可"),
    ("餐桌使用", "常态 ______ 人用餐　最大宴客 ______ 人　□ 需要伸缩桌　□ 需要餐边柜"),
    ("厨房痛点", "现状最不方便的地方是：________________________________________"),
])

# ==================== 六 ====================
h("六、衣物与收纳")
table([
    ["类别", "数量 / 规模", "存放方式偏好"],
    ["挂衣", "____ 件", "□ 常规衣架　□ 需要挂衣区加密　□ 需要全身镜"],
    ["叠衣 / 换季", "____ 件", "□ 抽屉　□ 层板　□ 收纳箱　□ 真空压缩"],
    ["鞋", "____ 双", "□ 鞋柜　□ 步入式鞋区　□ 挂鞋　□ 烘鞋区"],
    ["包 / 首饰", "____ 件", "□ 抽屉加玻璃　□ 保险柜　□ 展示柜"],
    ["行李箱", "____ 个", "□ 柜内平放　□ 需独立空间"],
    ["运动装备", "□ 无　□ 有", "□ 需固定收纳位　□ 需放立式"],
    ["儿童衣物 / 玩具", "____", "□ 需要随身高变化的收纳　□ 需玩具独立区"],
    ["收藏品 / 书籍", "____", "□ 整面书墙　□ 玻璃柜展示　□ 抽屉收藏"],
    ["清洁工具 / 杂物", "____", "□ 阳台柜　□ 储藏间　□ 玄关柜"],
    ["囤货（纸巾/米面等）", "□ 需要", "□ 需独立储藏间　□ 常规柜体"],
], [Cm(3.8), Cm(3.6), Cm(9.4)], size=9.5, bold_col0=True)
form([
    ("特殊收纳需求", "□ 步入式衣帽间　□ 步入式储藏间　□ 家庭收纳五金体系　□ 定制柜体　"
                    "其他：____________________"),
])

# ==================== 七 ====================
h("七、家务与洗衣")
form([
    ("洗衣方式", "□ 机洗　□ 手洗　□ 干洗为主　□ 洗衣机 + 洗烘一体"),
    ("晾晒方式", "□ 阳台晾晒　□ 烘干机　□ 升降晾衣架　□ 户外晾晒"),
    ("清洁设备", "□ 扫地机器人（需预留位置）　□ 洗地机　□ 吸尘器　□ 不用"),
    ("洗地 / 收纳位", "□ 需要独立清洁工具位　□ 需隐藏式设计"),
    ("家政动线", "□ 需要阿姨可独立使用的储物与动线　□ 不需要"),
    ("垃圾分类", "□ 需要独立分类投放点　□ 不需要"),
])

# ==================== 八 ====================
h("八、儿童与照护")
form([
    ("是否有婴幼儿", "□ 无　□ 有，出生 / 出生计划：____ 年 __ 月　年龄：______"),
    ("儿童活动需求", "□ 需要爬行区与防撞　□ 需要独立玩耍区　□ 需要矮柜与玩具收纳　"
                    "□ 需可成长的书桌与衣柜　□ 不需要"),
    ("是否请育儿嫂", "□ 是　□ 否　□ 待定　需独立房间：□ 是 □ 否"),
    ("老人同住", "□ 否　□ 是，居住年限：______"),
    ("老人照护需求", "□ 全屋无障碍（门槛、动线、卫生间）　□ 扶手 / 坐浴凳　□ 防滑地面　"
                    "□ 夜间感应照明　□ 紧急呼叫　□ 无特殊需求"),
    ("照护人员动线", "□ 需要照护人员可通行的动线　□ 需护理床空间　□ 不需要"),
])

# ==================== 九 ====================
h("九、宠物")
table([
    ["种类", "数量", "需要的空间", "特殊要求"],
    ["", "", "", "□ 活动区　□ 喂食点　□ 清洁 / 洗澡区　□ 防抓墙面　□ 防逃门"],
    ["", "", "", "□ 活动区　□ 喂食点　□ 清洁 / 洗澡区　□ 防抓墙面　□ 防逃门"],
    ["", "", "", "□ 活动区　□ 喂食点　□ 清洁 / 洗澡区　□ 防抓墙面　□ 防逃门"],
], [Cm(3.2), Cm(1.8), Cm(5.2), Cm(6.6)], size=9.5, center_cols=(1,))
note("若无宠物，请填「无」。有宠物时，材质选择与墙面处理需要提前考虑。")

# ==================== 十 ====================
h("十、风格与审美")
form([
    ("风格倾向", "□ 现代简约　□ 极简　□ 侘寂 / 质朴　□ 意式轻奢　□ 法式　□ 新中式　"
                "□ 中古复古　□ 奶油风　□ 暗黑 / 工业　□ 东南亚　□ 不确定，听建议"),
    ("明确不要的风格", "______________________________________________"),
    ("色彩偏好", "□ 冷调（灰、白、蓝、绿）　□ 暖调（木色、米、驼、砖红）　"
                "□ 低饱和莫兰迪　□ 沉稳深色　□ 明快明亮　□ 黑白灰极简"),
    ("材质偏好", "□ 大理石　□ 实木 / 木饰面　□ 金属（黄铜、黑铁、不锈钢）　□ 玻璃　"
                "□ 皮革　□ 艺术涂料 / 微水泥　□ 织物 / 皮革软包　□ 瓷砖 / 岩板　"
                "□ 竹木 / 藤编　□ 其他：__________"),
    ("参考图片", "已发送 ____ 张（微信 / 小红书 / Pinterest 均可）"),
    ("喜欢的家", "□ 电影 / 剧集中的家　□ 杂志　□ 民宿 / 酒店　□ 朋友家　"
                "□ 商业空间　□ 无特定参考"),
    ("特别在意的单品", "（如一张椅子、一个浴缸、一盏灯、一面墙）________________________"),
    ("绝对不能接受", "______________________________________________"),
])

# ==================== 十一 ====================
h("十一、灯光与氛围")
form([
    ("整体亮度", "□ 明亮通透　□ 适中　□ 偏暗（喜欢有光影层次）"),
    ("色温偏好", "□ 暖黄（2700-3000K）　□ 中性（3500-4000K）　□ 可调 / 分场景"),
    ("需要的场景", "□ 会客　□ 阅读　□ 观影　□ 餐叙　□ 起夜　□ 化妆 / 镜前　"
                "□ 玄关迎宾　□ 展示与艺术品"),
    ("智能调光", "□ 需要全屋调光　□ 需要重点区域调光　□ 不需要"),
    ("重点照明", "□ 有艺术品或装饰画需要重点照明　□ 无"),
])

# ==================== 十二 ====================
h("十二、设备与智能化")
form([
    ("空调与采暖", "□ 中央空调　□ 地暖　□ 壁挂空调　□ 无　品牌偏好：__________"),
    ("通风与空气", "□ 新风系统　□ 除湿机　□ 加湿器　□ 空气净化器　□ 无"),
    ("智能家居", "□ 不需要　□ 需要（品牌偏好：__________）　□ 待定"),
    ("安防", "□ 智能门锁　□ 可视对讲　□ 监控摄像头　□ 报警 / 门磁　□ 无"),
    ("影音与网络", "□ 电视 ______ 寸　□ 投影　□ 音响 / 家庭影院　□ 全屋 Wi-Fi 覆盖　□ 无"),
    ("常用设备清单", "（打印机、缝纫机、烤箱、咖啡机、净水、游戏机……）______________________"),
])

# ==================== 十三 ====================
h("十三、健康与舒适")
form([
    ("材质敏感", "□ 无　□ 甲醛 / 气味敏感　□ 婴幼儿环境　□ 宠物环境　□ 过敏体质"),
    ("隔音需求", "□ 无　□ 临街需隔音窗　□ 临电梯井 / 设备房　□ 邻里之间　□ 卧室需安静"),
    ("采光与遮光", "□ 西晒严重需遮阳　□ 需遮光率 90% 以上（卧室）　□ 喜欢自然光　□ 其他：__________"),
    ("其他身体需求", "□ 身高特别（够不到 / 需定制）　□ 行动不便　□ 需要坐浴 / 无障碍　□ 无"),
])

# ==================== 十四 ====================
h("十四、预算与优先级")
form([
    ("设计费预算", "□ ______ 元/㎡ 以内　□ ______ 元/㎡ 左右　□ 另议　□ 尚未确定"),
    ("硬装预算", "约 ______ 万元（含人工、材料、定制）"),
    ("软装预算", "约 ______ 万元（家具、灯具、床品、饰品）"),
    ("最不能妥协的三件事", "1. ____________________　2. ____________________　3. ____________________"),
    ("可以让步的部分", "______________________________________________"),
    ("决策方式", "□ 由本人决定　□ 与配偶共同决定　□ 家人共同参与　□ 需先说服 __________"),
])

# ==================== 十五 ====================
h("十五、还有想告诉我们的")
bullet("（生活里那些说不清但很重要的细节，都可以写在这里 —— 比如某个房间一定要有一张椅子，"
  "或者您讨厌某种灯。）")
blank_lines(5)

# ==================== 签署 ====================
h("十六、确认与回执")
table([
    ["填表人签字", "　　　　　　　　　", "日期", "____ 年 __ 月 __ 日"],
    ["接洽设计师", "　　　　　　　　　", "需求面谈日期", "____ 年 __ 月 __ 日"],
    ["需求摘要已输出", "□ 是　□ 待补充", "下次沟通内容", "　　　　　　　　　"],
], [Cm(2.8), Cm(5.8), Cm(2.8), Cm(5.4)], size=10, bold_col0=True)

para("", after=10)
p = para("", align=WD_ALIGN_PARAGRAPH.CENTER, after=6)
rule(p)
para("杨博仲设计事务所　·　幽境沐桐设计工作室", align=WD_ALIGN_PARAGRAPH.CENTER,
     bold=True, size=10.5, name="SimHei", after=3)
para("上海市闵行区梅陇镇虹梅南路 2588 号 A 座 603 室　|　邮编 201108　|　15801735292",
     align=WD_ALIGN_PARAGRAPH.CENTER, size=9.5, color=GREY, after=0)

doc.save(TMP)
try:
    shutil.copyfile(TMP, DESK)
    print("SAVED:", DESK)
except PermissionError:
    print("LOCKED, temp at:", TMP)
print("size", os.path.getsize(TMP))
