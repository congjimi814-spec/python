import sys
from pathlib import Path

# 把脚本的父目录（part05）加入模块搜索路径，这样同级包 m002 才能被找到
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

# package  包
# import 包名.模块名
import m002.m002_1
m002.m002_1.log_separator1()


# from 包名 import 模块名
from m002 import m002_1
m002_1.log_separator2()          # ++++++++++++++++++++++++++++++

# from 包名 import *
from m002 import *
m002_1.log_separator3()          # ******************************

# from 包名.模块名 import 功能名
from m002.m002_1 import log_separator1
log_separator1()                 # ------------------------------

# from 包名.模块名 import *
from m002.m002_1 import *
print(PI)                        # 3.14