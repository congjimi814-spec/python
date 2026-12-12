# json文件 操作

import json

user = {
    "name": "张三",
    "age": 18,
    "gender": "男",
    "hobbies": ["篮球", "足球", "乒乓球"]
}

# 写入json文件
# ensure_ascii=False表示不使用ascii编码，保证中文正常显示(默认为True)
# indent=2表示缩进为2个空格，便于阅读
with open("user.json", "w", encoding="utf-8") as f:
    json.dump(user, f,ensure_ascii=False,indent=2)           

# 读取json文件
with open("user.json", "r", encoding="utf-8") as f:
    user_data = json.load(f)
    print(user_data)
    print(type(user_data))

