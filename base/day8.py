# [] 创建列表，列表是可变的序列，它没有长度限制
a = []
# print(a, type(a))

b = [1, 2, 3, 44, 55]  # 整数列表

c = [1, 2.22, True, "你好"]

str_demo = "破釜沉舟"
# print(int("11"))  bool(1) float('11.11')
# str(1)
# print(str(2) + "")
# list()强行转化列表的方法
# print(list(str_demo))  # ['破', '釜', '沉', '舟']

d = (5, 8, 5, 6)  # 元组
# print(list(d))  # 这是从元组强行转化的列表 [5, 8, 5, 6]
# print(list())  # list() 这个方法即能强转列表，又能创建一个空列表

aa = ["破", "釜", "沉", "舟"]
# 列表是有序号的 0--》"破"  1 --》"釜"  2--》"沉"  3--》"舟"
# for a in aa:  # 按列表的顺序取出所有的元素的同时打印出来
#     print(a)

# print("破")
# print("釜")
# print("沉")
# print("舟")

# 修改列表中的元素
f = [5, 8, 5, 6]
f[0] = 1
print(f)  # [1, 8, 5, 6]
f[2] = 88
print(f)  # [1, 8, 88, 6]

g = [8, 9]
g += f  # g = g+f   g = [8, 9]+[1, 8, 88, 6]
print(g)  # [8, 9, 1, 8, 88, 6]
# len length 长度 元素个数
print(len(g))  # 6
# min()最小 max()最大
print(min(g))  # 1
print(max(g))  # 88

# 追加
g.append(44)
# print(g)  # [8, 9, 1, 8, 88, 6, 44]
# 列表是可以迭代  extend追加 等于+=
h = [2, 2]
g.extend(h)  # g = g+h
print(g)  # [8, 9, 1, 8, 88, 6, 44, 2, 2]
# insrt 插入
g.insert(0, 666)  # index 在坐标0的位置插入一个666
print(g)  # [666, 8, 9, 1, 8, 88, 6, 44, 2, 2]
g.insert(1, "你好")
print(g)  # [666, '你好', 8, 9, 1, 8, 88, 6, 44, 2, 2]

g.pop(1)  # 删除指定坐标的元素
print(g)  # [666, 8, 9, 1, 8, 88, 6, 44, 2, 2]

# remove 移除 指定的元素
g.remove(88)
print(g)

# reverse 是反转 列表中的所有元素
g.reverse()
print(g)  # [2, 2, 44, 6, 8, 1, 9, 8, 666]
# clear 清空
# g.clear()
# print(g) # []

# [2, 2, 44, 6, 8, 1, 9, 8, 666]
# sort排序的意思
g.sort()
print(g)  # [1, 2, 2, 6, 8, 8, 9, 44, 666]
