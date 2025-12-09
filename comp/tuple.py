# 这就是一个空的元组
()
a = (1, 2, 3)
print(a)
b = (1,)
c = 1, 2, 3, 4
print(c)

str1 = "好好学习"
print(tuple(str1))
list_str = list(str1)
print(list_str)
list_str = ["好", "好", "学", "习"]
print(list_str)
print(tuple(list_str))
c = tuple()
print(c)

color = (0, 0, 255)
print(color)
x, y, d, e, f, g, r = (22, 33, "aa", 1.22, list_str, False, c)
print(f"x的值:{x},y的值:{y},d的值{d},e的值{e},f的值{f},g的值{g},r的值{r}")
aa = (str1, 33, "aa", 1.22, list_str, False, c)
for name in aa:
    print("元组中的每一个元素是: %s " % str(name))

for x, y in (1, 2), (5, 66), (102, 22), (5, 6):
    print("每一个元组中x的值是:%d y的值是:%d " % (x, y))

tuple_create = (True, 12, 1.85, "你好", [1, "你好"], {"age": 18}, (22, 33))
for item in tuple_create:
    print(f"元组中的每一个元素: {item}")
