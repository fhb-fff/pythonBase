# 封装
# (1) 定义私有属性
# (2) 添加两个供外界调用的公共方法，分别用于设置或获取私有属性值。


class Person:
    # 通过构造方法，设置了公有属性name和私有属性__age
    def __init__(self, name):
        self.name = name
        self.__age = 0

    # 获取私有属性，年龄 get 获取
    def get_age(self):
        return self.__age

    # 给私有属性__age赋值（设置属性）  set 设置
    def set_age(self, newAge):
        self.__age = newAge


littlePerson = Person("小明")
littlePerson.set_age(10)
# AttributeError: 'Person' object has no attribute '__age'
print(f"小人的年龄：{littlePerson.get_age()}")

# 继承 描述的是类与类之间的关系
# 通过继承，一个类可以从另一个类获取公有属性和公有方法，并且子类可以扩展功能 （属性，方法）

# 单继承
# 子类只继承一个父类。
# 猫 --》 波斯猫、折耳猫、短尾猫


# 定义了一个Cat猫的类
class Cat(object):
    def __init__(self, color):
        self.color = color

    def cry(self):
        print("喵喵叫")

    def __eye(self):
        print("阴阳眼")


# zeCat 折耳猫 继承了猫 Cat
class zeCat(Cat):
    def ze(self):
        print("折耳猫的特殊特征：折耳")

    # 折耳猫的特殊尾尖的方法
    def __specialwb(self):
        print("折耳猫，带有的特殊黑尾尖")

    # 通过公有方法，调用私有方法
    def getSpecail(self):
        self.__specialwb()


zeCat = zeCat("黑白")
zeCat.cry()
zeCat.color = "纯黑白色"
# 私有属性继承不过来
# zeCat.__eye()
print(f"折耳猫的颜色：{zeCat.color}")
zeCat.ze()

zeCat.getSpecail()

cc = Cat("灰色")

# 多继承
# class 子类名（父类1,父类2,...）


class House:
    def live(self):
        print("供人居住")


class Car:
    def drive(self):
        print("行驶")


class HouseCar(House, Car):
    pass


houseCar = HouseCar()
houseCar.live()
houseCar.drive()
