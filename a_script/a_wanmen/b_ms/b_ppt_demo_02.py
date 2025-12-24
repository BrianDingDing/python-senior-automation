import pptx
from pptx.util import Cm, Pt
from pptx.enum.text import PP_ALIGN

import os

path = r"../../../b_resources/a_wanwen/b_ms/demo02"

# 创建ppt对象
ppt = pptx.Presentation()

# 创建一个slide
slide1 = ppt.slides.add_slide(ppt.slide_layouts[1])  # 标准的ppt布局
# 在当前slide获取所有的shape框子
# 获取现在布局内的已经有的框子, 注意placeholder是占位的意思, 其实就是在定位你要修改的框子.
shapes = slide1.shapes.placeholders
shapes[0].text = '第一个内容'
shapes[1].text = '第二个内容'

# 在shape里添加段落, 可以设置段落如文字的属性, 大小.
paragraph = shapes[1].text_frame.add_paragraph()
paragraph.text = '新文件内容'
paragraph.font.size = Pt(30)
paragraph.font.name = '宋体'

slide2 = ppt.slides.add_slide(ppt.slide_layouts[6])
new_text_shape = slide2.shapes.add_textbox(left=Cm(10), top=Cm(10), width=Cm(10), height=Cm(10))
text_frame = new_text_shape.text_frame
p = text_frame.add_paragraph()
p.text = "我自己的文本111"
p.alignment = PP_ALIGN.CENTER
p.font.size = Pt(10)

ppt.save(os.path.join(path, "demo01.pptx"))
