# 匿名函数是一类无须定义标识符的函数
# 匿名函数定义式严格限定为单一的表达式
# lambda关键字定义匿名函数
# 定义时没有函数名

# 语法格式：lambda <形式参数列表> :<表达式>

temp = lambda x: pow(x, 2)

temp = lambda a: a + 2

temp = lambda a, b: a + b

print(temp(5, 6))

a = [5, 1, 8, 2]
b = sorted(a)  # 系统内置函数 sorted
print(b)


aa = [("小明", 20), ("小李", 15), ("小张", 25)]
bb = sorted(aa, key=lambda x: x[1], reverse=False)
print(bb)

# 递归函数
# <1> 递推：递推本次的执行都基于上一次的运算结果
# <2> 回溯：遇到终止条件时，则沿着递推往回一级一级地把值返回来。
# 递归的基本要素
# <1> 基例：子问题的最小规模，用于确定递归时何时终止，也叫递归出口。
# <2> 递归模式：将复杂的问题分解成若干子问题的基础结构，也称为递归体。

# def 函数名字 <参数列表> :
#   if 基例：
#       return 基例结果
#   else:
#       return 递归体


# 求n的检索
def fact(n):
    if n == 1:
        return 1
    else:
        return fact(n - 1) * n


result = fact(5)
print(result)
