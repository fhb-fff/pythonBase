x = 50


def func():
    a = 100
    print(a)
    global x  # global 全局
    x = 100


func()

print(x)

# from 从...里面 import导入 as重命名
# return 返回
