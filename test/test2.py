a = "鹅，鹅，鹅，曲项向天歌，白毛浮绿水，红掌拨清波"
# 1. 找到向所在的位置索引=
b = a.find("向")
print(b)
b = a.find("鹅")
print(b)
c = a.find("好")
print(b)
# 替换方法
# 3.“绿水” 替换成 “青山”
b = a.replace("绿水", "青山")
print(b)
b = a.replace("鹅", "鸭子", 2)
# 分割
# 5.用“, ”分割字符
b = a.split("，")
print(b)
b = a.split("，", 2)
print(b)
# 5.用“白”分割字符
b = a.split("白")
print(b)
