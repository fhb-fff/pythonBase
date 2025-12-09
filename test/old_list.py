old_list = [20, "python", True, 3.14, 15, 6]
new_list = [
    x for x in old_list if isinstance(x, (int, float)) and not isinstance(x, bool)
]
print(new_list)
big_list = sorted(new_list, reverse=True)
print(big_list)
litte_list = sorted(new_list)
print(litte_list)
new_list2 = [x * 2 for x in new_list]
print(new_list2)
old_list[1] = "我爱学python"
print(old_list)

old_list.append("AI")
print(old_list)
