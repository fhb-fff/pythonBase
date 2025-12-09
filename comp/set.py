# 1.集合中的元素是唯一的，互不相同的
# 2.集合中的元素是无序的
# 3.集合中的元素是可以动态改变，动态添加
# 4.元组 列表 字符串 0 1 2
create_list = {10, 3.1415, "python", bool(0)}
print(create_list)
str_1 = "学习python"
set_name = set(str_1)
print(set_name)
tup = (1, 2, 3, "你好", "你好", 3)
print(tup)
# 从元组通过set()强制方法转换的时候，会过滤掉相同元素，只保留元素的唯一性
set2 = set(tup)
print(set2)
set3 = {"你好", 1, 2, 3}
print(set3)
set4 = set()
a = 12
a = "ddfsdf"
a = (5, 3, 5, 5)
set4.add(a)
set4.add(5)
set4.add("ddddd")
set4.add(True)
set4.add(1.333)
set4.remove(a)
set4.discard(1.333)
print(set4)
b = set4.pop()
print(b)
print(set4)
set4.clear()
print(set4)
A = {1, 2, 3, 4, 5}
B = {5, 87, 9, 10, 11}
# A和B的交集
C = A.intersection(B)
print(f"集合C = {C}")
set6 = A.copy()
print(A)
print(set6)
A.update({5, 87, 9})
print(A)
C = A.difference(B)
print(C)

set_one = set("waht")
set_two = set("hat")
print(f"set_one集合：{set_one}  ====  set_two集合：{set_two}")
b = set_one < set_two
print(b)
b = set_one > set_two
print(b)
