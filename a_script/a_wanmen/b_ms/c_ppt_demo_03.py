"""
    测试前, 随意把以下文件重命名
    - ../../../b_resources/a_wanwen/b_ms/demo03_1/t1.pptx
"""
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.util import Cm, Pt
from pptx.enum.text import PP_ALIGN

import os
import openpyxl

path = r"../../../b_resources/a_wanwen/b_ms/demo03_1"


def ppt_dealer(_type, title, content, image, ppt):
    # 一个slide包含三个shapes
    slide1 = ppt.slides.add_slide(ppt.slide_layouts[6])
    # 第一个shape类别
    left = Cm(1)
    top = Cm(1)
    width = Cm(5)
    height = Cm(2)
    new_text_shape_type = slide1.shapes.add_textbox(left, top, width, height)
    text_frame = new_text_shape_type.text_frame
    p = text_frame.add_paragraph()
    p.text = _type
    p.alignment = PP_ALIGN.CENTER
    p.font.italic = True
    p.font.size = Pt(20)
    p.font.color.rgb = RGBColor(255, 0, 0)

    # 第二个shape类别
    left = Cm(7.75)
    top = Cm(2)
    width = Cm(10)
    height = Cm(5)
    new_text_shape_type = slide1.shapes.add_textbox(left, top, width, height)
    text_frame = new_text_shape_type.text_frame
    p = text_frame.add_paragraph()
    p.text = title
    p.alignment = PP_ALIGN.CENTER
    p.font.size = Pt(15)

    # 第三个shape图片
    net_text_shape_image = slide1.shapes.add_picture(image_file=image,
                                                     height=Pt(200),  # 注意这里限制一边另一个边等比比例.
                                                     left=Cm(6), top=Cm(5))

    # 第四个shape: 家具描述
    left = Cm(5)
    top = Cm(15)
    width = Cm(15)
    height = Cm(5)
    new_text_shape_content = slide1.shapes.add_textbox(left, top, width, height)
    text_frame = new_text_shape_content.text_frame
    text_frame.word_wrap = True  # 设定当前的frame为自动换行
    p = text_frame.add_paragraph()
    p.text = content
    p.font.size = Pt(12)


def main_dealer():
    ppt = Presentation()
    wb = openpyxl.load_workbook(os.path.join(path, "ppt.xlsx"))
    ws = wb.worksheets[0]

    for r in list(ws.iter_rows())[1:]:
        row = [data.value for data in r]
        ppt_dealer(_type=row[0], title=row[1].split("-")[0], content=row[2], image=os.path.join(path, row[3]), ppt=ppt)

    ppt.save(os.path.join(path, "t1.pptx"))


if __name__ == '__main__':
    main_dealer()
