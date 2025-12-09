# 抛出异常
# raise assert
# raise 异常类
# raise 异常对象
# raise

# raise IndexError
# raise ValueError()
# raise IndexError("索引超出列表定义范围")

# 使用assert断言 语句抛出异常
# assert 表达式[, 异常信息]
num1 = int(input("被除数："))
num2 = int(input("除数："))

assert num2 != 0, "除数不能为0"
print(num1 / num2)
