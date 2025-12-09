# 条件循环：while语句
# while 循环条件:
#   代码段

n = int(input("请输入一个整型："))
# 实现一个阶乘 1*2*3*4*5*6******n
fact = 1
i = 1
while i <= n:  # n = 4
    fact = fact * i
    print(f"当前fact的值是:{fact}")
    i = i + 1
    print(f"对应的当前i的值是:{i}")
print("n!={}".format(fact))
# 第一次循环
# while i = 1  i<=4  True
# fact=1  fact = 1*1=1
# i = 1+1=2

# 第二次循环
# while i = 2 2<=4 True
# fact = 1*2=2
# i = 2+1 = 3

# 第三次循环
# while i = 3 3<=4 True
# fact =2 fact = 2*3=6  #  fact = fact * i
# i = 3+1 = 4

# 第四次循环
# while i = 4 4<=4 True
# fact = 6*4=24
# i = 4+1=5

# 第五次循环
# while i=5 5<=4 False
# 结束


# while 循环条件:
#   代码段 1
# else:
#   代码段 2

n = int(input("请输入一个整型："))
# 实现一个阶乘 1*2*3*4*5*6******n
fact = 1
i = 1
while i <= n:  # n = 4
    fact = fact * i
    i = i + 1
else:
    print("计算完成，循环正常结束！")
print("n!={}".format(fact))
