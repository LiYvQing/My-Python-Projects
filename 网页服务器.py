from flask import Flask, request
import pandas as pd

app = Flask(__name__)

# 假装这是咱们的数据库（其实是个列表套字典）
员工数据 = [
    {"姓名": "张三", "部门": "技术部", "工资": 15000},
    {"姓名": "李四", "部门": "销售部", "工资": 8000},
    {"姓名": "王五", "部门": "技术部", "工资": 12000}
]
df = pd.DataFrame(员工数据)

# 1. 访问主页，显示一个搜索框
@app.route("/")
def 首页():
    # 下面这段是一堆 HTML 网页代码，不用看懂，就当成一个“带输入框的页面”
    return """
    <h2>欢迎来到员工查询系统</h2>
    <form action="/search">
        请输入部门：<input type="text" name="dept">
        <button type="submit">查询</button>
    </form>
    """

# 2. 处理查询请求
@app.route("/search")
def 查询():
    # 【核心神技】：获取客户在网页输入框里填的字
    客户输入 = request.args.get("dept")
    
    if not 客户输入:
        return "<h3>您还没有输入部门呢！</h3>"
    
    # 用 pandas 筛选数据（老朋友了）
    结果 = df[df["部门"] == 客户输入]
    
    # 如果查不到
    if 结果.empty:
        return f"<h3>不好意思，没有找到【{客户输入}】的人。</h3>"
    
    # 如果查到了，把表格变成 HTML 格式的网页返回
    return f"<h3>查询结果：</h3>{结果.to_html(index=False)}"

if __name__ == "__main__":
    app.run(debug=True)