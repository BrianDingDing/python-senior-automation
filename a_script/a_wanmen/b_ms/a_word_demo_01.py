"""
    测试前, 随意把以下文件重命名
    - ../../../b_resources/a_wanwen/b_ms/demo01/doc/GUEST/*
    - ../../../b_resources/a_wanwen/b_ms/demo01/doc/VIP/*
"""
import os.path

import docx
from docx.oxml.ns import qn  # 创建中文
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT  # 段落
from docx.shared import Pt, RGBColor, Mm, Cm  # 大小磅数 / 字号
import openpyxl

path = r"../../../b_resources/a_wanwen/b_ms/demo01"


# 模板
def template1(name, sex):
    # 创建word文档对象
    word_document = docx.Document()
    word_document.styles['Normal'].font.name = u'微软雅黑'
    word_document.styles['Normal'].element.rPr.rFonts.set(qn('w:eastAsia'), u'微软雅黑')  # 中文

    # ----- 段落创建P1 -------
    p1 = word_document.add_paragraph()  # 向word添加段落
    p1.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER  # 段落剧中对齐
    # --- 添加文字 ----
    run_text_1 = p1.add_run('Brian大会')
    run_text_1.font.size = Pt(20)

    # ----- 段落创建P2 -------
    p2 = word_document.add_paragraph()
    p2.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    # --- 添加文字 ----
    run_text_2 = p2.add_run('邀请函')
    run_text_2.font.size = Pt(36)

    # ----- 段落创建p customer -------
    p_customer = word_document.add_paragraph()
    p_customer.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    # --- 添加文字 ----
    run_text_c = None
    if sex == '男':
        run_text_c = p_customer.add_run('尊敬的 %s 先生' % name)
    elif sex == '女':
        run_text_c = p_customer.add_run('尊敬的 %s 女士' % name)
    run_text_c.font.size = Pt(20)

    # ----- 段落创建P3 -------
    p3 = word_document.add_paragraph()
    # --- 添加文字 ----
    run_text_3 = p3.add_run(
        '    文字是心灵的港湾，是我们与世界相连接的桥梁。在文字的世界里，我们可以感受到历史的沧桑，体味生活的美好。')
    run_text_3.font.size = Pt(16)

    # ----- 段落创建P4 公司logo图片-------
    p4 = word_document.add_paragraph()
    p4.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    # --- 添加文字 ----
    run_text_4 = p4.add_run()
    run_text_4.add_picture(os.path.join(path, "pic/logo.png"), width=Mm(40))

    word_document.save(os.path.join(path, "doc/VIP/%s.docx") % name)


def template2(name):
    # 创建word文档对象
    word_document = docx.Document()
    word_document.styles['Normal'].font.name = u'微软雅黑'
    word_document.styles['Normal'].element.rPr.rFonts.set(qn('w:eastAsia'), u'微软雅黑')  # 中文

    # ----- 段落创建P1 -------
    p1 = word_document.add_paragraph()
    p1.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    # --- 添加文字 ----
    run_text_1 = p1.add_run('Brian大会')
    run_text_1.font.name = u'宋体'
    run_text_1.element.rPr.rFonts.set(qn('w:eastAsia'), u's宋体')
    run_text_1.font.size = Pt(20)

    # ----- 段落创建P2 -------
    p2 = word_document.add_paragraph()
    p2.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    # --- 添加文字 ----
    run_text_2 = p2.add_run('邀请函')
    run_text_2.font.size = Pt(36)

    # ----- 段落创建p customer -------
    p_customer = word_document.add_paragraph()
    p_customer.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    # --- 添加文字 ----
    run_text_c = p_customer.add_run('尊敬的 %s 老师' % name)
    run_text_c.font.size = Pt(20)
    run_text_c.font.color.rgb = RGBColor(177, 23, 79)  # 改变颜色

    # ----- 段落创建P3 -------
    p3 = word_document.add_paragraph()
    # --- 添加文字 ----
    run_text_3 = p3.add_run(
        '    文字是心灵的港湾，是我们与世界相连接的桥梁。在文字的世界里，我们可以感受到历史的沧桑，体味生活的美好。')
    run_text_3.font.size = Pt(16)

    # ----- 段落创建P4 公司logo图片-------
    p4 = word_document.add_paragraph()
    p4.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    # --- 添加文字 ----
    run_text_4 = p4.add_run()
    run_text_4.add_picture(os.path.join(path, "pic/logo.png"), width=Mm(40))

    word_document.save(os.path.join(path, "doc/GUEST/%s.docx") % name)


# 以上为模板, 以下为控制, 读出数, 然后分模板, 进行创建word
def main_creator():
    wb = openpyxl.load_workbook(os.path.join(path, "VIPLIST.xlsx"))
    ws = wb.worksheets[0]

    for r in list(ws.iter_rows())[1:]:
        row = [data.value for data in r]
        if row[2] == '嘉宾':
            template2(row[0])
        elif row[2] == "媒体":
            template1(row[0], row[1])


if __name__ == '__main__':
    main_creator()
