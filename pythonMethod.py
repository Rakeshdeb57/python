#program-

class classname:
    def instanceMethod(self):
        print("hello instance method")

    @classmethod
    def classMethod(cls):
        print("this is class method")

    @staticmethod
    def staticMethod():
        print("this is static method")


v1 = classname()
v1.instanceMethod()        # instance method
classname.classMethod()    # class method
classname.staticMethod()   # static method



#
# # program-
# class classname:
#      def instanceMethod(self):
#          print("hello instance method")
# @classmethod
# def classMethod(cls):
#      print("this is class method")
#
# @staticmethod
# def staticMethod():
#      print("this is static method")
#
# v1 = classname()
# v1.instanceMethod()
# classname.classMethod() #ei line somossha ache, findout kora jaini.
# classname.staticMethod() #ei line e somossha ache, findout kora jaini.









# Python Class Method Explained With Examples-
#
# In Object-oriented programming, we use instance methods and class methods. Inside a Class, we can define the following three types of methods.
#
# Instance method: Used to access or modify the object state.
# If we use instance variables inside a method, such methods are called instance methods.
# It must have a self parameter to refer to the current object.
#
#
# Class method: Used to access or modify the class state.
# In method implementation, if we use only class variables, then such type of methods we should declare as a class method.
# The class method has a cls parameter which refers to the class.
#
#
# Static method: It is a general utility method that performs a task in isolation.
# Inside this method, we don’t use instance or class variable because this static method doesn’t take any parameters like self and cls.


#
# Define Class Method
# Any method we create in a class will automatically be created as an instance method. We must explicitly tell Python that it is a class method using the @classmethod decorator or classmethod() function.
#
# Class methods are defined inside a class, and it is pretty similar to defining a regular function.
#
# Like, inside an instance method, we use the self keyword to access or modify the instance variables. Same inside the class method, we use the cls keyword as a first parameter to access class variables. Therefore the class method gives us control of changing the class state.
#
# You may use a variable named differently for cls, but it is discouraged since self is the recommended convention in Python.
# The class method can only access the class attributes, not the instance attributes.
#
#
# Example
# 1: Create Class Method Using @ classmethod Decorator To make a method as class method, add @ classmethod decorator before the method definition, and add cls as the first parameter to the method.
#
#
# The @ classmethod decorator is a built - in function
# decorator.In Python, we use the @ classmethod decorator to declare a method as a class method.The @ classmethod decorator is an expression that gets evaluated after our function is defined.
# Let’s see how to create a factory method using the class method.In this example, we will create a Student class object using the class method.


from datetime import date


class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def calculate_age(cls, name, birth_year):
        # calculate age an set it as a age
        # return new object
        return cls(name, date.today().year - birth_year)

    def show(self):
        print(self.name + "'s age is: " + str(self.age))


jessa = Student('Jessa', 20)
jessa.show()

# create new object using the factory method
joy = Student.calculate_age("Joy", 1995)
joy.show()

#output- Jessa's age is: 20
#John's age is: 26


# In the above example, we created two objects, one using the constructor and the second using the calculate_age() method.
# The constructor takes two arguments name and age. On the other hand, class method takes cls, name, and birth_year and returns a class instance which nothing but a new object.
# The @classmethod decorator is used for converting calculate_age() method to a class method.
# The calculate_age() method takes Student class (cls) as a first parameter and returns constructor by calling Student(name, date.today().year - birthYear), which is equivalent to Student(name, age).
#
#
# #
#
#
# Example
# 2: Create
# Class
# Method
# Using
# classmethod()
# function
#
# Apart from a decorator, the built-in function classmethod() is used to convert a normal method into a class method. The classmethod() is an inbuilt function in Python, which returns a class method for a given function.
#
# Syntax:
#
# classmethod(function)
# function: It is the name of the method you want to convert as a class method.
# It returns the converted class method.
# Note: The method you want to convert as a class method must accept class (cls) as the first argument, just like an instance method receives the instance (self).
#
# As we know, the class method is bound to class rather than an object. So we can call the class method both by calling class and object.
#
# A classmethod() function is the older way to create the class method in Python. In a newer version of Python, we should use the @classmethod decorator to create a class method.

# Example: Create class method using classmethod() function

class School:
    # class variable
    name = 'ABC School'

    def school_name(cls):
        print('School Name is :', cls.name)

# create class method
School.school_name = classmethod(School.school_name)

# call class method
School.school_name()

#output- School Name is : ABC School


#Example 3: Access Class Variables in Class Methods

# Using the class method, we can only access or modify the class variables. Let’s see how to access and modify the class variables in the class method.
#
# Class variables are shared by all instances of a class. Using the class method we can modify the class state by changing the value of a class variable that would apply across all the class objects.


class Student:
    school_name = 'ABC School'

    def __init__(self, name, age):
        self.name = name
        self.age = age

    @classmethod
    def change_school(cls, school_name):
        # class_name.class_variable
        cls.school_name = school_name

    # instance method
    def show(self):
        print(self.name, self.age, 'School:', Student.school_name)


jessa = Student('Jessa', 20)
jessa.show()

# change school_name
Student.change_school('XYZ School')
jessa.show()

#output-
#Jessa 20 School: ABC School
#Jessa 20 School: XYZ School


# Class Method in Inheritance
# In inheritance, the class method of a parent class is available to a child class.
#
# Let’s create a Vehicle class that contains a factory class method from_price() that will return a Vehicle instance from a price. When we call the same method using the child’s class name, it will return the child’s class object.
#
# Whenever we derive a class from a parent class that has a class method then it creates the correct instance of the derived class. The following example shows how the class method works in inheritance.


class Vehicle:
    brand_name = 'BMW'

    def __init__(self, name, price):
        self.name = name
        self.price = price

    @classmethod
    def from_price(cls, name, price):
        # ind_price = dollar * 76
        # create new Vehicle object
        return cls(name, (price * 75))

    def show(self):
        print(self.name, self.price)


class Car(Vehicle):
    def average(self, distance, fuel_used):
        mileage = distance / fuel_used
        print(self.name, 'Mileage', mileage)


bmw_us = Car('BMW X5', 65000)
bmw_us.show()

# class method of parent class is available to child class
# this will return the object of calling class
bmw_ind = Car.from_price('BMW X5', 65000)
bmw_ind.show()

# check type
print(type(bmw_ind))


# output- BMW X5 65000
# BMW X5 4875000
# class '__main__.Car'


# Dynamically Add Class Method to a Class
# Typically, we add class methods to a class body when defining a class. However, Python is a dynamic language that allows us to add or delete methods at runtime. Therefore, it is helpful when you wanted to extend the class functionality without changing its basic structure because many systems use the same structure.
#
# We need to use the classmethod() function to add a new class method to a class.
#
#
# Example:
# Let’s see how to add a new


# class method in the Student class at runtime.


class Student:
    school_name = 'ABC School'

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show(self):
        print(self.name, self.age)


# class ended

# method outside class
def exercises(cls):
    # access class variables
    print("Below exercises for", cls.school_name)


# Adding class method at runtime to class
Student.exercises = classmethod(exercises)

jessa = Student("Jessa", 14)
jessa.show()
# call the new method
Student.exercises()

# output- Jessa 14
# Below exercises for ABC School



