str_1 = "我们一起学人工智能，python是基础"
str_list = str_1.split("，")
print(str_list)
bb = str_1.replace("人工智能", "AI")
print(bb)
print(str_1[::3])
xk = "爬虫"
cc = str_1[4:9]
print(cc)
print(f"我们一起学人工智能，python{xk}是基础")


# 1.把上面的字符串转成列表
# 2.操作列表  在列表最后面 加一个item “你好”
# 3.操作列表  在学 和 人工 之间插入一个 “超级”
# 4.在把上面操作的列表 用“#”给我拼接成字符串

print(list(str_1))
str_2 = ["我们一起学人工智能，python是基础"]
str_lst = str_2.append("你好")
print(str_list)

str_list = list(str_1)
print("转换后的列表：", str_list)
str_list.append("你好")
print("添加'你好'后的列表：", str_list)
kk = str_list.index("学")
str_list.insert(kk + 1, "超级")
resurt_str = "#".join(str_list)
print("拼接后的字符串：", resurt_str)
