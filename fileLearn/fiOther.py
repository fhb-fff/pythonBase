# tell()方法
# 获取文件当前的读写位置，返回函数 整数以字节为单位。
# 中文 UTF-8 一个中文占三个字节

file = open("fileLearn/a.txt", encoding="utf-8")
location = file.tell()  # location 位置
print(location)  # 0
file.read(2)  # 读取了2个字符  这2个字符是汉字  占3个字节  2*3=6个字节
location = file.tell()
print(f"读取2个字符后的位置：{location}")
file.read(2)
location = file.tell()  # 读取2个英文后的位置
print(f"读取2个英文后的位置：{location}")  # 8 英文占1个字节
file.close()

# seek() 方法
# 控制文件的读写位置，实现文件的随机读写
# seek(offset,from) offset 偏移量 读写位置需要移动的字节数， from 起始位置 0 文件开头 1 当前位置 2 文件末尾
file = open("fileLearn/a.txt", encoding="utf-8")
file.seek(
    6, 0
)  # 从文件开头开始向后偏移6个字节 1个汉字3个字节 2个汉字6个字节 "你好"abcdef
readstr = file.read(2)
print(readstr)  # ab
# 你好ab|cdef|吗，我在大学中学习。出租车
# io.UnsupportedOperation: can't do nonzero cur-relative seeks
file = open("fileLearn/a.txt", mode="rb")
file.seek(6, 0)
aa = file.read(2)
print(f"改为rb读取模式后，偏移6个字节后，读取的内容：{aa}")

location = file.seek(2, 1)  # 位置继续+2 当前位置10
print(location)  # 10
