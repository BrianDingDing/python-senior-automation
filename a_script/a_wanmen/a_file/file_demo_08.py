"""
    综合案例: 文件整理

    测试前, 随意把以下文件重命名
    - ../../../b_resources/a_wanwen/a_file/demo08/*
"""
import os
import time
import shutil


def file_copy(src_path, bak_path, _file, _type):
    m_time = os.path.getmtime(os.path.join(src_path, _file))
    real_time = time.localtime(m_time)
    dt = time.strftime("%Y-%m-%d", real_time)
    year, month, day = dt.split("-")

    # 判断是否有年目录存在
    if os.path.exists(os.path.join(bak_path, _type, year)):

        # 判断是否有月目录存在
        if not os.path.isdir(os.path.join(bak_path, _type, year, month)):
            # 特别注意mkdir/makedirs, makedirs可以夸好多目录创建
            os.makedirs(os.path.join(bak_path, _type, year, month))
    else:
        # 年目录不存在, 那么就一次性创建年/月目录再复制
        os.makedirs(os.path.join(bak_path, _type, year, month))

    # 把文件复制过去
    shutil.copy(os.path.join(src_path, _file), os.path.join(bak_path, _type, year, month, _file))


source_path = r"../../../b_resources/a_wanwen/a_file/demo08/file"
backup_path = r"../../../b_resources/a_wanwen/a_file/demo08/sort"

for file in os.listdir(source_path):
    if '.txt' in file:
        file_copy(source_path, backup_path, file, 'txt')
    elif '.png' in file:
        file_copy(source_path, backup_path, file, 'png')
