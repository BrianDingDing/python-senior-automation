import os
import openpyxl
from openpyxl.styles import Font, colors, Alignment, Border, Side, Color, Fill

# excel读取全部数据
main_data = {}

# 分公司各自的总成本
individual_cost = {}

# 公司总工资成本
total = 0

# 平均工资
avg_cost_per = {}

# 平均产出 / 总产出
individual_output = {}
avg_output = {}

# 岗位平均工资
avg_pos_cost = {}

# 盈利能力
profit_company = {}

path = r"../../../b_resources/a_wanwen/b_ms/demo04/"

for file in os.listdir(path):
    wb = openpyxl.load_workbook(os.path.join(path, file))
    ws = wb.worksheets[0]

    temp = []
    for r in list(ws.iter_rows())[1:]:
        # 一行数一个list
        row = [data.value for data in r]
        temp.append(row)

    main_data[file.split('.')[0]] = temp

# print(main_data)

# 计算分公司工资成本
for x, y in main_data.items():
    temp = []
    for staff in y:
        temp.append(staff[4])
    individual_cost[x] = sum(temp)
# print(individual_cost)

# 总工资的成本
for _, cost in individual_cost.items():
    total += cost
# print("总工资的成本:", total)

# ----------------计算各个公司的平均工资-------------------------

for company, staffs in main_data.items():
    for company_, cost in individual_cost.items():
        if company_ == company:
            avg_cost_per[company] = cost / len(staffs)
            break
# print("各个公司的平均工资:", avg_cost_per)

# ----------------计算各个公司的平均产出-------------------------
# 先找出每个公司的总产出
for x, y in main_data.items():
    temp = []
    for staff in y:
        temp.append(staff[5])
    individual_output[x] = sum(temp)

for company, staffs in main_data.items():
    for company_, cost in individual_output.items():
        if company_ == company:
            avg_output[company] = cost / len(staffs)
            break
# print("各个公司的平均产出:", avg_output)

# ----------------统计各个岗位的平均工资-------------------------
# 大维度发生了变化, 以岗位为维度
position_list = []
position_dict = {}

# 准备基础数据
for company, staffs in main_data.items():
    for staff in staffs:
        position_list.append(staff)
# print(position_list)

# 重新排列数据, 岗位维度数据获取
for pos in position_list:
    position_dict.setdefault(pos[1], [])
    position_dict[pos[1]].append(pos)
# print(position_dict)

# 计算岗位平均工资
for pos, staffs in position_dict.items():
    total_salary = 0
    for staff in staffs:
        total_salary += staff[4]
    avg_pos_cost[pos] = round(total_salary / len(staffs))
# print(avg_pos_cost)

# ---统计出平均盈利最好的公司---
for company, output in avg_output.items():
    for company_, cost in avg_cost_per.items():
        if company_ == company:
            profit = output - cost
            profit_company[company] = profit
            break

# 排顺序
profit_sort = sorted(profit_company.items(), key=lambda x: x[1], reverse=False)
# print(profit_sort)

# -----写入excel------
wb = openpyxl.Workbook()
ws = wb.worksheets[0]
ws.title = 'MyReport'

# 列宽设置
ws.column_dimensions['F'].width = 18.0
ws.column_dimensions['B'].width = 18.0

# 设置
ws.merge_cells('A1:J1')
ws.cell(1, 1).value = '工资报告'
ws.cell(1, 1).font = Font(name='黑体', size=30)
ws.cell(1, 1).alignment = Alignment(horizontal='center', vertical='center')

ws.merge_cells("B4:C4")
ws.cell(4, 2).value = '公司总工资成本'

border = Border(left=Side(border_style='thin', color='000000'),
                right=Side(border_style='thin', color='000000'),
                top=Side(border_style='thin', color='000000'),
                bottom=Side(border_style='thin', color='000000'))

# 注意有坑
ws.cell(4, 2).border = border
ws.cell(4, 3).border = border

ws.merge_cells("B5:C5")
ws.cell(5, 2).alignment = Alignment(horizontal='center', vertical='center')
ws['B5'].value = total

# 分公司的工资
row = 4
for company, cost in individual_cost.items():
    ws.cell(row, 6).value = company
    ws.cell(row, 7).value = cost
    row += 1

# 岗位平均工资
row = 10
for company, cost in avg_pos_cost.items():
    ws.cell(row, 2).value = company
    ws.cell(row, 3).value = cost
    row += 1

# 平均工资成本
row = 10
for company, cost in avg_cost_per.items():
    ws.cell(row, 6).value = company
    ws.cell(row, 7).value = cost
    row += 1

# 平均产出
row = 16
for company, cost in avg_output.items():
    ws.cell(row, 6).value = company
    ws.cell(row, 7).value = cost
    row += 1

# 平均盈利最好的公司
ws['B25'].value = profit_sort[1][0]
ws['C25'].value = profit_sort[1][1]
ws['C25'].font = Font(size=10, underline='single')

wb.save(os.path.join(path, "company_report.xlsx"))
