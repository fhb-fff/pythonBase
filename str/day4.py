# 字符串的查找与替换的方法
# 1.find()方法 查找 找到
# find(sub,start,end) sub = 子串 atart = 开始 end = 结束
words = "春眠不觉晓，处处闻啼鸟"
# method 方法
result_one = words.find("不")  # 返回的是对应的子串所在的位置
print(result_one)
result_two = words.find("觉", 4, 6)
print(result_two)
print(words.find("处处闻啼鸟"))

# replace()方法  替换的意思
words = "春眠不觉晓，处处闻啼鸟 春眠不觉晓，处处闻啼鸟"
new_words = words.replace("处处", "树叶")
print(new_words)
new_words2 = words.replace("春眠不觉晓", "树叶", 1)
print(new_words2)

words = "春眠不觉晓，处处闻啼鸟 春眠不觉晓，处处闻啼鸟"
spl_words = words.split()
print(words)
print(spl_words)
print(len(spl_words))
print(list(words))
spl_words2 = words.split(sep="，")  # split("，")
print(spl_words2)
print(len(spl_words2))
spl_words2 = words.split(sep="，", maxsplit=2)  # 指定分割次数maxsplit为2
print(spl_words2)  # ['春眠不觉晓'，'处处闻啼鸟']
print(len(spl_words2))  # spl_words2对应列表里面是4个元素
spl_words2 = words.split("，", 2)
print(spl_words2)
