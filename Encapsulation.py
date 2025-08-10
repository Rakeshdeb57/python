#encapsulation-

class parent:
    def __int__(self,name,fathername):
        self.__name = name
        self.__fathername = fathername

p1 = parent("Rakesh", "Deb")

print(p1.__name,p1.__fathername)




#example-2

class Person:
    def __init__(self, name, fathername):
        self.__name = name
        self.__fathername = fathername

    # Getter for name
    @property
    def name(self):
        return self.__name

    # Setter for name
    @name.setter
    def name(self, value):
        if len(value) > 0:
            self.__name = value
        else:
            print("Name can't be empty")

    # Getter for fathername
    @property
    def fathername(self):
        return self.__fathername

    # Setter for fathername
    @fathername.setter
    def fathername(self, value):
        self.__fathername = value




# What is Encapsulation in Python?
# Encapsulation is one of the core concepts of Object-Oriented Programming (OOP). It means wrapping the data (variables) and the methods (functions) that operate on the data into a single unit, i.e., a class. It also restricts direct access to some of the object's components, which helps to prevent accidental modification.
#
# 🔹 In Simple Terms:
# Encapsulation is like putting your data inside a "capsule" (a class), so that the outside world can't directly access or modify it — they must go through proper channels (methods).
#
# Example of Encapsulation in Python
# python Copy Edit-

class Person:
    def __init__(self, name, age):
        self.name = name       # public attribute
        self.__age = age       # private attribute (encapsulated)

    def get_age(self):         # getter method
        return self.__age

    def set_age(self, age):    # setter method with validation
        if age > 0:
            self.__age = age
        else:
            print("Invalid age")

# Creating object
p = Person("Rakesh", 25)

print(p.name)           # ✅ Allowed (public)
print(p.get_age())      # ✅ Allowed through getter

p.set_age(30)           # ✅ Allowed through setter
print(p.get_age())

# ❌ Direct access to private variable will cause an error:
# print(p.__age)        # This will raise: AttributeError


# What’s Happening Here?
# Term	Meaning
# self.__age	This is a private variable. It is encapsulated and can't be accessed directly.
# get_age()	This is a getter method used to retrieve the private variable.
# set_age()	This is a setter method used to safely set a value with conditions.


# Access Modifiers in Python
# Python doesn't have true access modifiers like other languages (e.g., private, public), but it follows conventions:
#
# Modifier	Syntax	Description
# Public	name	Can be accessed from anywhere.
# Protected	_name	Should not be accessed directly (convention only).
# Private	__name	Cannot be accessed directly from outside the class.

# Advantages of Encapsulation
# Data Protection: Keeps data safe from unintended or unauthorized access.
#
# Control: You control how the data is accessed or modified.
#
# Code Maintainability: Makes the code more modular and easier to manage.
#
# Hiding Complexity: Internal implementation is hidden from users.
#
# 🎯 In Summary:
# Encapsulation = Data hiding using private variables + Controlled access using getter and setter methods.


# Bonus: Using Python @property (Modern Way)
# You can also use Python’s @property decorator to implement encapsulation more cleanly:
#
# python Copy Edit-

class Person:
    def __init__(self, name, age):
        self.name = name
        self.__age = age

    @property
    def age(self):
        return self.__age

    @age.setter
    def age(self, age):
        if age > 0:
            self.__age = age
        else:
            print("Invalid age")

p = Person("Rakesh", 25)
print(p.age)       # Getter
p.age = 30         # Setter
print(p.age)



