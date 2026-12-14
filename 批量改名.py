import os
import tkinter as tk
from tkinter import messagebox, filedialog

# 1. 造机器（def）
def 批量改名():
    # 【进货】：弹窗让客户选文件夹（这是你学过的 filedialog）
    文件夹路径 = filedialog.askdirectory(title="请选择要改名的文件夹")
    if not 文件夹路径: return

    try:
        # 【进货】：把文件夹里所有的文件名字拿出来
        文件列表 = os.listdir(文件夹路径)
        
        # 【加工】：开始循环改名（for 循环）
        count = 1
        for 旧名字 in 文件列表:
            # 只处理 jpg 或 png 图片
            if 旧名字.endswith(".jpg") or 旧名字.endswith(".png"):
                # 拼出新名字（f-string 字符串拼接）
                新名字 = f"旅游照片_{count}.jpg"
                
                # 把旧路径和新路径拼全
                旧路径 = os.path.join(文件夹路径, 旧名字)
                新路径 = os.path.join(文件夹路径, 新名字)
                
                # 真正执行改名
                os.rename(旧路径, 新路径)
                count += 1 # 计数器加1
                
        # 【出货】：弹窗提示
        messagebox.showinfo("成功", f"改名完成！共修改了 {count-1} 个文件。")
    except Exception as e:
        messagebox.showerror("错误", f"改名失败：{e}")

# 2. 穿衣服（界面，全是你学过的）
window = tk.Tk()
window.title("批量改名工具")
window.geometry("300x200")

label = tk.Label(window, text="一键重命名照片", font=("黑体", 12))
label.pack(pady=30)

btn = tk.Button(window, text="选择文件夹并改名", command=批量改名, bg="lightgreen")
btn.pack()

window.mainloop()