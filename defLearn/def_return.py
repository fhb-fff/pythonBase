# 函数中return 返回 white for 循环 -- 》if(break中断 continue继续)
# 函数中直行到return时，直接将值返回。return下面在写代码就不会执行了


# 只有一个返回值的函数 function(func)方法 calling调用
def is_capital(words):
    if ord("a") < ord(words) < ord("z"):
        return "words属于26个小写字母"
    elif ord("A") < ord(words) < ord("Z"):
        return "words属于26个大写字母"
    else:
        return "你输入的不属于英文字母"


print(ord("a"))
print(ord("z"))
print(ord("A"))
print(ord("Z"))

print(is_capital("p"))


def move(x, y, z, step):
    nx = x + step
    ny = y - step
    nz = z * step
    return nx, ny, nz


a, b, c = move(50, 50, 50, 5)
resut = move(50, 50, 50, 5)
print(f"result的值是：{resut}")
print(f"a的值：{a} b的值：{b} z的值：{c}")
