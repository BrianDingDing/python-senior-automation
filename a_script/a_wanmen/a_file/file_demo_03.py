"""
    桌面数据整理 (基于文件大小)
"""
import os

path = r"../../../b_resources/a_wanwen/a_file/demo03"

for filepath, folders, files in os.walk(path):
    for file in files:
        size = os.path.getsize(os.path.join(filepath, file)) / 1024  # B, KB
        if size > 1.0:
            # os.remove(os.path.join(filepath, file))
            print(file)
