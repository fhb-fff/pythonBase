# 字符串的方法
text = "黄河之水天上来"
# []
# 截取--》 黄河之水
print(text[0:4])
print(text[-4:-2])
print(text[-4:5])
#
print(text[0::3])
print(text[-2:])
print(text[5:7])
print(text[-2:])
print(text[5:])

my_list = [44, "dd", bool(0.0), 1.25]
print(my_list[2])
my_list.remove(bool(0.0))
print(my_list)
my_list.insert(1, 22)
print(my_list)
my_list.append(33)
print(my_list)
my_list.remove(1.25)
print(my_list)
a = [11, 66]
my_list.extend(a)
print(my_list)
my_list.reverse
print(my_list)
name = input("请输入你的姓名：")
class_name = input("请输入你所学的专业：")
year = int(input("请输入年份："))
money = float(input("今年亏的钱数："))
soft_name = input("犯下的滔天罪行：")

print(
    "我叫%s,学的是%s,今年是%d年,亏了%.2f元,学会了%s"
    % ("老于", "导管", 2025, 999999999, "pc")
)
