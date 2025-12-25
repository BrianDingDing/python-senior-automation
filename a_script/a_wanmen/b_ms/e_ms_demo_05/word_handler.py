import os

import docx
from docx.oxml.ns import qn
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.shared import Pt


def batch_pg_add(content, paragraph, space=True):
    for index, text in enumerate(content):
        if space:
            p = paragraph.add_run('   ' + str(index + 1) + '. ' + text + '\n')
        else:
            p = paragraph.add_run(str(index + 1) + '. ' + text + '\n')
        p.font.size = Pt(12)


def letter_template(parent_title, student_name, score, rank):
    word_document = docx.Document()
    word_document.styles['Normal'].font.name = u'微软雅黑'
    word_document.styles['Normal'].element.rPr.rFonts.set(qn('w:eastAsia'), u'微软雅黑')

    # ----- 段落创建P1 -------
    p1 = word_document.add_paragraph()
    p1.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    # --- 添加文字 ----
    run_text_1 = p1.add_run('给家长的一封信')
    run_text_1.font.size = Pt(20)
    run_text_1.font.bold = True

    # ----- 段落创建P2 ------- 学生姓名和家长称呼
    p2 = word_document.add_paragraph()
    p2.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    # --- 添加文字 ----
    run_text_2 = p2.add_run('尊敬的 %s %s : ' % (student_name, parent_title))
    run_text_2.font.size = Pt(12)
    run_text_2.font.bold = True

    # ----- 段落创建P3 ------ 开场文字
    p3 = word_document.add_paragraph()
    p3.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    # --- 添加文字 ----
    run_text_3 = p3.add_run(
        '    文字是心灵的港湾，是我们与世界相连接的桥梁。在文字的世界里，我们可以感受到历史的沧桑，体味生活的美好。')
    run_text_3.font.size = Pt(10)

    # ----- 段落创建P4 ------ 成绩
    p4 = word_document.add_paragraph()
    # --- 添加文字 ----
    run_text_4_1 = p4.add_run('你孩子开学成绩为: \n')
    run_text_4_1.font.size = Pt(14)
    run_text_4_1.font.bold = True

    run_text_4_2 = p4.add_run('语数外三科总分: %s \n' % score)
    run_text_4_2.font.size = Pt(12)

    run_text_4_3 = p4.add_run('班级排名: %s \n' % rank)
    run_text_4_3.font.size = Pt(12)

    # ----- 段落创建P5 ------ 送家长的话
    p5 = word_document.add_paragraph()
    p5.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    # --- 添加文字 ----
    run_text_5 = p5.add_run('送家长的话: ')
    run_text_5.font.size = Pt(12)
    run_text_5.font.bold = True

    # ----- 段落创建P6 ------ 家长的话内容批量处理
    p6 = word_document.add_paragraph()
    # 添加文字
    p1_list = [
        '文字是心灵的港湾; ',
        '是我们与世界相连接的桥梁; ',
        '在文字的世界里; ',
        '我们可以感受到历史的沧桑，体味生活的美好。'
    ]
    batch_pg_add(p1_list, p6)

    # ----- 段落创建P7 ------ 送孩子的话
    p7 = word_document.add_paragraph()
    p7.alignment = WD_PARAGRAPH_ALIGNMENT.LEFT
    # --- 添加文字 ----
    run_text_7 = p7.add_run('送孩子的话: ')
    run_text_7.font.size = Pt(12)
    run_text_7.font.bold = True

    # ----- 段落创建P8 ------ 家长的话内容批量处理
    p8 = word_document.add_paragraph()
    # 添加文字
    p2_list = [
        '文字是心灵的港湾; ',
        '是我们与世界相连接的桥梁, 在文字的世界里; ',
        '我们可以感受到历史的沧桑，体味生活的美好。'
    ]
    batch_pg_add(p2_list, p8, False)

    # ----- 段落创建P9 ------ 时间
    p9 = word_document.add_paragraph()
    p9.alignment = WD_PARAGRAPH_ALIGNMENT.RIGHT
    # 添加文字
    run_text_9 = p9.add_run('2020.8.22')
    run_text_9.font.size = Pt(8)

    path = r"../../../../b_resources/a_wanwen/b_ms/demo05/doc"
    file_save = os.path.join(path, "%s.docx" % student_name)
    word_document.save(file_save)
    return file_save


if __name__ == '__main__':
    letter_template('妈妈', '丁大大', 100, 1)