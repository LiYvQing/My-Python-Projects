import os
import shutil # 这是一个专门用来“移动/复制”文件的新工具
import tkinter as tk
from tkinter import messagebox, filedialog

def 自动分类():
    文件夹路径 = filedialog.askdirectory(title="请选择要整理的文件夹")
    if not 文件夹路径: return

    try:
        # 【进货】：拿出所有文件
        文件列表 = os.listdir(文件夹路径)
        
        # 提前定义好分类文件夹
        分类夹 = {
            "图片": [".jpg", ".png", ".jpeg"],
            "文档": [".doc", ".docx", ".txt"],
            "表格": [".xlsx", ".xls", ".csv"],
            "压缩包": [".zip", ".rar"]
        }
        
        # 统计整理了多少个
        count = 0
        
        # 【加工】：循环每个文件
        for 文件名 in 文件列表:
            旧路径 = os.path.join(文件夹路径, 文件名)
            
            # 如果是文件夹，就跳过，别动它
            if os.path.isdir(旧路径):
                continue
                
            # 拿文件的后缀（比如 .jpg）
            后缀 = os.path.splitext(文件名)[1].lower()
            
            # 判断后缀属于哪个分类
            for 类别, 后缀列表 in 分类夹.items():
                if 后缀 in 后缀列表:
                    # 创建对应的文件夹（如果已经有了就不建）
                    目标文件夹 = os.path.join(文件夹路径, 类别)
                    os.makedirs(目标文件夹, exist_ok=True)
                    
                    # 把文件移过去！（这就是新工具 shutil.move）
                    shutil.move(旧路径, os.path.join(目标文件夹, 文件名))
                    count += 1
                    break # 找到了分类就跳出里面这层循环
                    
        # 【出货】
        messagebox.showinfo("成功", f"整理完毕！共移动了 {count} 个文件。")
        
    except Exception as e:
        messagebox.showerror("错误", f"整理失败：{e}")

# ===== 界面（一模一样的配方） =====
window = tk.Tk()
window.title("桌面清道夫")
window.geometry("300x200")

label = tk.Label(window, text="一键整理杂乱文件", font=("黑体", 12))
label.pack(pady=30)

btn = tk.Button(window, text="选择文件夹开始整理", command=自动分类, bg="lightblue")
btn.pack()

window.mainloop()