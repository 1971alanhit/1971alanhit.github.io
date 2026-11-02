# -*- coding: utf-8 -*-
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os, glob

IMG_DIR  = r"C:\Users\Administrator\.openclaw\workspace\ranjingxuan_images"
DESKTOP  = os.path.join(os.path.expanduser("~"), "Desktop")
OUT_FILE = os.path.join(DESKTOP, "然景轩_设计作品赏析.pptx")

img_files = sorted(glob.glob(os.path.join(IMG_DIR, "00_场景号*.png")),
                   key=lambda x: int(os.path.basename(x).split("号")[1].split(".")[0]))

C_BG     = RGBColor(0x1A, 0x1A, 0x1A)
C_TEXT   = RGBColor(0xF5, 0xF0, 0xE8)
C_ACCENT = RGBColor(0xC8, 0xA9, 0x6E)
C_MID    = RGBColor(0x8C, 0x8C, 0x8C)
FONT_CN  = "思源宋体"

def set_bg(slide, color):
    fill = slide.background.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_txt(slide, text, left, top, width, height,
            size=18, bold=False, color=None, align=PP_ALIGN.LEFT, font=None):
    if color is None:
        color = C_TEXT
    if font is None:
        font = FONT_CN
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color
    run.font.name = font
    return tb

def add_img_full(slide, path):
    slide.shapes.add_picture(path, Inches(0), Inches(0), Inches(13.33), Inches(7.5))

prs = Presentation()
prs.slide_width  = Inches(13.33)
prs.slide_height = Inches(7.5)
LAY = prs.slide_layouts[6]

# ── Slide 1: 封面 ────────────────────────────────────────
s = prs.slides.add_slide(LAY)
set_bg(s, C_BG)
add_img_full(s, img_files[0])
bar = s.shapes.add_shape(1, Inches(0), Inches(5.5), Inches(13.33), Inches(2.0))
bar.fill.solid()
bar.fill.fore_color.rgb = C_BG
bar.line.fill.background()
add_txt(s, "然  景  轩", 1.2, 5.6, 10, 1.2, size=52, bold=True, color=C_TEXT, align=PP_ALIGN.CENTER)
add_txt(s, "空间设计作品赏析", 1.2, 6.6, 10, 0.6, size=22, color=C_ACCENT, align=PP_ALIGN.CENTER)

# ── Slide 2: 设计手记 ────────────────────────────────────
s = prs.slides.add_slide(LAY)
set_bg(s, C_BG)
ln = s.shapes.add_shape(1, Inches(0.8), Inches(1.0), Inches(0.05), Inches(5.5))
ln.fill.solid()
ln.fill.fore_color.rgb = C_ACCENT
ln.line.fill.background()
add_txt(s, "设计思索的心历路程", 1.1, 1.0, 10, 0.8, size=32, bold=True, color=C_TEXT)
add_txt(s, "二三年七月与二四年五月，对于然景轩的意念感大不相同。", 1.1, 2.1, 11, 0.6, size=18, color=C_MID)
add_txt(s, "经过快一年的不断思索，重复回忆着与业主之间的所有交流。", 1.1, 2.8, 11, 0.6, size=18, color=C_MID)
add_txt(s, '也让我对"然景轩"的空间设计一再修改、一再推翻自己的想法。', 1.1, 3.5, 11, 0.6, size=18, color=C_MID)
add_txt(s, "——做减法，而非加法", 1.1, 4.5, 10, 0.8, size=26, bold=True, color=C_ACCENT)
add_txt(s, "二〇二三 — 二〇二四", 9.5, 6.8, 3, 0.4, size=12, color=C_MID, align=PP_ALIGN.RIGHT)

# ── Slide 3: 减法哲学 ────────────────────────────────────
s = prs.slides.add_slide(LAY)
set_bg(s, C_BG)
add_txt(s, "减", 0.8, 0.6, 4, 3.5, size=160, bold=True, color=RGBColor(0x25,0x25,0x25))
add_txt(s, "减", 0.9, 0.7, 4, 3.5, size=160, bold=True, color=C_ACCENT)
add_txt(s, "从丰富，到回溯。", 4.5, 2.0, 8, 0.6, size=20, color=C_TEXT)
add_txt(s, "快一年的时间，不做加法，而做减法。", 4.5, 2.7, 8, 0.6, size=18, color=C_MID)
add_txt(s, "「减」并不是少了什么，是要「刚好」就行。", 4.5, 3.4, 8, 0.6, size=18, color=C_MID)
add_txt(s, "让业主在未来居住生活中拥有", 4.5, 4.2, 8, 0.6, size=18, color=C_MID)
add_txt(s, "「一个自然的五感生活」。", 4.5, 4.8, 8, 0.6, size=20, bold=True, color=C_ACCENT)
add_txt(s, "因此也将这个理念结合到设计语汇之中。", 4.5, 5.5, 8, 0.6, size=18, color=C_MID)

# ── Slide 4: 空间意境 ────────────────────────────────────
s = prs.slides.add_slide(LAY)
set_bg(s, C_BG)
add_txt(s, "境", 6.5, -0.3, 7, 7, size=360, bold=True, color=RGBColor(0x22,0x22,0x22))
add_txt(s, "前水榭后踞川，半境入室。", 0.8, 2.5, 12, 1.2, size=30, bold=True, color=C_TEXT)
add_txt(s, "解桎梏方行云，天地四方。", 0.8, 4.0, 12, 1.2, size=30, bold=True, color=C_TEXT)
add_txt(s, "—— 然景轩设计核心理念", 0.8, 6.2, 8, 0.5, size=14, color=C_MID)

# ── 66张效果图页面 ────────────────────────────────────────
scene_titles = {
    1:  "茶室",
    2:  "书房",
    3:  "入户玄关",
    4:  "走廊",
    5:  "客厅",
    6:  "客厅",
    7:  "客厅",
    8:  "客厅",
    9:  "客厅",
    10: "楼梯间",
    11: "书房",
    12: "楼梯间",
    13: "入户玄关",
    14: "茶室",
    15: "茶室",
    16: "楼梯间",
    17: "主卧",
    18: "主卧",
    19: "客厅",
    20: "主卧",
    21: "主卧",
    22: "卫生间",
    23: "主卧",
    24: "主卧",
    25: "主卧",
    26: "走廊",
    27: "走廊",
    28: "走廊",
    29: "入户玄关",
    30: "阳台",
    31: "走廊",
    32: "卫生间",
    33: "卫生间",
    34: "卫生间",
    35: "楼梯间",
    36: "楼梯间",
    37: "入户玄关",
    38: "走廊",
    39: "客厅",
    40: "客厅",
    41: "茶室",
    42: "楼梯间",
    43: "茶室",
    44: "衣帽间",
    45: "入户玄关",
    46: "楼梯间",
    47: "茶室",
    48: "书房",
    49: "客厅",
    50: "餐厅",
    51: "客厅",
    52: "客厅",
    53: "客厅",
    54: "客厅",
    55: "入户玄关",
    56: "客厅",
    57: "走廊",
    58: "走廊",
    59: "走廊",
    60: "走廊",
    61: "卧室",
    62: "阳台",
    63: "主卧",
    64: "主卧",
    65: "主卧",
    66: "客厅",
}

for i, fpath in enumerate(img_files, start=1):
    s = prs.slides.add_slide(LAY)
    set_bg(s, C_BG)
    add_img_full(s, fpath)
    bar = s.shapes.add_shape(1, Inches(0), Inches(6.7), Inches(13.33), Inches(0.83))
    bar.fill.solid()
    bar.fill.fore_color.rgb = RGBColor(0x10,0x10,0x10)
    bar.line.fill.background()
    title = scene_titles.get(i, "场景 {:02d}".format(i))
    add_txt(s, title, 0.3, 6.78, 9, 0.45, size=14, color=C_TEXT)
    add_txt(s, "然景轩 · {:02d}".format(i), 10.5, 6.82, 2.5, 0.4,
            size=12, color=C_MID, align=PP_ALIGN.RIGHT)

# ── Slide 尾页 ───────────────────────────────────────────
s = prs.slides.add_slide(LAY)
set_bg(s, C_BG)
add_txt(s, "归于自然", 0.5, 0.8, 12, 2, size=72, bold=True, color=RGBColor(0x28,0x28,0x28))
add_txt(s, "归于自然", 0.6, 0.9, 12, 2, size=72, bold=True, color=C_ACCENT)
add_txt(s, "让空间成为五感的容器，", 0.8, 3.2, 10, 0.6, size=18, color=C_TEXT)
add_txt(s, "让居住者在自然中，找到生活的答案。", 0.8, 3.9, 10, 0.6, size=18, color=C_TEXT)
add_txt(s, "—— 幽境沐桐设计工作室", 0.8, 5.2, 10, 0.5, size=16, color=C_TEXT)
add_txt(s, "杨博仲设计事务所", 0.8, 5.8, 10, 0.5, size=14, color=C_MID)

prs.save(OUT_FILE)
print("OK: {} pages saved to {}".format(len(prs.slides), OUT_FILE))
