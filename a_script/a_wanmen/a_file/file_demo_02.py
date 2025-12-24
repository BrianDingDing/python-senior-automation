"""
    桌面数据整理 (基于名字)

    测试前, 先删除以下路径的文件
    - b_resources/a_wanwen/a_file/demo02/bak_folder/html/*
    - b_resources/a_wanwen/a_file/demo02/bak_folder/txt
"""
import os
import shutil

path = r"../../../b_resources/a_wanwen/a_file/demo02/test1_folder"
bak_path = r"../../../b_resources/a_wanwen/a_file/demo02/bak_folder"

for filepath, folders, files in os.walk(path):
    for file in files:

        if '.txt' in file:
            txt_bak_path = os.path.join(bak_path, "txt")
            if not os.path.exists(txt_bak_path):
                print('txt do not exists and create folder')
                os.mkdir(txt_bak_path)

            print(os.path.join(filepath, file))

            # shutil.move: 移动
            shutil.copy(os.path.join(filepath, file), os.path.join(txt_bak_path, file))

        elif '.html' in file:
            print(os.path.join(filepath, file))
            shutil.copy(os.path.join(filepath, file), os.path.join(bak_path, "html", file))
