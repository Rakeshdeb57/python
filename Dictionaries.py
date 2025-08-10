# Dictionary
# Dictionaries are used to store data values in key:value pairs.
#
# A dictionary is a collection which is ordered*, changeable and do not allow duplicates.
#
# As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.


# Dictionaries are written with curly brackets, and have keys and values:
# thisdict = {
#         "brand": "Ford",
#         "model": "Mustang",
#         "year": 1964
#     }
# print(thisdict)


# Dictionary Items
# Dictionary items are ordered, changeable, and do not allow duplicates.
#
# Dictionary items are presented in key:value pairs, and can be referred to by using the key name.

# #Print the "brand" value of the dictionary:
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# print(thisdict["brand"])



# Ordered or Unordered?
# As of Python version 3.7, dictionaries are ordered. In Python 3.6 and earlier, dictionaries are unordered.
#
# When we say that dictionaries are ordered, it means that the items have a defined order, and that order will not change.
#
# Unordered means that the items do not have a defined order, you cannot refer to an item by using an index.
#
# Changeable
# Dictionaries are changeable, meaning that we can change, add or remove items after the dictionary has been created.
#
# Duplicates Not Allowed
# Dictionaries cannot have two items with the same key:


# Duplicate values will overwrite existing values:
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964,
#   "year": 2020
# }
# print(thisdict)



#EXAMPLE
#1
# studentInfo = {
#     "Rakesh": {
#         "NAME": "Rakesh",
#         "ROLL": 10,
#         "ADDRESS": "Dhaka",
#         "NUMBER": 168765665
#     },
# }
# print(studentInfo)
#
# #2
# studentInfo = {
#     "Rakesh": {
#         "NAME": "Rakesh",
#         "ROLL": 10,
#         "ADDRESS": "Dhaka",
#         "NUMBER": 168765665
#     },
#     "Eshan": {
#         "NAME": "Eshan",
#         "ROLL": 15,
#         "ADDRESS": "Dhaka",
#         "NUMBER": 16876566578
#         },
# }
# print(studentInfo)
#
#
# #3
# studentInfo = {
#     "Rakesh": {
#         "NAME": "Rakesh",
#         "ROLL": 10,
#         "ADDRESS": "Dhaka",
#         "NUMBER": 168765665
#     },
#     "Eshan": {
#         "NAME": "Eshan",
#         "ROLL": 15,
#         "ADDRESS": "Dhaka",
#         "NUMBER": 16876566578
#         },
# }
# print(studentInfo["Eshan"])


# Accessing Items
# You can access the items of a dictionary by referring to its key name, inside square brackets:
#
# Get the value of the "model" key:

# thisdict = {
#    "brand": "Ford",
#    "model": "Mustang",
#    "year": 1964
#  }
# x = thisdict["model"]
# print(x)

# There is also a method called get() that will give you the same result:
# Get the value of the "model" key:

# x = thisdict.get("model")
# print(x)


# Get Keys
# The keys() method will return a list of all the keys in the dictionary.
#
# Get a list of the keys:
# x = thisdict.keys()
# print(x)

# Get Values
# The values() method will return a list of all the values in the dictionary.
#
# Get a list of the values:
# x = thisdict.values()
# print(x)


# Change Dictionary Items
# Change Values
# You can change the value of a specific item by referring to its key name:
#
# Change the "year" to 2018:
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# thisdict["year"] = 2018
#
# print(thisdict)
#
#
# # Update Dictionary
# # The update() method will update the dictionary with the items from the given argument.
# #
# # The argument must be a dictionary, or an iterable object with key:value pairs.
# #
# # Update the "year" of the car by using the update() method:
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# thisdict.update({"year": 2020})
#
# print(thisdict)


# Add Dictionary Items
# Adding Items
# Adding an item to the dictionary is done by using a new index key and assigning a value to it:
#
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# thisdict["color"] = "red"
# print(thisdict)
#
# Update Dictionary
# The update() method will update the dictionary with the items from a given argument. If the item does not exist, the item will be added.
#
# The argument must be a dictionary, or an iterable object with key:value pairs.
#
# Add a color item to the dictionary by using the update() method:
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# thisdict.update({"color": "red"})
#
#
# Remove Dictionary Items
# Removing Items
# There are several methods to remove items from a dictionary:
# The pop() method removes the item with the specified key name:
# thisdict = {
#         "brand": "Ford",
#         "model": "Mustang",
#         "year": 1964
#     }
# thisdict.pop("model")
# print(thisdict)
#
#
# The popitem() method removes the last inserted item (in versions before 3.7, a random item is removed instead):
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# thisdict.popitem()
# print(thisdict)


# The del keyword removes the item with the specified key name:
# thisdict = {
#   "brand": "Ford",
#   "model": "Mustang",
#   "year": 1964
# }
# del thisdict["model"]
# print(thisdict)
#
# #
# # Loop Dictionaries
# # Loop Through a Dictionary
# # You can loop through a dictionary by using a for loop.
# #
# # When looping through a dictionary, the return value are the keys of the dictionary, but there are methods to return the values as well.
# #
# # Print all key names in the dictionary, one by one:
# for x in thisdict:
#   print(x)
#
# Print all values in the dictionary, one by one:
# for x in thisdict:
#   print(thisdict[x])
#
# You can also use the values() method to return values of a dictionary:
# for x in thisdict.values():
#   print(x)
#
# You can use the keys() method to return the keys of a dictionary:
# for x in thisdict.keys():
#   print(x)
#
# Loop through both keys and values, by using the items() method:
# for x, y in thisdict.items():
#   print(x, y)


# Copy Dictionaries
#
# Copy a Dictionary
# You cannot copy a dictionary simply by typing dict2 = dict1, because: dict2 will only be a reference to dict1, and changes made in dict1 will automatically also be made in dict2.
#
# There are ways to make a copy, one way is to use the built-in Dictionary method copy().
#
# Make a copy of a dictionary with the copy() method:
# thisdict = {
#         "brand": "Ford",
#         "model": "Mustang",
#         "year": 1964
#     }
# mydict = thisdict.copy()
# print(mydict)
#
# Another way to make a copy is to use the built-in function dict()
#
# Make a copy of a dictionary with the dict() function:
# thisdict = {
#         "brand": "Ford",
#         "model": "Mustang",
#         "year": 1964
#     }
# mydict = dict(thisdict)
# print(mydict)




# Dictionary Methods
# Python has a set of built-in methods that you can use on dictionaries.

#Method	Description:

#clear()	          Removes all the elements from the dictionary
#copy()	          Returns a copy of the dictionary
#fromkeys()	      Returns a dictionary with the specified keys and value
#get()	          Returns the value of the specified key
#items()	          Returns a list containing a tuple for each key value pair
#keys()	          Returns a list containing the dictionary's keys
##pop()	          Removes the element with the specified key
#popitem()	      Removes the last inserted key-value pair
##setdefault()	  Returns the value of the specified key. If the key does not exist: insert the key, with the specified value
#update()	      Updates the dictionary with the specified key-value pairs
#values()	      Returns a list of all the values in the dictionary
#




