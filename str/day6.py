# # 1.不同的变量分别创建 字符串 、 元组 、 列表、 集合 、 字典
# # 用这个双星号'**' 迭代连接上面5个类型输出为字符串，在切割成列表，如果是集合，强转回集合
# # 字典 只需要连接KEY
a = "**"
aa = "111100"
aa = a.join(aa)
print(aa)
bb = ("1", "1.1", "bool(1)", "1")
bb = a.join(bb)
print(bb)
bb = bb.split(a)
print(bb)  # ['1', '1.1', 'bool(1)', '1']
print(tuple(bb))  # ('1', '1.1', 'bool(1)', '1')
c = tuple(bb)
print(list(c))
cc = ["11", "22", "33", "44"]
cc = a.join(cc)
print(cc)
print(cc.split(a))
dd = {"1", "1.1", "bool(1)", "1"}
dd = a.join(dd)  # **把dd这个集合的所有元素给连接起来
print(dd)  # 字符串  bool(1)**1.1**1
dd = dd.split(a)  # ** 又给分割开 dd-->变成列表
print(dd)  # ['1', '1.1', 'bool(1)']
d = set(dd)  # 把dd列表 强转 回 集合
print(tuple(d), "##################")
print(d)  # {'1', '1.1', 'bool(1)'}
ee = {"name": "海洋", "age": "10086", "sg": "159845"}
# key 键  value 值
print(a.join(ee.values()))  # 海洋**10086**159845
ee = a.join(ee.keys())  # name**age**sg
print(ee)

# 2.五种方式输出如下: "我叫{你的名字}，年龄{你的年龄}岁了，身高{你的身高}米"
# % format f-string
name = input("请输入你的名字：")
age = int(input("请输入你的年龄："))
length = float(input("请输入你的身高："))  # 输入值都是字符串
aa = {"name": name, "age": age, "length": length}
print("我叫%(name)s,年龄%(age)d岁了,身高%(length).2f" % aa)  # 第二种
print("我叫{}，年龄{}岁了，身高{}米".format(name, age, length))  # 第三种
print(f"我叫{name}，年龄{age}岁了，身高{length}米")  # 第四种
print("我叫%s,年龄%d岁了,身高%.3f米" % (name, age, length))  # 第一种
