# Python Inheritance
#
# Python Inheritance
# Inheritance allows us to define a class that inherits all the methods and properties from another class.
#
# Parent class is the class being inherited from, also called base class.
#
# Child class is the class that inherits from another class, also called derived class.
#
# Create a Parent Class
# Any class can be a parent class, so the syntax is the same as creating any other class:


# class baba:
#     car = "BMW"
#     taka = "100 crores"
#     home = "10th floor"
#
# class kaka(baba):
#     brokenhome = ""
#     brokencar = ""
#
# k = kaka()
# print(k.car)


#multiple inheritance

# Introduction to the Python Multiple inheritance.
# When a class inherits from a single class, you have single inheritance. Python allows a class to inherit from multiple classes. If a class inherits from two or more classes, you’ll have multiple inheritance.
#
# To extend multiple classes, you specify the parent classes inside the parentheses () after the class name of the child class like this:
#
# class ChildClass(ParentClass1, ParentClass2, ParentClass3):
#    pass



# class baba:
#     car = "BMW"
#     taka = "100 crores"
#     home = "10th floor"
#
# class baba1:
#     car1 = "audi"
#     taka1 = "80 crores"
#     home1 = "8th floor"
#
# class baba2:
#     car2 = "toyota"
#     taka2 = "70 crores"
#     home2 = "7th floor"
#
# class baba3:
#     car3 = "corola"
#     taka3 = "50 crores"
#     home3 = "5th floor"
#
#
# class kaka(baba,baba1,baba2,baba3):
#     brokenhome = ""
#     brokencar = ""
#
# k = kaka()
# print(k.car1)
# print(k.taka2)
# print(k.home3)


#Multilevel Inheritance


class baba:
    car = "BMW"
    taka = "100 crores"
    home = "10th floor"

class Son1(baba):
    car1 = "audi"
    taka1 = "80 crores"
    home1 = "8th floor"

class Son2(Son1):
    car2 = "toyota"
    taka2 = "70 crores"
    home2 = "7th floor"

class Son3(Son2):
    brokenhome = ""
    brokencar = ""

s = Son3()
print(s.car)
print(s.taka1)
print(s.home2)











