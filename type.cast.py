#TYPE CASTING ki?
#eta holo ekta data type theke onno arekta data type e dynamically covert kora. covert korar somoy je function amra use kori,setai holo casting.

#Specify a Variable Type
  #There may be times when you want to specify a type on to a variable. This can be done with casting. Python is an object-orientated language, and as such it uses classes to define data types, including its primitive types.

#Casting in python is therefore done using constructor functions:
  #int() - constructs an integer number from an integer literal, a float literal (by removing all decimals), or a string literal (providing the string represents a whole number)
  #float() - constructs a float number from an integer literal, a float literal or a string literal (providing the string represents a float or an integer)
  #str() - constructs a string from a wide variety of data types, including strings, integer literals and float literals

#Type Casting (string to integer)
#int() - constructs an integer number from an integer literal, a float literal (by removing all decimals), or a string literal (providing the string represents a whole number)

name = "12345"
print(int(name))

print(type(name))
#but string dekhacche, integer covert hoini. cz, print(type(int(name))) evabe likhte hobe. Now See:

name = "12345"
print(int(name))

print(type(int(name)))


#Type Casting (string to floats)
#float() - constructs a float number from an integer literal, a float literal or a string literal (providing the string represents a float or an integer)

num = "50"
print(float(num))


#Type Casting (string)
#str() - constructs a string from a wide variety of data types, including strings, integer literals and float literals

x = str("s1")
y = str(2)
z = str(3.0)
print(x)
print(y)
print(z)


x = str("s1")
print(type(x))

