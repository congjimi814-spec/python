# 导入
# import 模块名(逗号分隔)                 模块名.功能名
import random
print(random.randint(1,10))

# import 模块名 as 别名                  别名.功能名
import random as rd
print(rd.randint(1,10))

# from 模块名 import 功能名              功能名
from random import randint
print(randint(1,10))


# from 模块名 import 功能名 as 别名      别名
from random import randint as rd
print(rd(1,10))

# from 模块名 import *                  功能名
from random import *
print(randint(1,10))
