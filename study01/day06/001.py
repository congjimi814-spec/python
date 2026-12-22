# 文件的读取
# f = open("study/day06/test.txt", "r", encoding="utf-8")
# content = f.read()
# print(content)
# f.close()


# with open("study/day06/test.txt", "r", encoding="utf-8") as f:
#     content = f.read()
#     print(content)



# with open("study/day06/test.txt", "r", encoding="utf-8") as f:
#     print(f.readline())   # 读取一行
#     print(f.readline())   # 读取一行


from pathlib import Path

# 用 __file__ 定位同目录文件，无论从哪个目录运行都能找到
file_path = Path(__file__).resolve().parent / "test.txt"
with open(file_path, "r", encoding="utf-8") as f:
    lines = f.readlines()   # 读取所有行到列表中
    for line in lines:
        print(line)   # 打印每一行