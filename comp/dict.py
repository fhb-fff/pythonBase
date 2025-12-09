dic_name = {"海洋"}
print(dic_name)
print(type(dic_name))
info = ["汉族", "爱好篮球", "群众"]
a = {"name": "小明", "age": 18, "length": 1.85, "isLearnPython": True}
print(a)
name = a["name"]
print(name)
# 修改字典中键 对应的值
a["name"] = "小明"
print(a)
# 在字典中增加一个键值对
a["tc"] = "跑步"
print(a)

b = a.keys()
print(b)
# 获取字典中的所有的值
# values方法, 返回一个列表 [] 包含所有的值
c = a.values()
print(c)
d = a.items()
print(d)

# 获取键对应的值
e = a.get("info")
print(e)
print(a.get("aaaa"))
e = a.get("aaaa", "小赵")
print(e)

# 更新 元素
a.update({"name": "小胡", "tc": "跳绳", "hairColor": "blue"})
print(a)

del a["age"]
print(a)

print(len(a))

de = a.pop("name", "您删除的这个元素没有")
print(de)
print(a)
a.popitem()
a.popitem()
print(a)

print("name" in a)
print("name" not in a)
{
    "name": "小明",
    "age": 18,
    "length": 1.85,
    "isLearnPython": True,
    "info": ["汉族", "爱好篮球", "群众"],  # type: ignore
}
