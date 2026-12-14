import os
import tkinter as tk
from tkinter import messagebox

def 定时关机():
    # 拿输入框里的时间
    秒数 = 输入框.get()
    if not 秒数.isdigit():
        messagebox.showerror("错误", "请输入纯数字的秒数！")
        return
    
    try:
        # 执行关机命令
        os.system(f"shutdown -s -t {秒数}")
        messagebox.showinfo("成功", f"电脑将在 {秒数} 秒后关机！\\\\n快去保存你的游戏！")
    except Exception as e:
        messagebox.showerror("错误", str(e))

def 取消关机():
    os.system("shutdown-a")
    messagebox.showinfo("提示", "关机计划已取消！")

# ================= 界面 =================
window = tk.Tk()
window.title("电脑定时小助手")
window.geometry("300x200")

tk.Label(window, text="请输入多少秒后关机：", font=("黑体", 12)).pack(pady=10)

输入框 = tk.Entry(window)
输入框.pack(pady=5)

tk.Button(window, text="开始倒计时关机", command=定时关机, bg="red", fg="white").pack(pady=10)
tk.Button(window, text="取消关机（救命按钮）", command=取消关机, bg="lightgreen").pack()

window.mainloop()