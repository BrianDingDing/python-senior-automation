"""
    测试前, 随意把以下文件重命名
    - ../../../b_resources/a_wanwen/a_file/demo07/dl_basic
    - ../../../b_resources/a_wanwen/a_file/demo07/opencv
"""
import os

path = r"../../../b_resources/a_wanwen/a_file/demo07"

for filepath, folders, files in os.walk(path):
    count = 1

    # 需要以文件夹名字作为文件夹下文件的名字, 同时加上一个序号.
    for file in files:
        # print(filepath)

        # 使用split获取文件夹的名字
        type_name = filepath.split("\\")[-1]
        renamed = type_name + "-" + str(count) + ".png"  # 组合新的名字
        # 注意这里为全路径, 源文件, 目标文件
        os.rename(os.path.join(filepath, file), os.path.join(filepath, renamed))
        count += 1
