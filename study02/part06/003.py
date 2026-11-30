# 属性:实例属性(独立属性) 类属性(共享属性)

class Car:

    #类属性
    wheel = 4 #轮胎数量为4

    # 实例属性
    def __init__(self,brand,price):   
        self.brand = brand
        self.price = price

    #实例方法
    def running(self):
        print(f"{self.brand}正在行驶......")

    def total_price(self,discount,rate):
        total_cost = self.price * discount + self.price * rate
        return round(total_cost,2)

c1 = Car("原神",6666)
print(c1.brand)
print(c1.wheel)     #通过实例对象查找属性,先查找实例属性,没有后再查找类属性
