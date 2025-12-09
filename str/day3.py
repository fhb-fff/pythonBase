# format()
# 模版字符串.format(值0，值1，. . . )
name = "张三"
a = "我叫{}，今年{}岁了,身高{}米".format(name, 18, 1.76)
print(a)  # 我叫小明，今年18岁了,身高1.76米

# format 用法 ： {<值序号>:<格式控制标记>}.format(对应的模版字符串)
words = "design"
# < （都不写默认）左对齐 并填充到10个字符
words = "{:#<10}".format(words)
print(words)
print(len(words))
# > 右对齐 并填充到指定的字符个数
words = "design"
words = "{:@>20}".format(words)
print(words)

# ^ 居中对齐 并填充到指定的字符个数
words = "design"
words = "{:%^16}".format(words)
print(words)

words = "design"
words = "{:%^8}".format(words)
print(words)

words = 31415926
# 显示千位分隔符
print("{0:,}".format(words))  # 31,415,926

words = 3.1415926  # float类型的小数位数
print("{:.5f}".format(words))
words = "design"
print("{:.5}".format(words))

print("{:c}".format(97))  # 输出97对应的unicode字符
print("{:x}".format(12))  # 输出1的十六进制形式的整数
print("{:E}".format(1568.736))  # 输出科学记数形式的浮点数
print("{:%}".format(0.80))  # 输出浮点数的百分比形式

# f-string
name = "小明"
