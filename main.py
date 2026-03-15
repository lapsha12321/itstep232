# print("hello World")
# a = 3
# b = 5
# class Student:
#     height = 170
#     def __init__(self):
#         print(self.height)
#         self.height += 10
# Nick = Student()
# Kate = Student()

# class Student:
#     amount_of_students = 0
#     def __init__ (self, height = 170):
#         self.height = height
#         Student.amount_of_students += 1
#     def grow(self, height = 1):
#         self.height += height
# nick = Student()
# kate = Student(height = 180)
# nick.grow(height = 20)
# print(nick.height)
# print(kate.height)
#
# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age
#
#     def get_info(self):
#         return f"Ім'я: {self.name}, Вік: {self.age}"
#
# Oleg = Student("oleh",  43)
# print(Oleg.get_info())


# class Human:
#     def __init__(self, name = 'Human'):
#         self.name = name
#
# class Auto:
#     def __init__ (self, brand):
#         self.brand = brand
#         self.passengers = []
#     def add_passengers(self, *args):
#         for passenger in args:
#             self.passengers.append(passenger)
#     def print_passengers_names(self):
#         if self.passengers != []:
#             print(f"Names of {self.brand } passengers")
#             for passenger in self.passengers:
#                 print(passenger.name)
#         else:
#             print(f"No passengers found fot {self.brand}")
#
# nick = Human("Nick")
# kate = Human("Kate")
# car = Auto("Mercedes")
# car.add_passengers(nick, kate)
# car.print_passengers_names()





import random
class Human:
    def __init__(self, name = "Human", job = None, home = None, car = None):
        self.name = name
        self.money = 100
        self.gladness = 50
        self.satiety = 50
        self.home = home
        self.job = job
        self.car = car