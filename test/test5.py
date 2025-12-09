str_1 = "我们一起学人工智能，python是基础"
str_list = str_1.split("，")
str_1.replace("人工智能", "AI")
str_1[4:9]
str_1[::3]
xk = "、爬虫"
str_3 = "我们一起学人工智能，python{}是基础".format(xk)
str_3 = f"我们一起学人工智能，python{xk}是基础"
print("我们一起学人工智能，python{%s}是基础" % xk)
