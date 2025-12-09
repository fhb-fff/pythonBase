# python中扩展名为.py的文件就是模块
# 文件的名称就是模块的名称
# 使用import语句导入模块
# import 模块1,模块2
import time
import random

random

print("aaaaaaaaaaaaaa")
time.sleep(2)
print("bbbbbbbbbbbbb")

print(random.random())

print(random.random() * 10)

print(random.randint(2, 12))

# 使用from-import 语句导入模块
# from 模块名 import 变量、函数名、类名
# from time import sleep

# def sleep(a):
#     print(a)

# sleep(3)

from time import *

# print(2222)
# sleep(2)

# print(localtime())
# print(333333)

# as 重命名 from ...里面 import导入 sleep睡眠 as 重命名
from time import sleep as sp

sp(2)


def sleep():
    pass
