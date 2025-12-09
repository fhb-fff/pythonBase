# 写文件
# white(str) 向文件中写入数据

# +a 追加写入内容
# file = open(
#    "flieLearn/a.txt", mode="+a", encoding="utf-8"
# )  # a.txt文件中的内容abcdefghigkimnoprst

# file.write("python")


file = open("fileLearn/c.txt", mode="", encoding="utf-8")
line1 = file.readable()
print(line1)
file.close()

file.write("5.aigc")

file.close()
