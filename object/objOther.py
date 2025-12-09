# 1.重写父类方法
# 子类中重写父类中的方法，覆盖父类已有的名字相同的方法。
class Person:
    def say_hello(self):
        print("hi hello!")


class ChinesePerson(Person):
    def say_hello(self):
        print("你好")


cPerson = ChinesePerson()
cPerson.say_hello()  # hi hello!

# super() 函数
# 如果在子类重写了父类的方法了，还想调用父类的方法，就需要使用super()函数，去调用父类的方法。


class Car:
    def drive(self):
        print("启动后，慢慢开始行驶！")


class CurCar(Car):
    def drive(self):
        super().drive()
        print("开始飞速行驶")


curCar = CurCar()
curCar.drive()

# 多态 面向对象的重要特征之一
# 让不同类的同一功能可以通过同一个接口调用，表现出不同的行为。


class Cat:

    def cry(self):
        print("喵喵叫")


class Dog:
    def cry(self):
        print("汪汪叫")


def animal_cry(obj):
    obj.cry()


cat = Cat()
dog = Dog()
# 喵喵叫
# 汪汪叫
animal_cry(cat)
animal_cry(dog)
