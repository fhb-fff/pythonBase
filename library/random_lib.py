# 库（library）
# python库中提供大量函数和方法
# 两种类型：标准库（standard Library） 和 第三方法（Third Party Library）
# 标准库：random、time、turtie、as、sys、math
# 第三方库：jieba、WordCloud

# 随机数工具：randow库
import random

# 日期时间工具类：time库
import time

time1 = time.time()
print(f"1970年1月1日0时0分0秒到time1获取到的秒数是{time1}")

print(random.randint(1, 10))  # 生成1-10之间的随机整数
print(random.random())  # 生成0-1之间的随机小数
print(random.uniform(2, 6))  # 生成1-10之间的随机小数
print(random.choice([1, 3, 5]))  # 从列表、元组、集合中随机选取一个元素
print(random.choice([1, 22, 8, 27, 8]))
print(random.randrange(1, 10, 3))
a = [1, 3, 5, 7, 9, 11]
random.shuffle(a)
print(a)

b = random.sample(a, 4)
print(b)

# time()函数 返回当前时间的时间数
# 从世界标准时间1970年1月1日0时0分0秒到现在的总秒数
time2 = time.time()
print(f"1970年1月1日0时0分0秒到time2获取到的秒数是{time2}")
print(time2 - time1)  # 1763364451.2446241
# 1s=1000ms=1000000us

print(time.localtime())

print(time.gmtime())

print(time.strftime("%Y-%m-%d %H--%H--%S"))
print(time.strftime("%M:%M:%S"))

as_time = time.asctime()
print(as_time)

print(time.ctime())
print(time.ctime(36.36))

ctime = time.ctime()
print(time.strptime("Set,ll Apr 2023 11:55:42", "%a,%d %b %Y %H:%M:%S"))
