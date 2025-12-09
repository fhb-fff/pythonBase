n = int(input("请输入一个正整数:"))
sum_n = 0
for i in range(1, n + 1):
    sum_n += i
print("1~%d 的和为%d" % (n, sum_n))

for i in range(1, 10):
    for j in range(1, i + 1):
        print("%d * %d = %-2d " % (j, i, i * j), end="")
    print("")


def age(n):
    if n == 1:
        c = 10
    else:
        c = age(n - 1) + 2
    return c


print(age(5))
