# flie 文件

# 文件是广泛使用的数据载体，存储的数据类型可以快文本、图片、程序、音频、视频 word excel ppt pdf json zip

# 文件是存储在外部介质上的数据集合。

# 文件标识 悟空这张图片的唯一标识。
# D:\study2\library\wukong.jpg
# D:\study2\library -->文件路径
# wukong ---》文件名
# png ---》文件扩展名
# 操作系统以文件为单位对数据进行管理。
# windows linux macos
# 如果想读取保存在文件上数据，必须按照文件标识定位到文件。

# 按照数据的编码方式，文件分为 文本文件、二进制文件
# 存储文件的编码方式 utf-8 ascli unicode gbk gb2312
# 112185 十进制
# 00110001 00110001 01010000 01100001 01110100 01101111 对应的二进制
# 0x61 十六进制

# 标准文件
# 标准输入 stdin  standard 标准 in 输入
# 标准输出 stdout out 输出
# 标准错误 stderr error err 错误
# stdin 关联到输入设备，如键盘
# stdout 关联到显示器
import sys

file = sys.stdout
file.write("hello world")

print("hello world")


# 文件的基本操作：打开、关闭、读写、创建、删除、复制、移动、重命名
# python中用open()函数打开文件，返回一个文件对象
# 第一个参数 file：FileDascriptorPath, 文件路径
# 第二个参数 mode：str, 打开文件的模式
# 第三个参数 buffering：int, 缓冲区大小
# 第四个参数 encoding：str, 编码模式
# 第一个参数：文件相对路径
# r 只读模式 read
# w 只写模式 white
# a 追加模式 append
# b 二进制模式 binary
# + 更新模式打开文件，就可以读又可以写
file = open("library/西游记概要.txt", mode="r", buffering=-1, encoding="utf-8")
# io 输入输出
print(file)
print(type(file))
file.close()  # 关闭文件对象

# 只读模式打开文件
# file1 = open("fileLearn/a.txt", "w")
# str1 = file1.read()
# print(str1)
# file1.close()

# 通过with语句打开文件 同时给open（）返回的值 重新命名为file
# 通过with语句打开文件，不需要再调用close（
# with open("fileLearn/a.txt") as file:
# print(file.read())

# read() 读取制定字节数式字符数的数据
import PIL.Image

file = open("fileLearn/a.txt")

print(file.read(2))  # read(2) 读取2个字符 2代表2个字符的意思

print(file.read(1))  # c

print(file.read())

print(file.read())  # 空 默认\n
print()  # \n
file.close()

# readline()方法 读取一行数据
file = open("fileLearn/b.txt", encoding="utf-8")

line1 = file.readline()
print(line1)

line2 = file.readline()
print(line2)

line3 = file.readline()
print(line3)
file.close()

# readline()方法 一次性读取所有数据，返回一个列表，将每一行作为一个元素
file = open("fil" "eLearn/b.txt", encoding="utf-8")
result = file.readlines()
print(result)
for line in result:
    print(f"每一行的内容！！！！！{line}")
file.close()
