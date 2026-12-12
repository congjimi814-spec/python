# 读与写文件

# ========== 一、读取文件 ==========
# open(文件名, 模式, encoding=编码)
#   模式 r = read 只读；encoding="utf-8" 防止中文乱码
f = open("text_read.txt", "r", encoding="utf-8")

# read()：一次性读取全部内容，返回一个字符串
# content_1 = f.read()
# print(content_1)

# readlines()：按行读取，返回一个列表，每个元素是一行（带换行符 \n）
content_2 = f.readlines()
for line in content_2:
    print(line.strip())          # strip() 去掉行首行尾的空白（含 \n）

# 关键点：文件读完指针就停在末尾了。
# 上面 readlines() 已经读到结尾，此处再 readline() 只会得到空字符串，
# 所以先关闭，再重新打开一次来演示 readline()。
f.close()

f = open("text_read.txt", "r", encoding="utf-8")
# readline()：一次只读一行，返回一个字符串（带换行符 \n）
content_3 = f.readline()
print(content_3.strip())
f.close()

# ========== 二、写入文件 ==========
# 模式 w = write 写入：文件不存在会新建，存在会先清空原内容
# 模式 a = append 追加：在文件末尾接着写，不清空
# 这里用一个新文件练习写，避免把上面用于读的 text.txt 覆盖掉
f = open("text_write.txt", "w", encoding="utf-8")
f.write("第一行内容\n")                        # write()：写入一个字符串
f.write("第二行内容\n")
f.writelines(["批量写入 A\n", "批量写入 B\n"])  # writelines()：写入一个字符串列表
f.close()

# ========== 三、推荐写法：with 语句 ==========
# with 会自动关闭文件，即使中间出错也不会忘记 close()
with open("text_read.txt", "r", encoding="utf-8") as f:
    for line in f:                              # 直接遍历文件对象，一次读一行
        print(line.strip())
