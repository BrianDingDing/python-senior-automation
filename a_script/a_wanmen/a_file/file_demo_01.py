"""
    基础文件获取
"""
import os

path = r"../../../b_resources/a_wanwen/a_file/demo01"

# # os.walk 返回 文件路径, 文件夹, 文件
# for filepath, folders, files in os.walk(path):
#     # print(filepath, folders, files)
#     for file in files:
#         print(os.path.join(filepath, file))

# 把当前的目录的文件和文件夹都输出, 但不循环到里面.
for file in os.listdir(path):
    if '.txt' in file:
        print(file)
