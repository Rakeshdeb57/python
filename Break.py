# The break Statement
# With the break statement we can stop the loop even if the while condition is true:
#
# Exit the loop when i is 3:

# i = 1
# while i < 6:
#         print(i)
#         if i == 3:
#             break
#         i += 1

fruits = ["apple", "banana", "cherry"]
for x in fruits:
  if x == "banana":
    break
  print(x)

# The continue Statement-
# With the continue statement we can stop the current iteration, and continue with the next:
#
# Continue to the next iteration

# if i is 3:

i = 0
while i < 6:
        i += 1
        if i == 3:
            continue
        print(i)

fruits = ["apple", "banana", "cherry"]
for x in fruits:
  if x == "banana":
    continue
  print(x)








