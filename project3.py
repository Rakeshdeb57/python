#Python Number Gussing Game-

import random

RandomNumber = random.randrange(1,200)
userInput = int(input("guess the number:"))

if  userInput > RandomNumber :
    print(RandomNumber)
    print("the number is too high:")
elif RandomNumber > userInput :
    print(RandomNumber)
    print("the number is too low")

else:
    print(RandomNumber)
    print("yes, your number is matched")




