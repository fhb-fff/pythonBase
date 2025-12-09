# 参数的传递
# python中包含：位置传递、关键字传递、默认值传递、包裹传递、接包裹传递、混合传递


# 1.位置传递
def test_params(a, b, c):
    print(a)
    print(b)
    print(c)


# 2.关键字传递
# test_params(a=1, c=3, b=2)


# 3.默认值传递
def test_params2(a, b, c=10):
    print(a)
    print(b)
    print(c)


test_params2(1, 2)
test_params2(1, 2, 3)


# 4.包裹传递
def test_params3(*args):
    print(args)
    print(type(args))


test_params3(1, 2, 3, 4, 5, 6, 7, 8, 9)


# 混合传递
def tt_param(a, b, c=10, *args, **kwargs):
    print(a, b, c, args, kwargs)


# 1.优先按照位置传递

tt_param(1, 2)
tt_param(1, 2, c=20)
tt_param(b=1, a=2)
tt_param(1, 2, 3, "a", "b", k=3.14)
tt_param(4, 5, 6, k=3.14)
tt_param(4, 5, 6, k=3.14)
tt_param([1, 2, 3], 4, 6, 7, 8, p=9)
tt_param(1, 2, 3, d=10)
