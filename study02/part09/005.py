# 案例 获取高分电影数据
# save_all_movies 函数

import requests
import csv
from lxml import html

# 常量
MOVIE_LIST_FILE = "csv_data/movie_list.csv"
TMBD_TOP_URL = "https://www.themoviedb.org/movie/top-rated"
TMBD_BASE_URL = "https://www.themoviedb.org"

# 获取信息
def get_movie_info(movie_info_url):
    # 发送请求
    movie_response = requests.get(movie_info_url,timeout = 60 )
    
    # 解析数据
    movie_doc = html.fromstring(movie_response.text)
    movie_names = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/a/text()")
    movie_years = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/span/text()")
    movie_dares = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[2]/text()")
    movie_tags = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[3]/a/text()")
    movie_cost_times = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[4]/text()")
    movie_scores = movie_doc.xpath("//*[@id='consensus_pill']/div/div[1]/div/div/@data-percent")
    movie_languages = movie_doc.xpath("//*[@id='media_v4']/div/div/div[2]/div/section/div[1]/div/section[1]/p[3]/text()")

    # 返回详情 (构造为字典)
    movie_info = {
        "电影名": movie_names[0].strip() if movie_names else '',
        "年份": movie_years[0].strip() if movie_years else '',
        "上映时间": movie_dares[0].strip() if movie_dares else '',
        "类型": ",".join(movie_tags) if movie_tags else '',
        "时长": movie_cost_times[0].strip() if movie_cost_times else '',
        "评分": movie_scores[0].strip() if movie_scores else '',
        "语言": movie_languages[0].strip() if movie_languages else '',
    }
    # print(movie_info)
    return movie_info

# 保存电影数据, 保存为 csv 文件
def save_all_movies(all_movies):
    with open(MOVIE_LIST_FILE, "w", encoding="utf-8", newline="") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=["电影名", "年份", "上映时间", "类型", "时长", "评分", "语言"])
        writer.writeheader()  # 写入表头
        writer.writerows(all_movies)  # 写入数据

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
