# 判断条件
# 判断条件的值 True False
print(True)
print(False)
print(bool(1))
print(bool(0.0))
print(bool(" "))

str_1 = "abcd"
if "a" in str_1:
    print(f"a在变量str_1中:{str_1}")

# python中双分支结构：if-else语句

day = input("请输入一个数值，要在（1~7）之间")
if day in "12345":
    print(f"今天是工作日，是星期{day}")
else:
    print("今天是非工作日")
