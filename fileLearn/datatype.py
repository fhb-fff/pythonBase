# 数据的维度，描述事物之间联系的概念数量。
# 一条线 只有长度 线就是一维事物
# 长方形 有长度和宽度 面积就是二维事物
# 长方体 有长度、宽度、高度 体积就是三维事物

# 基于维度的数据分类：一维数据、二维数据、三维数据、多维数据
# (1,2,4,5,6)  {a,2,true}  {1,2,3,4} 都属于一维数据
# 数学中矩阵和二维数组都属于二维数据
# python中的嵌套列表，嵌套元组属于二维数据
# （(1,2) , (3,4) ） 属于二维数据
# 3.多维数据是只具有多个维度的数据 python中的字典 属于多维数据。
# HTML (Hyper Text Markup Language) 超文本标记语言 网页
# JSON (JavaScrjpt Object Notation) JS对象简谱 跨语言的一种数据交换格式
# <XMl>

# 不同维度数据的存储与读写
# 数据存储到文件、数据库、网络中
# 二维数据大多存储在CSv文件中
# r'D:\study2\fileLearn\d.csv"  \n
# r"fileLearn\d.csv"
# fileLearn\d.csv
csv_file = open("fileLearn/d.csv", encoding="gbk")

for line in csv_file:
    print(line)
