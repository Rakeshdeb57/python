#string type list
from time import process_time
from traceback import print_tb

list1 = ["apple", "banana", "cherry"]

print(list1)

#integer type list
list2 = [1, 5, 7, 9, 3]

print(list2)

#boolean type list
list3 = [True, False, False]

print(list3)

#List is changeable, below:

li = [1, 3, 5, 7, 9]
print(li)

li[1] = 11
print(li)

#data type of list

li = [True, False, False]
print(type(li))


#Access list items

name = ["channel", "internet", "website", "page", "group"]
print(name)

print(name[3])

#change list items

name[4] = "facebook group"
print(name)

#Append- To add an item to the end of the list, use the append() method:

name.append(10)
print(name)

#insert items- To insert a list item at a specified index, use the insert() method. The insert() method inserts an item at the specified index:

thislist = ["apple", "banana", "cherry"]
thislist.insert(1, "orange")
print(thislist)

name = ["channel", "internet", "website", "page", "group"]
name.insert(2, "Google +")
print(name)

#Extend list items- To append elements from another list to the current list, use the extend() method.

thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)

#Add Any Iterable- The extend() method does not have to append lists, you can add any iterable object (tuples, sets, dictionaries etc.)

thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange")
thislist.extend(thistuple)
print(thislist)

#Remove Specified Item- The remove() method removes the specified item. If there are more than one item with the specified value, the remove() method removes the first occurrence:

Newlist = ["apple", "banana", "cherry"]
Newlist.remove("banana")
print(Newlist)

#Remove the first occurrence of "banana":

thislist = ["apple", "banana", "cherry", "banana", "kiwi"]
thislist.remove("banana")
print(thislist)

#Remove Specified Index- The pop() method removes the specified index.

thelist = ["school", "college", "university"]
thelist.pop(1)
print(thelist)

#If you do not specify the index, the pop() method removes the last item.

list = ["you", "he", "she"]
list.pop()
print(list)

#The del keyword also removes the specified index:

mylist = ["meal", "fruit", "food"]
del mylist[0]
print(mylist)

#The del keyword can also delete the list completely.

removelist = ["meal", "fruit", "food"]
del (removelist)

#clear method- The clear() method empties the list. The list still remains, but it has no content.

thislist = ["apple", "banana", "cherry"]
thislist.clear()
print(thislist)



#Loop Through a List- You can loop through the list items by using a for loop: Print all items in the list, one by one:
#for loop

looplist = ["Tina", "panna", "cherry"]
for Rains in looplist:
  print(Rains)


#Loop Through the Index Numbers- You can also loop through the list items by referring to their index number. Use the range() and len() functions to create a suitable iterable.
#Print all items by referring to their index number:

foodlist = ["apple", "banana", "cherry"]
for i in range(len(foodlist)):
  print(foodlist[i]) #The iterable created in the example above is [0, 1, 2].


#Using a While Loop- You can loop through the list items by using a while loop.
#Use the len() function to determine the length of the list, then start at 0 and loop your way through the list items by referring to their indexes. Remember to increase the index by 1 after each iteration.
#Print all items, using a while loop to go through all the index number

conjuctiontlist = ["and", "so", "on"]
i = 0 #canchaange this value- 0,1,2
while i < len(conjuctiontlist):
  print(conjuctiontlist[i])
  i = i + 1


#List Comprehension- List comprehension offers a shorter syntax when you want to create a new list based on the values of an existing list.

num = [1, 2, 3, 4, 5]

for i in num:
    print(i * 2)

#for i in num then #print

num = [1, 2, 3, 4, 5]
double = [i * 4 for i in num]

print(double)


#sort list- #Sort the list numerically: then #Sort the list alphabetically:

number = [3, 6, 4, 9, 7, 13, 12, 15]
alphabet = ["c", "f", "d", "i", "g", "m", "l", "o"]

number.sort()
alphabet.sort()

print(number)
print(alphabet)

#reverse list- To sort descending, use the keyword argument reverse = True:

num = [1, 2, 3, 4, 5, 6]
alphabet = ["a", "b", "c", "d", "e", "f"]

num.sort(reverse=True)
alphabet.sort(reverse=True)

print(num)
print(alphabet)


#copy list- You cannot copy a list simply by typing list2 = list1, because: list2 will only be a reference to list1, and changes made in list1 will automatically also be made in list2.
#You can use the built-in List method copy() to copy a list. Make a copy of a list with the copy() method:

number = [1,2,3,4,5,6]
number1 = [1,2,3,4,5,6]

number1 = number.copy()

print(number)
print(number1)



#Join Lists- There are several ways to join, or concatenate, two or more lists in Python. One of the easiest ways are by using the + operator.

serial1 = ["a", "b", "c"]
serial2 = [1, 2, 3]

column3 = serial1 + serial2
print(column3)

#Another way to join two lists is by appending all the items from list2 into list1, one by one:

list1 = [4, 5, 6]
list2 = ["d", "e" , "f"]

for x in list2:
  list1.append(x)

print(list1)

#Use the extend() method to add list2 at the end of list1:

simple1 = ["i", "ii" , "iii"]
simple2 = [1, 2, 3]

simple1.extend(simple2)
print(simple1)



#List all method description-

#append()	Adds an element at the end of the list
# clear()	Removes all the elements from the list
# copy()	Returns a copy of the list
# count()	Returns the number of elements with the specified value
# extend()	Add the elements of a list (or any iterable), to the end of the current list
# index()	Returns the index of the first element with the specified value
# insert()	Adds an element at the specified position
# pop()	Removes the element at the specified position
# remove()	Removes the item with the specified value
# reverse()	Reverses the order of the list
# sort()	Sorts the list





