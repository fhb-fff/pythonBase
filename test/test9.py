raw_strings = [
    "Hello World!",
    "  Python 函数 入门  ",
    "Data Science is Fun\n",
    123,  # 非字符串类型（测试异常处理）
    "Hello Python 3.10",
]


def blList(input_list):
    for item in input_list:
        print(f"列表中的元素：{item}")


def processlist(strng_list, bool_blank, bool_upper):
    print(strng_list)
    # 接收删除了空格、转换了大小写的字符串
    del_black_strings = []
    # 接收删除了空格的字符串的新的长度
    new_len_list = []

    if not isinstance(strng_list, list):
        print("您传入的不是一个列表")
        return

    else:
        for item in strng_list:
            if not isinstance(item, str):
                print("当前的item不是字符串")
                continue
            else:
                if bool_upper:
                    item = item.upper()
                else:
                    item = item.lower()
                if bool_blank:
                    item = {
                        item.replace(" ", "")
                        .replace("\t", "")
                        .replace("\n", "")
                        .strip()
                    }
                del_black_strings.append(item)
        return del_black_strings, new_len_list


list1, list2 = processlist(raw_strings, True, True)
blList(list1)
blList(list2)

raw_strings = [
    "Hello World!",
    "  Python 函数 入门  ",
    "Data Science is Fun\n",
    123,  # 非字符串类型（测试异常处理）
    "Hello Python 3.10",
]


def blList(input_list):
    for item in input_list:
        print(f"列表中的元素：{item}")


def processlist(strng_list, bool_blank, bool_upper):
    print(strng_list)
    # 接收删除了空格、转换了大小写的字符串
    del_black_strings = []
    # 接收删除了空格的字符串的新的长度
    new_len_list = []

    if not isinstance(strng_list, list):
        print("您传入的不是一个列表")
        return

    else:
        for item in strng_list:
            if not isinstance(item, str):
                print("当前的item不是字符串")
                continue
            else:
                if bool_upper:
                    item = item.upper()
                else:
                    item = item.lower()
                if bool_blank:
                    item = {
                        item.replace(" ", "")
                        .replace("\t", "")
                        .replace("\n", "")
                        .strip()
                    }
                del_black_strings.append(item)
        return del_black_strings, new_len_list


list1, list2 = processlist(raw_strings, True, True)
blList(list1)
blList(list2)

raw_strings = [
    "Hello World!",
    "  Python 函数 入门  ",
    "Data Science is Fun\n",
    123,  # 非字符串类型（测试异常处理）
    "Hello Python 3.10",
]


def blList(input_list):
    for item in input_list:
        print(f"列表中的元素：{item}")


def processlist(strng_list, bool_blank, bool_upper):
    print(strng_list)
    # 接收删除了空格、转换了大小写的字符串
    del_black_strings = []
    # 接收删除了空格的字符串的新的长度
    new_len_list = []

    if not isinstance(strng_list, list):
        print("您传入的不是一个列表")
        return

    else:
        for item in strng_list:
            if not isinstance(item, str):
                print("当前的item不是字符串")
                continue
            else:
                if bool_upper:
                    item = item.upper()
                else:
                    item = item.lower()
                if bool_blank:
                    item = {
                        item.replace(" ", "")
                        .replace("\t", "")
                        .replace("\n", "")
                        .strip()
                    }
                del_black_strings.append(item)
        return del_black_strings, new_len_list


list1, list2 = processlist(raw_strings, True, True)
blList(list1)
blList(list2)
