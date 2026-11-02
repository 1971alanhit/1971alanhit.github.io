from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
import os

BG = RGBColor(0xF8, 0xF5, 0xF0)
INK = RGBColor(0x2C, 0x2C, 0x2C)
BRONZE = RGBColor(0x8B, 0x73, 0x55)
RED = RGBColor(0xB5, 0x4B, 0x3A)
JADE = RGBColor(0x6B, 0x8E, 0x78)
GRAY = RGBColor(0x8A, 0x8A, 0x8A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
CREAM = RGBColor(0xFA, 0xF8, 0xF5)
PALE = RGBColor(0xFA, 0xF8, 0xF5)

def add_rect(slide, left, top, w, h, fill=None, line=None, line_width=Pt(0.5)):
    sh = slide.shapes.add_shape(1, Inches(left), Inches(top), Inches(w), Inches(h))
    if fill:
        sh.fill.solid()
        sh.fill.fore_color.rgb = fill
    else:
        sh.fill.background()
    if line:
        sh.line.color.rgb = line
        sh.line.width = line_width
    else:
        sh.line.fill.background()
    return sh

def add_text(slide, left, top, w, h, text, size=13, bold=False, color=None, align=PP_ALIGN.LEFT, italic=False):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.alignment = align
    p.space_before = Pt(0)
    p.space_after = Pt(0)
    r = p.add_run()
    r.text = text
    r.font.name = 'Microsoft YaHei'
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color or INK
    return tb

def add_text_multiline(slide, left, top, w, h, lines, size=13, bold=False, color=None, align=PP_ALIGN.LEFT):
    """lines: list of (text, size, bold, color, align) or just text strings"""
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    first = True
    for line_data in lines:
        if isinstance(line_data, str):
            txt, sz, b, col, al = line_data, size, bold, color, align
        else:
            txt = line_data.get('text', '')
            sz = line_data.get('size', size)
            b = line_data.get('bold', bold)
            col = line_data.get('color', color)
            al = line_data.get('align', align)
        if first:
            p = tf.paragraphs[0]
            first = False
        else:
            p = tf.add_paragraph()
        p.alignment = al
        p.space_before = Pt(0)
        p.space_after = Pt(0)
        r = p.add_run()
        r.text = txt
        r.font.name = 'Microsoft YaHei'
        r.font.size = Pt(sz)
        r.font.bold = b
        r.font.color.rgb = col or INK
    return tb

prs = Presentation()
prs.slide_width = Inches(13.33)
prs.slide_height = Inches(7.5)

blank_layout = prs.slide_layouts[6]  # blank

# ─────────────────────────────────────────────
# SLIDE 1 - Cover
# ─────────────────────────────────────────────
slide1 = prs.slides.add_slide(blank_layout)

# Full background
add_rect(slide1, 0, 0, 13.33, 7.5, fill=BG)

# Left vertical accent bar (full height, 0.15in wide)
add_rect(slide1, 0, 0, 0.15, 7.5, fill=BRONZE)

# Right side decorative frame element (faint rectangle border)
add_rect(slide1, 9.2, 0.8, 3.7, 5.9, fill=None, line=BRONZE)

# Small accent square on right side
add_rect(slide1, 12.5, 0.8, 0.4, 0.4, fill=RED)

# Main title "中式"
add_text(slide1, 1.0, 1.8, 5, 1.5, "中式", size=72, bold=True, color=INK, align=PP_ALIGN.LEFT)

# Subtitle
add_text(slide1, 1.0, 3.2, 6, 0.6, "室内设计提案简报", size=20, bold=False, color=BRONZE, align=PP_ALIGN.LEFT)

# Decorative horizontal ink line
add_rect(slide1, 1.0, 3.85, 5.5, 0.025, fill=BRONZE)

# Bottom left studio name
add_text(slide1, 1.0, 6.5, 5, 0.5, "幽境沐桐设计工作室", size=12, bold=False, color=GRAY, align=PP_ALIGN.LEFT)

# Bottom right date
add_text(slide1, 11.0, 6.5, 2, 0.5, "2026.06", size=12, bold=False, color=GRAY, align=PP_ALIGN.RIGHT)

# ─────────────────────────────────────────────
# SLIDE 2 - Concept
# ─────────────────────────────────────────────
slide2 = prs.slides.add_slide(blank_layout)
add_rect(slide2, 0, 0, 13.33, 7.5, fill=BG)
add_rect(slide2, 0, 0, 0.15, 7.5, fill=BRONZE)

# Title
add_text(slide2, 0.6, 0.4, 4, 0.7, "设计理念", size=26, bold=True, color=INK)

# Large quote
add_text(slide2, 0.6, 1.1, 8, 0.8, "形简神远，意蕴悠长", size=32, bold=True, color=INK)

# Decorative thin line under quote
add_rect(slide2, 0.6, 1.9, 7, 0.02, fill=BRONZE)

# Three concept blocks
blocks = [
    ("传承", "重新解读传统建筑与家具语言"),
    ("留白", "以虚衬实，呼吸之间见天地"),
    ("自然", "借景抒情，材质本真呈现"),
]

start_top = 2.3
for i, (title, desc) in enumerate(blocks):
    top = start_top + i * 1.2
    # Vertical accent line
    add_rect(slide2, 0.6, top, 0.04, 0.9, fill=BRONZE)
    # Block title
    add_text(slide2, 0.8, top, 2, 0.5, title, size=18, bold=True, color=INK)
    # Block desc
    add_text(slide2, 0.8, top + 0.4, 8, 0.5, desc, size=14, bold=False, color=GRAY)

# Bottom philosophy
add_rect(slide2, 0.6, 6.3, 9, 0.02, fill=BRONZE)
add_text(slide2, 0.6, 6.45, 10, 0.5, "在当代生活中，重拾东方美学的静谧与深度", size=13, bold=False, color=GRAY, italic=True)

# Right side decorative element (faint rectangle)
add_rect(slide2, 10.5, 1.5, 2.5, 5, fill=None, line=BRONZE)

# ─────────────────────────────────────────────
# SLIDE 3 - Color & Material
# ─────────────────────────────────────────────
slide3 = prs.slides.add_slide(blank_layout)
add_rect(slide3, 0, 0, 13.33, 7.5, fill=BG)
add_rect(slide3, 0, 0, 0.15, 7.5, fill=BRONZE)

# Title
add_text(slide3, 0.6, 0.4, 5, 0.7, "色彩与材质", size=26, bold=True, color=INK)

# 5 color swatches (vertical rectangles)
swatches = [
    ("#F8F5F0", "宣纸白", "F8F5F0", "空间主调"),
    ("#2C2C2C", "墨黑", "2C2C2C", "结构与线条"),
    ("#8B7355", "青铜金", "8B7355", "点缀拉手"),
    ("#B54B3A", "朱砂红", "B54B3A", "传统色彩点缀"),
    ("#6B8E78", "玉色绿", "6B8E78", "清新辅助"),
]

swatch_left = 0.6
swatch_top = 1.2
swatch_w = 0.9
swatch_h = 2.8
gap = 0.2

for i, (hex_code, name, r_hex, note) in enumerate(swatches):
    lft = swatch_left + i * (swatch_w + gap)
    r = int(r_hex[0:2], 16)
    g = int(r_hex[2:4], 16)
    b = int(r_hex[4:6], 16)
    fill_color = RGBColor(r, g, b)
    # Swatch rectangle
    add_rect(slide3, lft, swatch_top, swatch_w, swatch_h, fill=fill_color, line=BRONZE)
    # Swatch name below
    add_text(slide3, lft, swatch_top + swatch_h + 0.05, swatch_w, 0.4, name, size=12, bold=True, color=INK, align=PP_ALIGN.CENTER)
    # Hex code
    add_text(slide3, lft, swatch_top + swatch_h + 0.38, swatch_w, 0.3, hex_code, size=9, bold=False, color=GRAY, align=PP_ALIGN.CENTER)
    # Note
    add_text(slide3, lft, swatch_top + swatch_h + 0.62, swatch_w, 0.3, note, size=9, bold=False, color=GRAY, align=PP_ALIGN.CENTER)

# Material list
mat_top = 4.6
materials = [
    "胡桃木 / 红木：框架结构，保留木纹",
    "宣纸 / 云石：屏风、灯罩",
    "竹 / 藤：编织储物篮、灯罩",
    "青砖 / 灰泥：墙面，自然粗糙质感",
]

for i, mat in enumerate(materials):
    add_rect(slide3, 0.6, mat_top + i * 0.52, 0.04, 0.35, fill=BRONZE)
    add_text(slide3, 0.8, mat_top + i * 0.52, 10, 0.4, mat, size=12, bold=False, color=INK)

# ─────────────────────────────────────────────
# SLIDE 4 - Living Room
# ─────────────────────────────────────────────
slide4 = prs.slides.add_slide(blank_layout)
add_rect(slide4, 0, 0, 13.33, 7.5, fill=BG)
add_rect(slide4, 0, 0, 0.15, 7.5, fill=BRONZE)

# Title
add_text(slide4, 0.6, 0.4, 5, 0.7, "客厅设计", size=26, bold=True, color=INK)

# Left image placeholder (55% width)
add_rect(slide4, 0.6, 1.2, 6.5, 5.3, fill=PALE, line=BRONZE, line_width=Pt(1.0))
add_text(slide4, 0.6, 3.5, 6.5, 0.5, "图片参考", size=14, bold=False, color=GRAY, align=PP_ALIGN.CENTER)

# Right text content
content_right = 7.5
add_text(slide4, content_right, 1.2, 5.5, 0.5, "布局", size=16, bold=True, color=INK)
add_text(slide4, content_right, 1.65, 5.5, 0.5, "对称与不对称结合，轴线明确", size=12, bold=False, color=GRAY)

add_text(slide4, content_right, 2.3, 5.5, 0.5, "家具", size=16, bold=True, color=INK)
add_text(slide4, content_right, 2.75, 5.5, 0.5, "低矮罗汉床或改良明式沙发", size=12, bold=False, color=GRAY)

add_text(slide4, content_right, 3.4, 5.5, 0.5, "屏风", size=16, bold=True, color=INK)
add_text(slide4, content_right, 3.85, 5.5, 0.5, "作为空间分隔，可移动可变", size=12, bold=False, color=GRAY)

add_text(slide4, content_right, 4.5, 5.5, 0.5, "装饰", size=16, bold=True, color=INK)
add_text(slide4, content_right, 4.95, 5.5, 0.5, "条案、陶罐、枝桠盆景", size=12, bold=False, color=GRAY)

add_text(slide4, content_right, 5.6, 5.5, 0.5, "灯光", size=16, bold=True, color=INK)
add_text(slide4, content_right, 6.05, 5.5, 0.5, "灯笼吊灯，局部射灯", size=12, bold=False, color=GRAY)

# Vertical accent line separator
add_rect(slide4, 7.35, 1.2, 0.04, 5.3, fill=BRONZE)

# ─────────────────────────────────────────────
# SLIDE 5 - Bedroom
# ─────────────────────────────────────────────
slide5 = prs.slides.add_slide(blank_layout)
add_rect(slide5, 0, 0, 13.33, 7.5, fill=BG)
add_rect(slide5, 0, 0, 0.15, 7.5, fill=BRONZE)

# Title
add_text(slide5, 0.6, 0.4, 5, 0.7, "主卧设计", size=26, bold=True, color=INK)

# Left image placeholder
add_rect(slide5, 0.6, 1.2, 6.5, 5.3, fill=PALE, line=BRONZE, line_width=Pt(1.0))
add_text(slide5, 0.6, 3.5, 6.5, 0.5, "图片参考", size=14, bold=False, color=GRAY, align=PP_ALIGN.CENTER)

# Right text content
content_right = 7.5
add_text(slide5, content_right, 1.2, 5.5, 0.5, "床榻", size=16, bold=True, color=INK)
add_text(slide5, content_right, 1.65, 5.5, 0.5, "改良架子床或低矮平台床", size=12, bold=False, color=GRAY)

add_text(slide5, content_right, 2.3, 5.5, 0.5, "床头背景", size=16, bold=True, color=INK)
add_text(slide5, content_right, 2.75, 5.5, 0.5, "云纹或山水画壁纸，或手绘墙面", size=12, bold=False, color=GRAY)

add_text(slide5, content_right, 3.4, 5.5, 0.5, "衣柜", size=16, bold=True, color=INK)
add_text(slide5, content_right, 3.85, 5.5, 0.5, "推拉门，简洁线条，内藏灯带", size=12, bold=False, color=GRAY)

add_text(slide5, content_right, 4.5, 5.5, 0.5, "床品", size=16, bold=True, color=INK)
add_text(slide5, content_right, 4.95, 5.5, 0.5, "丝麻材质，素色或暗纹", size=12, bold=False, color=GRAY)

# Vertical accent line separator
add_rect(slide5, 7.35, 1.2, 0.04, 5.3, fill=BRONZE)

# ─────────────────────────────────────────────
# SLIDE 6 - Study & Dining
# ─────────────────────────────────────────────
slide6 = prs.slides.add_slide(blank_layout)
add_rect(slide6, 0, 0, 13.33, 7.5, fill=BG)
add_rect(slide6, 0, 0, 0.15, 7.5, fill=BRONZE)

# Title
add_text(slide6, 0.6, 0.4, 5, 0.7, "书房 · 餐厅", size=26, bold=True, color=INK)

# Left column (Study) - 45%
left_col = 0.6
# Section header
add_rect(slide6, left_col, 1.3, 0.04, 1.0, fill=BRONZE)
add_text(slide6, left_col + 0.2, 1.3, 5, 0.5, "书房", size=18, bold=True, color=INK)
add_text(slide6, left_col + 0.2, 1.75, 5.5, 0.5, "书案临窗，条案可作茶席", size=13, bold=False, color=GRAY)
add_text(slide6, left_col + 0.2, 2.15, 5.5, 0.5, "书架：开放式层架，陈列书籍与古玩", size=13, bold=False, color=GRAY)

# Decorative divider
add_rect(slide6, left_col, 3.1, 5.5, 0.02, fill=BRONZE)

# Right column (Dining) - right side
right_col = 7.0
add_rect(slide6, right_col, 1.3, 0.04, 1.0, fill=BRONZE)
add_text(slide6, right_col + 0.2, 1.3, 5, 0.5, "餐厅", size=18, bold=True, color=INK)
add_text(slide6, right_col + 0.2, 1.75, 5.5, 0.5, "圆桌或方桌，圈椅或官帽椅", size=13, bold=False, color=GRAY)
add_text(slide6, right_col + 0.2, 2.15, 5.5, 0.5, "餐边柜：展示瓷器，兼具收纳功能", size=13, bold=False, color=GRAY)

# Vertical separator between columns
add_rect(slide6, 6.7, 1.3, 0.04, 4.5, fill=BRONZE)

# Bottom decorative line
add_rect(slide6, 0.6, 6.5, 12, 0.02, fill=BRONZE)

# ─────────────────────────────────────────────
# SLIDE 7 - Reference Gallery
# ─────────────────────────────────────────────
slide7 = prs.slides.add_slide(blank_layout)
add_rect(slide7, 0, 0, 13.33, 7.5, fill=BG)
add_rect(slide7, 0, 0, 0.15, 7.5, fill=BRONZE)

# Title
add_text(slide7, 0.6, 0.4, 5, 0.7, "意向参考", size=26, bold=True, color=INK)

# 6 image placeholders - asymmetric gallery layout
# Row 1: 3 images at top
# Row 2: 3 images below (different heights)

positions = [
    # (left, top, width, height)
    (0.6, 1.2, 3.5, 2.4),
    (4.3, 1.2, 3.0, 2.4),
    (7.5, 1.2, 2.5, 2.4),
    (0.6, 3.85, 2.8, 2.4),
    (3.6, 3.85, 3.8, 2.4),
    (7.6, 3.85, 3.0, 2.4),
]

for i, (l, t, w, h) in enumerate(positions):
    add_rect(slide7, l, t, w, h, fill=PALE, line=BRONZE, line_width=Pt(0.75))
    add_text(slide7, l, t + h / 2 - 0.2, w, 0.4, "图片参考", size=11, bold=False, color=GRAY, align=PP_ALIGN.CENTER)

# ─────────────────────────────────────────────
# SLIDE 8 - Closing
# ─────────────────────────────────────────────
slide8 = prs.slides.add_slide(blank_layout)
add_rect(slide8, 0, 0, 13.33, 7.5, fill=BG)
add_rect(slide8, 0, 0, 0.15, 7.5, fill=BRONZE)

# Right side decorative frame (same as cover)
add_rect(slide8, 9.2, 0.8, 3.7, 5.9, fill=None, line=BRONZE)
add_rect(slide8, 12.5, 0.8, 0.4, 0.4, fill=RED)

# Large centered text
add_text(slide8, 1.0, 2.5, 7.5, 1.0, "静谧东方", size=42, bold=True, color=INK, align=PP_ALIGN.CENTER)

# Subtext
add_text(slide8, 1.0, 3.5, 7.5, 0.6, "于纷繁中，寻得一方安宁", size=18, bold=False, color=BRONZE, align=PP_ALIGN.CENTER)

# Thin horizontal divider
add_rect(slide8, 2.0, 4.2, 5.0, 0.025, fill=BRONZE)

# Studio name
add_text(slide8, 1.0, 4.6, 7.5, 0.5, "幽境沐桐设计工作室", size=14, bold=False, color=GRAY, align=PP_ALIGN.CENTER)

# Date
add_text(slide8, 1.0, 5.1, 7.5, 0.5, "2026.06", size=12, bold=False, color=GRAY, align=PP_ALIGN.CENTER)

# ─────────────────────────────────────────────
# SAVE
# ─────────────────────────────────────────────
output_path = r"C:\Users\Administrator\Desktop\中式风格提案简报.pptx"
prs.save(output_path)
print(f"Saved to {output_path}")