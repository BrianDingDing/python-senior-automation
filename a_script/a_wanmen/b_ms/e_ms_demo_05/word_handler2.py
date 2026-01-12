import os

import docx

path = r"../../../../b_resources/a_wanwen/b_ms/demo05"
document = docx.Document(os.path.join(path, "template_letter.docx"))


def add_info_to_template(old_text, new_text):
    all_para = document.paragraphs
    for para in all_para:
        for run in para.runs:
            print(run.text)
            if old_text in run.text:
                run.text = run.text.replace(old_text, new_text)


add_info_to_template('name', '丁大大')
add_info_to_template('score', '300')
add_info_to_template('rank', '1')
document.save(os.path.join(path, "template_letter_test.docx"))
