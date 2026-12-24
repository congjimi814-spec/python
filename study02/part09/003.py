# 案例 获取高分电影数据

import requests
import csv
from lxml import html

# 常量
TMBD_TOP_URL = "https://www.themoviedb.org/movie/top-rated"
TMBD_BASE_URL = "https://www.themoviedb.org"

# 获取信息
def get_movie_info(movie_info_url):
    pass

# 保存到csv
def save_all_movies(all_movies):
    pass

# 主函数
def main():
    # 发送请求
    response = requests.get(TMBD_TOP_URL, timeout=60)
    print("状态码:", response.status_code)
    if response.status_code != 200:
        print("请求失败，跳过解析")
        return

    # 解析数据
    document = html.fromstring(response.text)
    # 每张电影卡片都有 data-object-id，用 //div[@id=@data-object-id] 选中全部卡片
    movie_list = document.xpath("//div[@id=@data-object-id]")
    print(f"共找到 {len(movie_list)} 部电影")

    # 遍历列表,获取详情
    all_movies = []
    for movie in movie_list:
        movie_urls = movie.xpath(".//a[starts-with(@href,'/movie/')]/@href")
        if  movie_urls:
            # 电影详情url
            movie_info_url = TMBD_BASE_URL + movie_urls[0]
            # 发送请求
            movie_info = get_movie_info(movie_info_url)
            all_movies.append(movie_info)
    
    # 保存到csv
    save_all_movies(all_movies)


if __name__ == "__main__":
    main()
