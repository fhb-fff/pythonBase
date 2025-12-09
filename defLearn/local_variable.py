# 局部变量 和 全局变量
# pathon中的变量，具有访问的权限，取决于变量定义的配置，变量有效的范围叫做变量的作用域。
# 根据作用域分为局部变量和全局变量
sum = 5


def test():
    num = 10
    print(f"num的值{num}")
    global sum
    sum = 11


print(f"调用test()方法前的值：{sum}")

test()
