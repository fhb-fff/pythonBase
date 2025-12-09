# os模块
# os模块提供是操作文件和目录的函数
# 删除文件，重命名目录或者文件，创建与删除目录、获取当前目录、更改默认目录、获取目录列表等
# 导入os模块

import os

# 1.删除文件
# remove(path) 删除制定目录下文件，如果删除文件不存在，程序会报错

# os.remove("fileLearn/d.txt")

# 2.重命名目录或文件
# 这个方法调用的数据，目标目录或文件必须存在

# os.rename("xiyou.jpg", "西游.png")
# os.rename("fileLearn/d.txt", "fileLearn/新命名的文件.txt")

# 3.创建或删除目录
os.mkdir("newDir")  # 创建目录 make directory

# os.rmdir("newDir")  # 创建目录 remove directory

# 4.获取当前工作目录 绝对路径
print(os.getcwd())  # D:\study2

# 5.更改默认目录
# os.chdir("D\\study2")
# print(os.getcwd())

# 6.获取目录列表
# dirs = os.listdir("D\\study2")
# dirs = os.listdir(".")
# print(dirs)
# os是"操作系统"（Operating System）
