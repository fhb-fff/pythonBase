dic_name = {}
print(dic_name)
print(type(dic_name))
b = [1, 2, 3, 4, 5, 6]
del b[0]
print(b)
info = ["汉族", "爱好篮球", "群众"]
a = {"name": "海洋", "age": 18, "length": 1.85, "isLearnPython": True, "info": info}
print(a)
name = a["name"]
print(name)
a["name"] = "小海"
print(a)
a["tc"] = "跑步"
print(a)

b = a.keys()
print(b)

c = a.values()
print(c)

d = a.items()
print(d)

e = a.get("info")
print(e)
