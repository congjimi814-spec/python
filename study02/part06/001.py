# 面向对象编程 (属性与方法)
# 类与对象部分
# 类:
class Car:
    #init:初始化类
    def __init__(self,brand,price):
        self.brand = brand
        self.price = price

    #实例方法
    def running(self):
        print(f"{self.brand}正在行驶......")

    def total_price(self,discount,rate):
        total_cost = self.price * discount + self.price * rate
        return round(total_cost,3)

c1 = Car("AA",6666)
print(c1.__dict__) #字典形式输出C1 属性的全部内容
c1.running()
total = c1.total_price(0.8,0.1)
print("汽车费用为:",total)