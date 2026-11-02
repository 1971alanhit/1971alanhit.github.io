# -*- coding: utf-8 -*-
import os
from docx import Document
from docx.shared import Pt, RGBColor, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH

doc = Document()

# base style
style = doc.styles['Normal']
style.font.name = '微软雅黑'
style.font.size = Pt(10.5)
from docx.oxml.ns import qn
style.element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')

for s in doc.sections:
    s.top_margin = Cm(2.4); s.bottom_margin = Cm(2.4)
    s.left_margin = Cm(2.8); s.right_margin = Cm(2.8)

def H(text, size=16, space_before=14, space_after=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(size)
    r.font.name = '微软雅黑'
    r._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    r.font.color.rgb = RGBColor(0x5A, 0x4A, 0x3F)
    return p

def P(text, indent=True, after=6, size=10.5, italic=False):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_after = Pt(after)
    pf.line_spacing = 1.6
    if indent:
        pf.first_line_indent = Pt(size * 2)
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.font.name = '微软雅黑'
    r._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    r.italic = italic
    return p

def D(text, after=4):
    p = doc.add_paragraph(text, style='List Bullet')
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.5
    for r in p.runs:
        r.font.size = Pt(10.5)
        r.font.name = '微软雅黑'
        r._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
    return p

# Title
t = doc.add_paragraph()
t.alignment = WD_ALIGN_PARAGRAPH.CENTER
t.paragraph_format.space_after = Pt(2)
r = t.add_run('慵 懒 生 活')
r.bold = True; r.font.size = Pt(24)
r.font.name = '微软雅黑'
r._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
r.font.color.rgb = RGBColor(0x4A, 0x3B, 0x32)

sub = doc.add_paragraph()
sub.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = sub.add_run('住宅空间设计说明 · 幽境沐桐设计工作室')
r.font.size = Pt(10.5); r.font.color.rgb = RGBColor(0x8A, 0x7B, 0x6E)
r.font.name = '微软雅黑'
r._element.rPr.rFonts.set(qn('w:eastAsia'), '微软雅黑')
sub.paragraph_format.space_after = Pt(16)

H('一、写在前面：关于慵懒的构想', 15)
P('慵懒不是懈怠，而是一种被空间善待过的从容。本案不做繁复的造型堆砌，不追逐短暂的视觉刺激，'
  '而是把"身体的舒适"放在第一位——光要柔，风要通，视线要远，坐下来的那一刻就该什么都不想。'
  '所有的动线、家具与材质，都围绕一家人的真实日常展开：早上不慌慌张张，傍晚能一起窝在沙发上，'
  '周末可以什么都不做，只是待着。')

H('二、一层：从门槛到花园的松弛路径', 15)

H('玄关 —— 进门先卸下一身疲惫', 12, 10, 4)
P('入户即是一个通透的玄关区，不设隔断，视线与天光一路延伸进室内。地面以材质变化代替繁复装饰，'
  '一盏低位壁灯、一处换鞋坐凳加上一排悬浮柜体，鞋子顺手收、随身物随手放，'
  '回家动线短到不需要动脑。玄关与客厅之间仅用天花与地面的微差做界限，空间因此更完整，也更放松。')

H('大客厅 —— 家的中心，也是懒的起点', 12, 10, 4)
P('穿过玄关是大客厅，右侧转入壁炉区，左侧为中厨。客厅与会客、开放西厨同处一个通透大空间，'
  '隔断被彻底放弃，取而代之的是家具的高差与地面的材质分区：沙发区用低矮家具围合，'
  '西厨区用台面与吧台限定边界，视线可以跨越整个空间，人在厨房也能看见客厅里的人。'
  '中厨内部藏了一个小小的休闲区，紧凑却完整——一处可以窝进去的角落，'
  '让"做饭"这件事中间随时能停下来变成"待着"。')

H('壁炉区 —— 火光里的松弛', 12, 10, 4)
P('壁炉是整间客厅的情绪开关。围合的坐向、低垂的视线高度与火光投射的暖色层次，'
  '共同构成一个可以什么都不做地久坐的空间。周边留白，饰品克制，'
  '让火、光与阴影成为这间屋子唯一的装饰。')

H('下沉式休闲沙发区 —— 把风景收进屋子', 12, 10, 4)
P('穿过会客厅与开放西厨，进入下沉式的休闲沙发区。落差的台阶在这里不是负担，而是一次明确的"松弛"仪式——'
  '身体往下走一级，节奏也随之慢下来。这里配置了投影电视与开阔的观景面：'
  '沙发可以舒服地躺平，视线越过低矮的界面直接抵达户外花园，'
  '看一场电影、看四季更替，或者什么都不看，都可以。')

H('男孩房与花园 —— 独立而连通', 12, 10, 4)
P('休闲区右侧进入男孩房，房间同样拥有直达户外花园的出口。'
  '孩子可以从客厅跑到花园，再从花园绕回自己的房间，'
  '而家人在沙发上抬头就能看见他在草地上跑动——动线自由，但视线始终相连。')

H('三、二层：私密的慢生活', 15)

H('起居互动区 —— 上楼后的第一个停留点', 12, 10, 4)
P('上二楼首先出现的，是一个以沙发卡座围合的起居互动区。它不是过道，是一个可以顺脚坐下的地方：'
  '家人上楼、孩子在楼梯口玩闹、大人在此喝一杯下午茶，'
  '都在这个半开放的节点自然发生。')

H('主卧、女孩房与多功能客房 —— 各得其所的安静', 12, 10, 4)
P('二层主要空间为主卧室、女孩房与多功能客房。主卧强调睡眠的纯粹与包裹感；'
  '女孩房保留成长的余地；多功能客房则按"需要时才出现"的方式布置，'
  '可以客房、可以书房、可以工作间，平时安静地待在角落里，需要时立刻变成一个房间。')

H('中庭阳光房 —— 一整天的自然光', 12, 10, 4)
P('中庭阳光房休闲区是二层的光源核心。中庭把阳光引入房屋中心，'
  '空间在一天中不断变化：早上是斜射的光，午后是暖白，傍晚是偏暖的橘。'
  '这里适合独处、阅读、发呆，也是二层与阳光、绿化之间最直接的连接。')

H('洗衣工作区与露台 —— 家务的顺理成章', 12, 10, 4)
P('穿过中庭阳光房便到底部的洗衣工作区，洗衣、晾晒、折叠可以一气呵成，不用来回折返。'
  '工作区旁即是二楼露台，日常在此晒衣服。'
  '家务被安排在最顺手的动线上，也顺手接了一节日光——这大概是"慵懒"最实在的一种实现。')

H('四、材质与光：慵懒的底层逻辑', 15)
D('材质：以木、织物、哑光金属与石材为主，触感温和、不反光，避免冷硬与过度精致带来的紧绷感。')
D('色彩：以暖白、燕麦、木色与低饱和灰褐为基调，让光在空间中呈现温度。')
D('照明：以环境光与低位照明为主，灯光落在人坐着的高度，而不是刺眼的顶部直射。')
D('家具：低矮、柔软、可躺可卧，沙发与卡座优先于单椅；茶几、边几随用随挪。')
D('动线：一条可以"什么都不做"的路径——从玄关到花园、从客厅到露台，全程不需要绕行与折返。')

H('五、结语', 15)
P('本案不追求第一眼的惊艳，而追求长住的耐看与身体的舒适。'
  '通透的玄关、通透的客厅、下沉的休闲区、洒满阳光的中庭，'
  '共同构成一个允许松弛的家——让每一个平常的日子，'
  '都能被懒洋洋地、好好地过完。')

out = os.path.join(os.path.expanduser('~'), 'Desktop', '慵懒生活-设计说明.docx')
doc.save(out)
print('SAVED:', out)
