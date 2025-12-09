score = int(input("请输入产品的质量级别："))
if 1 <= score <= 25:
    print(f"你的分数是{score},D类")
elif 25 <= score <= 50:
    print(f"你的分数是{score},C类")
elif 50 < score <= 75:
    print(f"你的分数是{score},B类")
elif 75 < score <= 100:
    print(f"你的分数是{score},A类")
else:
    print("你输入的级别不对")


def jia(a, b):
    return a + b


def jian(a, b):
    return a - b


def cheng(a, b):
    return a * b


def chu(a, b):
    return a / b


def judge(a):
    if 1 <= a <= 25:
        return "D类"
    elif 25 < a <= 50:
        return "C类"
    elif 50 < a <= 75:
        return "B类"
    elif 75 < a <= 100:
        return "A类"
    else:
        return "你输入的级别不对"
