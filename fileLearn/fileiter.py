# 迭代是一个过程的多次重复 实现了_iter_()的方法的对象都是可迭代的对象，比如序列，字典，文件

file = open("fileLearn/b.txt", encoding="utf-8")
for line in file:
    print(line, end="********")
file.close()
