# class Human:
#     height = 170
#     satiety = 50
#
# class Student(Human):
#     satiety = 0
#
# class Worker(Human):
#     satiety = 100
#
# olexander = Student()
# vitalii = Worker()
# ruby = Human()
#
# print(olexander.height)
# print(vitalii.height)
# print(ruby.height)
#
# print(olexander.satiety)
# print(vitalii.satiety)
# print(ruby.satiety)

# class Grandparent:
#     height = 170
#     satiety = 50
#     age = 60
#
# class Parent(Grandparent):
#     age = 40
#
# class Child(Parent):
#     height = 50
#
#     def __init__(self):
#         print(self.height)
#         print(self.satiety)
#         print(self.age)
#
# nick = Child()
#
# class HelloWorld:
#     hello = "hello"
#     _hi = "hi"
    # __wohoo = "wohoo"
    #
    # def __init__(self):
    #     self.world = "world"
    #     self._alex = "Alex"
        # self.__mila = "Mila"

    # def printer(self):
    #     print(self.hello)
    #     print(self._hi)
        # print(self.__wohoo)
        # print(self.world)
        # print(self._alex)
        # print(self.__mila)
#
# class Hi(HelloWorld):
#     def HiPrint(self):
#         print(self.hello)
#         print(self._hi)
        # print(self.__wohoo)
        # print(self.world)
        # print(self._alex)
        # print(self.__mila)

# hello = HelloWorld()
# hello.printer()
# print("-------------------------------------------------")
# hi = Hi()
# hi.HiPrint()

# class Hello:
#     def __init__(self):
#         print("Hello World")
#
# class Hi(Hello):
#     def __init__(self):
#         super().__init__()
#         print("Hi Alina")

# hello = Hi()

# class Grandparent:
#     def about(self):
#         print("Im grandparent")
#
#     def aboutmyself(self):
#         print("Im super grandparent")
#
# class Parent(Grandparent):
#     def aboutmyself(self):
#         print("Im super parent")
#
# class Child(Parent):
#     def __init__(self):
#         super().about()
#         super().aboutmyself()
#
# oksana = Child()

class Cat:
    _weight = 5
    _age = 1
    _color = "White"
    def About(self):
        print(self._weight)
        print(self._age)
        print(self._color)
        print("Im a cat")

class Tiger(Cat):
    _weight = 90
    _age = 15
    def About(self):
        print(self._weight)
        print(self._age)
        print(self._color)
        print("Im a tiger")

class Lion(Tiger):
    _age = 13
    def About(self):
        print(self._weight)
        print(self._age)
        print(self._color)
        print("Im a lion")

cat = Cat()
cat.About()
print("------------")
tiger = Tiger()
tiger.About()
print("------------")
lion = Lion()
lion.About()