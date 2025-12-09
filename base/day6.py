# reasoning 推理 content 内容
# # class 类   cat 猫   house 家 房子  person 人类
# super 上级 父级  超级  test 测试   file 文件
# telephone 手机号   gender 性别
# manager  管理者    init 初始化 show 显示  save 保存   main 主要 （主函数）
# load 加载   menu 菜单   method 方法  write 写
# read 读  result 结果  id 身份
# none 否定  or 或  and 和
# in 在...里面  is 是    as 把...当做     not 不是
# 关键字：python语言预先定义好、具有特定含义的标识符，用于记录特殊值或表示程序结构。
# print(id(222)) #140715804561224

# 算术运算符
a = 2
b = 8
c = a + b
# print(a + b)
# print(c)
c = a - b
# print(c)
c = a * b
# print(c)
c = a / b  # a是int类型  b是int类型 c是 0.25 浮点类型
# print(c) #0.25
c = a // b  # 获取商的整数部分
# print(c)
d = 10
f = 3  # d//f = 3.333  整数部分就是3
# print(d // f)
# print(d % f)  # 10/3=3 余 1   1是余数

c = a % b  # 获取余数
# print(c)  # 2

c = a**b
# print(c)  # 2的8次幂  2*2*2*2*2*2*2*2=256

# print(10 + True)  # True = 1 False = 0

#########赋值运算符#############
a = 2
b = 8

a += b  # a = a + b
# print(a)

# a = 10
a -= b  # a = a-b
# print(a)  # a = 2

a *= b  # a = a*b  a=2 b =8
# print(a)

# /= //= %= **=

###########比较运算符#################
a = 2
b = 8
c = a == b  # a == b 为false  c=false 相当于对比俩个值
# print(a == b)
# print(c)
c = "aa" == "aa"
# print(c)
# print(a != b)  # 2!=8  ！= 不等于
c = a > b
# print(c)
c = a < b
c = a >= b  # 2>=8 false

########逻辑运算符###########
result = 2 + 3 or None  # 逻辑或
# print(result)

result = 0 or 3 + 5
# print(result)

result = 3 - 3 and 5  # 逻辑与
# print(result)

result = 3 and 5 - 1
# print(result)

result = not (10 - 2)  # not true =false
# print(result)
# print(not False)

words = "abcdef"
# print("f" in words)
# print("a" not in words)

#############身份运算符##############
a = b = 10
print(a is b)

a_address = id(a)  # 140715804554440
print(a_address)
b_address = id(b)  # 140715804554440
print(b_address)
