# TEXT-BASED Adventure Game
from traceback import print_tb

answer = input("do you want to play this game? [yes/no]:")

if answer == "yes":
    print("welcome to the game!")
    answer = input("do you want to go to jungle or cave? [jungle/cave]:")
    if answer == "jungle":
        print("you see the tiger and the tiger have eat you. Game Over")
    elif answer == "cave":
        print("you see the bear into the cave")
        answer = input("do you want to fight with the bear or Run away? [fight/run]")
        if answer == "fight":
            print("the bear is too strong and you lost the game!")
        else:
            print("WOW! you are still alive!")

else:
    print("PLEASE! try again to play this game")

    
