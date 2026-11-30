# 类与对象 魔法方法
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
        return round(total_cost,2)

    #魔法方法
    def __str__(self):
        return f"{self.brand} {self.price}"

    def __eq__(self, other):
        return self.brand == other.brand and self.price == other.price

    def __lt__(self, other):
        return self.price < other.price


c1 = Car("原神",6666)
print(c1)   #自动调用__str__魔法方法

c2 = Car("原神",6666)
print(c2)   #自动调用__str__魔法方法

print(c1 == c2)     #自动调用__eq__魔法方法


print(c1 < c2)      #自动调用__lt__(<)魔法方法