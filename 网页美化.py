from flask import Flask, request
import sqlite3
import pandas as pd

app = Flask(__name__)

# ================= 1. 准备一个带样式的网页模板 =================
# 这里用 HTML 写了一个简单的表格样式
HTML模板 = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="utf-8">
    <title>员工管理系统</title>
    <style>
        body { font-family: "Microsoft YaHei"; background-color: #ffe4e1; padding: 50px; }
        .box { background: white; padding: 30px; border-radius: 10px; box-shadow: 0 4px 8px rgba(0,0,0,0.1); width: 600px; margin: 0 auto; }
        input { padding: 8px; width: 200px; margin-right: 10px; }
        button { padding: 8px 15px; background-color: #007BFF; color: white; border: none; border-radius: 5px; cursor: pointer; }
        table { width: 100%; border-collapse: collapse; margin-top: 20px; }
        th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
        th { background-color: #f2f2f2; }
    </style>
</head>
<body>
    <div class="box">
        <h2>🏢 公司员工查询系统</h2>
        <form action="/search" method="get">
            <input type="text" name="dept" placeholder="请输入部门（如：技术部）">
            <button type="submit">一键查询</button>
        </form>
        <hr>
        {结果表格}
    </div>
</body>
</html>
"""

# ================= 2. 初始化数据库（防止没有表） =================
def 初始化数据库():
    连接 = sqlite3.connect("公司.db")
    游标 = 连接.cursor()
    游标.execute("CREATE TABLE IF NOT EXISTS 员工表 (姓名 TEXT, 部门 TEXT, 工资 INTEGER)")
    # 如果表里没数据，塞几个人进去
    游标.execute("SELECT COUNT(*) FROM 员工表")
    if 游标.fetchone()[0] == 0:
        游标.execute("INSERT INTO 员工表 VALUES ('张三', '技术部', 15000)")
        游标.execute("INSERT INTO 员工表 VALUES ('李四', '销售部', 8000)")
        游标.execute("INSERT INTO 员工表 VALUES ('王五', '技术部', 12000)")
    连接.commit()
    连接.close()

初始化数据库()

# ================= 3. 核心路由 =================
@app.route("/")
def 首页():
    # 默认显示所有人
    return 显示数据("")

@app.route("/search")
def 查询():
    客户输入 = request.args.get("dept", "")
    return 显示数据(客户输入)

# ================= 4. 数据处理和网页渲染 =================
def 显示数据(部门名):
    try:
        连接 = sqlite3.connect("公司.db")
        
        # 【核心】查数据库
        if 部门名 == "":
            暗号 = "SELECT * FROM 员工表"
        else:
            暗号 = f"SELECT * FROM 员工表 WHERE 部门 = '{部门名}'"
            
        结果表格 = pd.read_sql(暗号, 连接)
        连接.close()
        
        if 结果表格.empty:
            html表格 = "<p style='color:red;'>没有找到该部门的数据！</p>"
        else:
            # 【神技】把 pandas 表格转成漂亮的带边框的 HTML 表格
            html表格 = 结果表格.to_html(index=False, border=0)
            
        # 把表格塞进咱们的网页模板里
        return HTML模板.replace("{结果表格}", html表格)
        
    except Exception as e:
        return f"服务器出错：{e}"

if __name__ == "__main__":
    print("正在启动网页服务器...")
    app.run(host="0.0.0.0", port=5000, debug=True)