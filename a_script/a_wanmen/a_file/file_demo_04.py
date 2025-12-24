"""
    桌面数据整理 (基于创建时间)

    测试前, 先删除以下路径的文件
    - ../../../b_resources/a_wanwen/a_file/demo04/cp_folder/*
"""
import os
import time
import shutil

path = r"../../../b_resources/a_wanwen/a_file/demo04/test01"
cp_path = r"../../../b_resources/a_wanwen/a_file/demo04/cp_folder"

for filepath, folders, files in os.walk(path):
    for file in files:
        # 获取文件修改时间, 返回时间戳
        m_time = os.path.getmtime(os.path.join(filepath, file))
        # 时间戳格式化
        real_time = time.localtime(m_time)
        dt = time.strftime("%Y-%m-%d %H:%M", real_time)
        # print(dt)

        target_time = '2025-10-01 12:00'
        # 把时间戳转为时间数组
        time_array = time.strptime(target_time, "%Y-%m-%d %H:%M")
        my_target_time = float(time.mktime(time_array))

        if my_target_time > m_time:
            print(file, dt)
            shutil.copy(os.path.join(filepath, file), os.path.join(cp_path, file))
