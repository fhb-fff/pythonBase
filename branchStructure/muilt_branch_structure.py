# 多分支结构
# if-elif-else
# if 判断条件1:
#   代码段1
# elif 判断条件2:
#   代码段2
# else:
#   代码段3

day = input("请输入一个（1~7）之间的数字：")
if day in "12345":
    print(f"今天是星期{day},属于工作日")
elif day in "67":
    print(f"今天是星期{day},属于周末，非工作日")
else:
    print(f"{day}您输入的不属于1-7之间的数字")

score = int(input("请输入一个分数："))
if score <= 60:
    print(f"你的分数是{score},不及格")
elif score > 60 and score <= 70:
    print(f"你的分数是{score},及格")
elif 70 < score <= 80:
    print(f"你的分数是{score},好")
elif 80 < score <= 90:
    print(f"你的分数是{score},优秀")
elif 90 < score <= 100:
    print(f"你的分数是{score},完美")
else:
    print("你输入的分数不对")

# 分支嵌套
# if 判断条件1:
#    代码段1
#    if 判断条件2:
#       代码段2
# ....
day = input("请输入一个（1~7）之间的数字：")
if day in "12345":
    print(f"今天是星期{day},是工作日")
elif day in "67":
    print(f"今天是星期{day},是非工作日")
else:
    print("输入错误! ")

yzm = int(input("请输入一个分数："))
if 0 <= yzm <= 30:
    print(f"你的分数是{yzm},再来一年")

elif 0 <= yzm <= 60:
    print(f"你的分数是{yzm}，不及格")

    if 30 <= yzm <= 60:
        print(f"你的分数是{yzm}，补考")
        if 30 <= yzm <= 40:
            print(f"你的分数是{yzm}，叫家长")
elif 61 <= yzm <= 70:
    print(f"你的分数是{yzm}，及格")
    if 60 <= yzm <= 65:
        print(f"你的分数是{yzm},在做一张试卷")
    if 66 <= yzm < 70:
        print(f"你的分数是{yzm}，抄一遍卷子")
elif 70 <= yzm <= 80:
    print(f"你的分数是{yzm},c级别")
elif 81 <= yzm <= 90:
    print(f"你的分数是{yzm},b级别")
elif 91 <= yzm <= 99:
    print(f"你的分数是{yzm},a级别")
elif 100 == yzm:
    print(f"你的分数是满分")
else:
    print(f"你的分数是错误的")
