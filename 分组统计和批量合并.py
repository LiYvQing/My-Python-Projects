import pandas as pd
import os

# 1. 设定文件夹路径（你的“门店三个月”文件夹）
folder_path = r"C:\\Users\\11926\\Desktop\\门店三个月"
all_data = []

# 2. 遍历文件夹，把所有 Excel 读进来
for filename in os.listdir(folder_path):
    if filename.endswith(".xlsx"):
        file_path = os.path.join(folder_path, filename)
        df_single = pd.read_excel(file_path)
        all_data.append(df_single)
        print(f"成功读取：{filename}")

# 3. 把三个月的数据拼成一个大表
result = pd.concat(all_data, ignore_index=True)
print("\\n--- 三个月数据合并成功 ---")

# 4. 对合并后的总表，进行部门分组算平均值和总和
avg_salary = result.groupby("部门")["工资"].mean()
print("\\n各部门平均工资：")
print(avg_salary)

total_salary = result.groupby("部门")["工资"].sum()
print("\\n各部门工资总和：")
print(total_salary)

# 5. 将最终合并的总表保存到桌面
result.to_excel(r"C:\\Users\\11926\\Desktop\\合并后的总表.xlsx", index=False)
print("\\n所有表格已成功合并并保存！")