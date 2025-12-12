# class Person:
#     # class attribute - đặc trưng toàn bộ class
#     count = 0

#     # hàm khởi tạo - constructor
#     def __init__(self, name, age):
#         self.name = name    # instance attribute - gắn liền với từng đối tượng
#         self.age = age
#         Person.count += 1

#     # Định nghĩa method - phương thức
#     def in_ra(self):
#         print(f"Name: {self.name}   Age: {self.age}")

# # Tạo đối tượng - object
# per_1 = Person("Bon", 2)
# per_2 = Person("Bơ", 0)

# # print(Person.count)

# print("Name:", per_1.name)

# per_2.in_ra()

# class Student:
#     def __init__(self, name, age):
#         self.name = name
#         self.age = age

# my_student = Student("Bon", 10)
# print("Trước khi thay đổi:", my_student.name)
# my_student.name="Bơ"
# print("Sau khi thay đổi:", my_student.name)

# # Sử dụng gạch dưới _
# class Student:
#     def __init__(self, name, age):
#         self._name = name
#         self._age = age

# my_student = Student("Bon", 10)
# print("Trước khi thay đổi:", my_student._name)
# my_student._name="Bơ"
# print("Sau khi thay đổi:", my_student._name)

# Encapsulation
# Sử dụng gạch 2 dấu dưới __
# class Student:
#     def __init__(self, name, age):
#         self.__name = name
#         self.__age = age

# my_student = Student("Bon", 10)
# print("Trước khi thay đổi:", my_student._Student__name)
# my_student._Student__name="Bơ"
# print("Sau khi thay đổi:", my_student._Student__name)


# Inheritance
# class Person:
#     def __init__(self, name):
#         self.name = name
#     def printname(self):
#         print(self.name)

# class Student(Person):

#     # xây dựng lại hàm khởi tạo
#     def __init__(self, name, age):
#         # self.name = name
#         # super().__init__(name)    # cách 1: dùng supper
#         Person.__init__(self, name)    # cách 2: dùng trực tiếp
#         self.age = age

# my_stu = Student("Hunglk", 10)
# my_stu.printname()
# print(my_stu.age)

# Polymorphism
# class Cow:
#     def __init__(self, name):
#         self.name = name
    
#     def speak(self):
#         return self.name + " says moo"
    
# class Cat:
#     def __init__(self, name):
#         self.name = name
    
#     def speak(self):
#         return self.name + " says meomeo"

# my_cow = Cow("Cow")
# my_cat = Cat("Cat")

# print(my_cow.speak())
# print(my_cat.speak())

# class Animal:
#     def speak(self):
#         return "some sound"
    
# class Dog(Animal):
#     def speak(self): # Overriding method
#         return "Woof!"
    
# my_ani = Animal()
# my_dog = Dog()

# print(my_ani.speak())
# print(my_dog.speak())

# ABSTRACTION
from abc import ABC, abstractmethod
# lớp trừu tượng
class Annimal(ABC):
    # Phương thức trừu tượng
    @abstractmethod
    def speak(self):
        pass
    
    # không phải phương thức trừu tượng
    def not_abstract_method(self):
        print("Không cần ghi đè lại")

# class con kế thừa từ lớp trừu tượng
class Dog(Annimal):
     def speak(self):
         return "woof!"
     
my_dog = Dog()
print(my_dog.speak())
my_dog.not_abstract_method()