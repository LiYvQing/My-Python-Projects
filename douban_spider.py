import requests
from bs4 import BeautifulSoup
import pandas as pd

# 1. 豆瓣的网址
url = "https://movie.douban.com/top250"

# 2. 【关键】伪装成普通浏览器，不然豆瓣会拒绝我们
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}

# 3. 发送请求，带上伪装
response = requests.get(url, headers=headers)
response.encoding = 'utf-8'

# 4. 解析网页
soup = BeautifulSoup(response.text, "html.parser")

# 5. 找电影列表（按F12发现，每部电影都在 class="item" 的 div 里）
movies = soup.find_all("div", class_="item")

movies_data = []

for movie in movies:
    # 6. 抠出电影名和评分
    title = movie.find("span", class_="title").text
    rating = movie.find("span", class_="rating_num").text
    
    # 打包存进列表
    movies_data.append({"电影名": title, "评分": rating})

# 7. 存成 Excel
df = pd.DataFrame(movies_data)
df.to_excel("豆瓣Top25.xlsx", index=False)

print(f"太棒了！成功抓取了 {len(movies_data)} 部电影！")