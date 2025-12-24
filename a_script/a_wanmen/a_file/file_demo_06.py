"""
    测试前, 先删除以下路径的文件
    - ../../../b_resources/a_wanwen/a_file/demo06/staff/*
"""
import openpyxl
import os

path = r"../../../b_resources/a_wanwen/a_file/demo06"

# 加载excel
wb = openpyxl.load_workbook(os.path.join(path, "staffinfo.xlsx"))
ws = wb['Sheet1']

# ws.rows 返回一个生成器对象, 但是我们取值需要从第二行开始取值.
# 可以使用推导列表把对象取出来放在list里面, 然后进行切片取值.
ws = [x for x in ws.rows]

for x in ws[1:]:
    print(x[0].value, x[1].value)
    os.mkdir(os.path.join(path, "staff", x[0].value))
