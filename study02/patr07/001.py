# 异常捕获
try:
    print("123132")
    # print(name)
    print("123132")
except NameError:      #捕获特定异常
    print("程序出错")
except Exception as e: #捕获所有异常
    print("程序出错", e)

finally:               #无论是否正常运行,finally都会执行
    print("程序结束(一般用于资源释放)")