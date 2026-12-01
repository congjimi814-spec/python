# class case教务系统:
# 代码完善,异常捕获

# 学生类:
class student:
    def __init__(self,name,chinese,math,english):
        self.name = name
        self.chinese = chinese
        self.math = math
        self.english = english

    #返回值变为字符串
    def __str__(self):      
        return f"姓名: {self.name}|语文: {self.chinese}|数学: {self.math}|英语: {self.english}|总分: {self.chinese + self.english + self.math}"

    #修改分数:
    def update_score(self,chinese = None,math = None,english = None):
        if chinese is not None:
            self.chinese = chinese
        if math is not None:
            self.math = math
        if english is not None:
            self.english = english


# 教务管理系统类
class EduManagement:
    system_name = "教务管理系统"

    def __init__(self):
        self.student_list = []   #列表

    # 添加学生成绩
    def add_student(self):
        name = input("姓名:")

        #判断是否存在,不能重复添加:
        for s in self.student_list:
            if s.name == name:
                print("重复了")
                return

        chinese = int(input("语文成绩:"))
        math = int(input("数学成绩:"))
        english = int(input("英语成绩:"))

        #判断是否为 0 ~ 100
        if 0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100:
            stu = student(name,chinese,math,english)
            self.student_list.append(stu)
            print("添加成功")
        else:
            print("成绩有误")

    # 修改学生成绩
    def update_student(self):
        name = input("姓名:")

        #判断是否存在
        for s in self.student_list:
            if s.name == name:
                print(f"当前成绩: {s}")

                chinese = int(input("语文成绩:"))
                math = int(input("数学成绩:"))
                english = int(input("英语成绩:"))

                if 0 <= chinese <= 100 and 0 <= math <= 100 and 0 <= english <= 100:
                    s.update_score(chinese,math,english)
                    print("修改成功")
                    print(f"修改后成绩: {s}")
                    return
                else:
                    print("成绩有误")
                    return
        print("未找到该学生")
    
    # 删除学生成绩
    def delete_student(self):
        name = input("姓名:")

        for s in self.student_list:
            if s.name == name:
                self.student_list.remove(s)
                print("删除成功")
                return
        print("未找到该学生")

    
    
    
    # 查询指定学省成绩
    def query_student(self):
        name = input("姓名:")
        
        for s in self.student_list:
            if s.name == name:
                print(f"学生成绩: {s}")
                return
        print("未找到该学生")
    
    
    
    # 展示全部学生成绩
    def list_student(self):
        for s in self.student_list:
            print(s)
        print("显示完毕")

    #运行系统:
    def run(self):
        print("欢迎使用")

        while True:
            print()
            print("# # # # # # # # # # # # # # # # # # # #")
            print("# 1.添加学生   2.修改学生  3.删除学生 #")
            print("# 4.查询学生   5.所有学生  6.退出系统 #")
            print("# # # # # # # # # # # # # # # # # # # #")
            print()

            choice = input("选择指令:1~6:")

            try:
                match choice:
                    case "1": #添加
                        self.add_student()
                    case "2": #修改
                        self.update_student()
                    case "3": #删除
                        self.delete_student()
                    case "4": #查询指定
                        self.query_student()
                    case "5": #查询全部
                        self.list_student()
                    case "6": #退出
                        print("退出")
                        break
                    case _:
                        print("输入有误")
            except Exception as e:    #1.添加学生时,输入小数会触发异常
                print(f"发生异常: {e}")


if __name__ == "__main__":
    edu1 = EduManagement()
    edu1.run()