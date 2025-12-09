# 列表推导式

ls = [1, 2, 3, 4, 5, 6, 7, 8]

for i in ls:
    print(i)

# [表达式 for 临时变量 in 目标列表]

# for i in ls 把所有元素取了出来
# 表达式 i*i i就是代表列表中每一个item
# [] 在把i*i的每一个元素放到这个空列表

new_ls = [i * i for i in ls]
print(new_ls)

# 带if语句的列表推导式
# [ 表达式 for 临时变量 in 目标对象 if 判断条件]
# temp 临时
new_ls2 = [temp * temp for temp in ls if temp * temp > 4]
print(new_ls2)

# 带 if-else语句的列表推导式
# [ 表达式1 if 判断条件 else 表达式2 for 临时变量 in 目标变量]
new_ls3 = [temp if temp % 2 == 0 else temp * 2 for temp in ls]
print(new_ls3)
new_ls4 = []
for i in ls:
    if i % 2 == 0:
        new_ls4.append(i)
    else:
        new_ls4.append(i * 2)
print(new_ls4)
