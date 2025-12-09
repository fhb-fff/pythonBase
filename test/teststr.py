# 字符串的查找与替换的方法
# 1.find()方法 查找 找到
# find(sub,start,end) sub = 子串 atart = 开始 end = 结束
words = "白毛浮绿水，红掌拨清波"
# method 方法
result_one = words.find("浮")  # 返回的是对应的子串所在的位置
print(result_one)
result_two = words.find("绿", 4, 6)
print(result_two)  # -1 没找到
print(words.find("红掌拨清波"))

# replace()方法  替换的意思
# replace(old , new ,count) old=老 new=新 count=次数
words = "白毛浮绿水，红掌拨清波 白毛浮绿水，红掌拨清波"
new_words = words.replace("红掌", "树叶")
# words 还是  "白毛浮绿水，红掌拨清波 白毛浮绿水，红掌拨清波"
print(words)
print(new_words)  # new_words = 白毛浮绿水，红掌拨清波 白毛浮绿水，红掌拨清波
new_words2 = words.replace("白毛浮绿水", "树叶", 1)
print(new_words2)  # 树叶，红掌拨清波 白毛浮绿水，红掌拨清波

words = "白毛浮绿水，红掌拨清波 白毛浮绿水，红掌拨清波"
spl_words = words.split()  # 默认分割 用的是空格
print(words)
print(spl_words)
print(len(spl_words))
print(list(words))
spl_words2 = words.split(sep="，")  # split("，")
print(spl_words2)  # ['白毛浮绿水，红掌拨清波']
print(len(spl_words2))  # spl_words2对应列表里面是4个元素
spl_words2 = words.split(sep="，", maxsplit=2)  # 指定分割次数maxsplit为2
print(spl_words2)
print(len(spl_words2))
spl_words2 = words.split("，", 2)
print(spl_words2)
