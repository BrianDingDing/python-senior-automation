import os.path

import openpyxl


def data():
    """
        读取excel数据
    """

    # 原始数据列表
    path = r"../../../../b_resources/a_wanwen/b_ms/demo05"
    order_list_original = []

    wb = openpyxl.load_workbook(os.path.join(path, "student_info.xlsx"))
    ws = wb.active
    for x in list(ws.iter_rows(max_col=2))[1:]:
        row = [_data.value for _data in x]
        order_list_original.append(row)

    # 按照分数排序
    order_list_original = sorted(order_list_original, key=lambda x: x[1], reverse=True)
    # print(order_list_original)

    # 因为有分数相同的, 需要制作名词字典
    student_order_dict = {}
    # 做一个比较用于查询是否有同分的问题
    temp_compare = 0
    rank = 0
    for x in order_list_original:
        if x[1] != temp_compare:
            rank += 1  # 遇到非同分的rank值增长.
            temp_compare = x[1]  # 当前值赋值给temp, 用于下次比对.
        student_order_dict[x[0]] = [x[1], rank]  # 向字典添加学员信息
    # print(student_order_dict)

    # ----下边把信息带进来--------
    parent_wb = openpyxl.load_workbook(os.path.join(path, "parent_info.xlsx"))
    parent_ws = parent_wb.active

    # 调用家长的表的循环, 然后与学生的list进行合并.
    for x in list(parent_ws.iter_rows())[1:]:
        row = [_data.value for _data in x]

        # 两张表唯一共同的字段是学生的名字, 这就是一个简单的vlookup
        temp_list = student_order_dict[row[0]]
        # 这里要使用extend(可迭代对象), 不能使用append, 因为有好几个数字.
        temp_list.extend([row[1], row[2]])
        student_order_dict[row[0]] = temp_list
    # print(student_order_dict)

    return student_order_dict


if __name__ == '__main__':
    data()
