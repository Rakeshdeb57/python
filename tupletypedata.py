# thistuple = ("apple", "banana", "cherry")
# print(type(thistuple))
# #as same as:
#
# thistuple = ("apple", "banana", "cherry")
# print(thistuple)
#
# #Access Tuple Items : You can access tuple items by referring to the index number, inside square brackets:
#
# thistuple = ("apple", "banana", "cherry")
# print(thistuple[1])     #Note: The first item has index 0.
#
#
# #Negative Indexing-Negative indexing means start from the end. -1 refers to the last item, -2 refers to the second last item etc.
# #Print the last item of the tuple:
#
# thistuple = ("apple", "banana", "cherry")
# print(thistuple[-1])
#
#
# #Range of Indexes- You can specify a range of indexes by specifying where to start and where to end the range.
# #When specifying a range, the return value will be a new tuple with the specified items.
#
# #Return the third, fourth, and fifth item:
# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[2:5]) #note: The search will start at index 2 (included) and end at index 5 (not included).Remember that the first item has index 0

#
# #By leaving out the start value, the range will start at the first item:
#
# #This example returns the items from the beginning to, but NOT included, "kiwi":
# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[:4])
#
#
# #By leaving out the end value, the range will go on to the end of the tuple:
#
# #By leaving out the end value, the range will go on to the end of the tuple:
# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[2:])
#
#
# #Range of Negative Indexes- Specify negative indexes if you want to start the search from the end of the tuple:
#
# #This example returns the items from index -4 (included) to index -1 (excluded)
# thistuple = ("apple", "banana", "cherry", "orange", "kiwi", "melon", "mango")
# print(thistuple[-4:-1])
#
#
# #Check if Item Exists- To determine if a specified item is present in a tuple use the in keyword:
#
# #Check if "apple" is present in the tuple
# thistuple = ("apple", "banana", "cherry")
# if "apple" in thistuple:
#   print("Yes, 'apple' is in the fruits tuple")
#
#
#
# #UPDATE TUPLE
# #Tuples are unchangeable, meaning that you cannot change, add, or remove items once the tuple is created. But there are some workarounds.
#
# #Change Tuple Values- Tuples are unchangeable, meaning that you cannot change, add, or remove items once the tuple is created.
#  #But there is a workaround. You can convert the tuple into a list, change the list, and convert the list back into a tuple.
#
# #Convert the tuple into a list to be able to change it:
# x = ("Apple", "Ball", "Chicken")
# y = list(x)
# y[1] = "Dog"
# x = tuple(y)
#
# print(x)
#
#
# #Update Tuple- Add Items:Since tuples are immutable, they do not have a built-in append() method, but there are other ways to add items to a tuple.
# #1.Convert into a list: Just like the workaround for changing a tuple, you can convert it into a list, add your item(s) and convert it back into a tuple.
#
# #Convert the tuple into a list, add "orange", and convert it back into a tuple:
#
# thislist = ("apple", "banana", "cherry")
# y = list(thislist)
# y.append("orange")
# thislist = tuple(y)
#
# ThisTuple = ("dog", "fox", "ox")
# a = list(ThisTuple)
# a.append("cat")
# ThisTuple = tuple(a)
#
#
# #2. Add tuple to a tuple. You are allowed to add tuples to tuples, so if you want to add one item, (or many), create a new tuple with the item(s), and add it to the existing tuple:
# #Create a new tuple with the value "orange", and add that tuple:
# thistuple = ("apple", "banana", "cherry")
# y = ("orange",)
# thistuple += y
#
# print(thistuple)
#Note: When creating a tuple with only one item, remember to include a comma after the item, otherwise it will not be identified as a tuple.



#Unpacking a Tuple: When we create a tuple, we normally assign values to it. This is called "packing" a tuple:

#Packing a tuple
# fruits = ("apple", "banana", "cherry")
#
# #But, in Python, we are also allowed to extract the values back into variables. This is called "unpacking":
# fruits = ("apple", "banana", "cherry")
#
# (green, yellow, red) = fruits
#
# print(green)
# print(yellow)
# print(red)
#Note: The number of variables must match the number of values in the tuple, if not, you must use an asterisk to collect the remaining values as a list.

#Using Asterisk*
#If the number of variables is less than the number of values, you can add an * to the variable name and the values will be assigned to the variable as a list

food = ("rice", "chicken", "veg", "mutton", "egg")
(*a,) = food # *a diye index er shob items sow korbe easily. even another items add korleo same

print(a)






