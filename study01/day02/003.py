# dictionary 键值对
abbr_dict = {
    "YYDS": "永远的神",
    "YS": "原神",
    "LOL": "英雄联盟",
}
abbr_dict["mrfz"] = "明日方舟"  # 添加键值对
abbr_dict["LOL"] = "League of Legends"  # 修改键值对

x = input("请输入缩写：")
if x in abbr_dict:
    print(abbr_dict[x])
else:
    print("没有这个缩写")
    print("当前已有" + str(len(abbr_dict)) + "个缩写")