# csv文件操作
# 1.直接open (与txt文件相同)
with open("csv_1.csv","w",encoding="utf-8") as f:
    f.write("姓名,年龄,性别,爱好\n")
    f.write("小黑,22,男,睡\n")
    f.write("小白,21,女,跑\n")
    f.write("张三,20,男,\"吃,喝,睡\"\n")

# 读
with open("csv_1.csv","r",encoding="utf-8") as f:
    for line in f:
        print(line.strip())

# 2.内置拓展库 csv

import csv

# 写
with open("csv_2.csv","w",encoding="utf-8",newline="") as f:
    writer = csv.DictWriter(f,fieldnames=["姓名","年龄","性别","爱好"])
    writer.writeheader()
    writer.writerow({"姓名":"张三","年龄":"12","性别":"无","爱好":"睡"})

# 读
with open("csv_2.csv","r",encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        print(row)
