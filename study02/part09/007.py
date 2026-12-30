# 案例 获取高分电影数据
# 完善

import requests
import csv
from lxml import html

# 常量
MOVIE_LIST_FILE = "csv_data/movie_list.csv"
TMBD_TOP_URL_1 = "https://www.themoviedb.org/movie/top-rated"  # 高分电影榜单的 URL（直接访问，默认获取第 1 页的数据）
TMBD_TOP_URL_2 = "https://www.themoviedb.org/discover/movie/items"  # 高分电影榜单的 URL（第 2 页之后）
TMBD_BASE_URL = "https://www.themoviedb.org"

# 获取信息
def get_movie_info(movie_info_url):
    # 发送请求
    movie_response = requests.get(movie_info_url,timeout = 60 )
    
    # 解析数据
    movie_doc = html.fromstring(movie_response.text)
    movie_names = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/a/text()")
    movie_years = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/h2/span/text()")
    movie_dares = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class = 'release']/text()")
    movie_tags = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class = 'genres']/a/text()")
    movie_cost_times = movie_doc.xpath("//*[@id='original_header']/div[2]/section/div[1]/div/span[@class = 'runtime']/text()")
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
    # 保存所有的电影数据
    all_movies = []

    # 循环获取电影列表，第 1 页到第 5 页
    for page_number in range(1, 6):
        # 发送请求，访问第 page_number 页的数据
        print(f"发送请求，访问第{page_number}页的数据...")
        if page_number == 1:
            response = requests.get(TMBD_TOP_URL_1, timeout=60)
        else:
            response = requests.post(
                TMBD_TOP_URL_2,
                f"air_date.gte=&air_date.lte=&certification=&certification_country=CN&debug=&first_air_date.gte=&first_air_date.lte=&include_adult=false&include_softcore=false&latest_ceremony.gte=&latest_ceremony.lte=&page={page_number}&primary_release_date.gte=&primary_release_date.lte=&region=&release_date.gte=&release_date.lte=&show_me=everything&sort_by=vote_average.desc&vote_average.gte=0&vote_average.lte=10&vote_count.gte=300&watch_region=CN&with_genres=&with_keywords=&with_origin_country=&with_original_language=&with_watch_monetization_types=&with_watch_providers=&with_release_type=&with_runtime.gte=0&with_runtime.lte=400",
                timeout=60
            )
        print("状态码:", response.status_code)
        if response.status_code != 200:
            print("请求失败，跳过解析")
            continue

        # 解析数据
        document = html.fromstring(response.text)
        # 每张电影卡片都有 data-object-id，用 //div[@id=@data-object-id] 选中全部卡片
        movie_list = document.xpath("//div[@id=@data-object-id]")
        print(f"共找到 {len(movie_list)} 部电影")

        # 遍历列表,获取详情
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
