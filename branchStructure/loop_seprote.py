# 循环控制
# 跳出循环控制的关键字 break
# 通过与if配合使用

# while 循环条件：
#   代码段1
#   if 判断条件： 为True
#       break
#   代码段2

num = int(input("请输入一个数字："))
fact = 1
i = 1
while i <= num:
    fact = fact * i  # i = 3 1*2*
    print(f"未执行i+1时i的值：{i}")
    # if i == 4:
    #     break
    i += 1  # 4 i=3+1=4
    print(f"执行了i+1时i的值：{i}")
    if i == 4:
        break

print(f"num!={fact}")

# 循环控制
# 跳出循环控制的关键字 break
# 通过与if配合使用

# for 临时变量 in 目标可迭代对象:
#   代码段1
#   if 判断条件:
#       break
#   代码段2

str_1 = "好好学习，天天，向，上"
for char in str_1:
    # print(f"if判断条件前的每一个字符是：{char}")
    if char == "，":
        # print(f"if判断条件后的每一个字符是：{char}")
        break
    print(f"if判断条件后的每一个字符是：{char}")

# continue 系统关键字 不会使程序跳出整个循环，但会是程序跳出本次循环。
# for 临时变量 in 目标可迭代对象:
#   代码段1
#   if 判断条件:
#       continue
#   代码段2

str_1 = "好好学习，天天，向，上"
for char in str_1:
    # print(f"if判断条件前的每一个字符是：{char}")
    if char == "，":
        # print(f"if判断条件后的每一个字符是：{char}")
        continue
    print(f"if判断条件后的每一个字符是：{char}")


str_1 = "好好学习，天天，向，上"
for char in str_1:
    # print(f"if判断条件前的每一个字符是：{char}")
    if char == "，":
        continue
    else:
        print(f"if判断条件后的每一个字符是：{char}")
