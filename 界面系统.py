import pandas as pd
import os
import sys
import sqlite3
import tkinter as tk
from tkinter import messagebox

# ================= 1. 路径防坑补丁 =================
if getattr(sys, 'frozen', False):
    当前路径 = sys._MEIPASS
else:
    当前路径 = os.path.dirname(os.path.abspath(__file__))

# 只写文件名，不要写 C 盘绝对路径！打包的时候会把 db 文件塞进这个目录
数据库路径 = os.path.join(当前路径, "GUI公司.db")

# ================= 2. 初始化数据库 =================
# 必须统一用 数据库路径 这个变量！
连接 = sqlite3.connect(数据库路径)
游标 = 连接.cursor()
游标.execute("CREATE TABLE IF NOT EXISTS 员工表 (姓名 TEXT, 部门 TEXT, 工资 INTEGER)")
连接.commit()
连接.close() # 建完表马上关掉，防止文件被一直占用

# ================= 3. 核心功能 =================
def 添加员工():
    姓名 = 输入姓名.get()
    部门 = 输入部门.get()
    工资 = 输入工资.get()
    
    if not 姓名 or not 部门 or not 工资:
        messagebox.showwarning("提示", "请把信息填完整！")
        return
        
    try:
        连接 = sqlite3.connect(数据库路径)
        游标 = 连接.cursor()
        # 1. 存进数据库
        游标.execute(f"INSERT INTO 员工表 VALUES ('{姓名}', '{部门}', {工资})")
        连接.commit()
        
        # ================= 新增：生成 Excel 表格 =================
        # 2. 把最新的数据全查出来
        游标.execute("SELECT * FROM 员工表")
        最新数据 = 游标.fetchall() 
        
        # 3. 用 pandas 变成表格
        # columns 是给表格加表头，顺序对应你数据库里的列
        df = pd.DataFrame(最新数据, columns=["姓名", "部门", "工资"])
        
        # 4. 保存到代码所在的同一个文件夹里
        表格路径 = os.path.join(当前路径, "员工信息表.xlsx")
        df.to_excel(表格路径, index=False)
        # =======================================================
        
        连接.close()
        
        # 弹窗提示客户
        messagebox.showinfo("成功", f"员工 {姓名} 已录入！\\\\n已自动生成并更新【员工信息表.xlsx】")
        
    except Exception as e:
        messagebox.showerror("错误", f"录入失败：{e}")
# 把你的这段代码，插在 def 添加员工(): 结束之后
def 查数据():
    try:
        连接 = sqlite3.connect(数据库路径)
        游标 = 连接.cursor()
        游标.execute("SELECT * FROM 员工表")
        所有员工 = 游标.fetchall()
        连接.close()
        
        结果文字 = ""
        if len(所有员工) == 0:
            结果文字 = "当前没有任何员工数据。"
        else:
            for 员工 in 所有员工:
                结果文字 += f"姓名:{员工[0]} | 部门:{员工[1]} | 工资:{员工[2]}\\n"
                
        messagebox.showinfo("所有员工数据", 结果文字)
    except Exception as e:
        messagebox.showerror("错误", str(e))
# ================= 3. 界面搭建 =================
window = tk.Tk()
window.title("员工管理系统 V1.0")
window.geometry("300x350")

tk.Label(window, text="姓名：").pack()
输入姓名 = tk.Entry(window)
输入姓名.pack(pady=5)

tk.Label(window, text="部门：").pack()
输入部门 = tk.Entry(window)
输入部门.pack(pady=5)

tk.Label(window, text="工资：").pack()
输入工资 = tk.Entry(window)
输入工资.pack(pady=5)

# 按钮：点击执行“添加员工”函数
tk.Button(window, text="录入系统", command=添加员工, bg="lightgreen").pack(pady=20)
tk.Button(window, text="查看所有员工", command=查数据, bg="lightblue").pack(pady=10)

window.mainloop()