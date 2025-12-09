# 遍历循环：for语句
# for语句用于实现遍历循环，遍历循环是指在循环在完成对目标对象的遍历
# 其中遍历是指逐个访问目标对象中的数据
# 例如，逐个访问字符串中的每一个字符

# for 临时变量 in 目标对象
#   代码段

str_1 = "学习python"
for char in str_1:
    print(char)

# 字符串 复杂数据类型：元组 列表 集合 字典
aa = (1, 1.12, "1")
for item in aa:
    print(item)

# items方法 代表是 字典中的所有的item的列表
# 一个元素 （item）包含 键 ：值
# 当遍历的时候 就需要两个临时变量 分别去对应取 key ： value
dict_1 = {"name": "xm", "age": 20}
for key, value in dict_1.items():
    print(f"字典中的key:{key} ==== 字典中的value:{value}")

# range（start = 0,stop,stop = 1）函数 生成一个可迭代对象，可迭代的对象是连续的或者有规律的整数
for i in range(9):
    print(i)

for i in range(2, 9):
    print(i)

for i in range(3, 9, 3):
    print(i)

str_2 = "python"
for i in range(len(str_2)):
    print(str_2[i])
