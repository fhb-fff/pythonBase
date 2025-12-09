temp = lambda r: 3.14 * r**2

# print(temp(5))

temp = lambda a, b: a + b

# print(temp(1, 2)

import random

sjInt = random.randint(1, 100)

list1 = [11, 2, 7, 8, 31, 4, 15, 69, 10]
list_len = len(list1)
print(list_len)
suijiValue = random.randint(0, list_len - 1)
print(suijiValue)
print(list1[suijiValue] * 2)

suijiValue = [item * 2 for item in list1][random.randint(0, list_len - 1)]

print(suijiValue)
