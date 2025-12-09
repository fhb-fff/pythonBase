
from defLearn import def_param

def_param.test_params(4, 5, 6, 7)

def testDict(**kwargs):
    for key,value in kwargs.items():
        print(f"字典的键：{key}, 字典的值{value}")
        if key == "list":
            list1 = list(value)
            for item in list1:
                print(f"字典中的子列表元素：{item}")
        if key =="tuple":
            pass
        if key == "set":
            