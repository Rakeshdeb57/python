#HANGMAN Game-
from urllib.request import proxy_bypass_registry

word = "rakesh"
chances = 5
guessadd = []
done = False

while not done:
    for letter in word:
        if letter.lower() in guessadd:
            print(letter, end = " ")
        else:
            print(" ", end =" ")


    myguess = input(f"you changes is {chances}, Guess the letter: ")
    guessadd.append(myguess.lower())
    if myguess.lower() not in word.lower():
        chances -= 1
        if chances == 0:
            break

    done = True
    for letter in word:
        if letter.lower() not in guessadd:
            done = False

if done:
    print(f"yes, you have won the game, the word is {word} ")
else:
    print("you loss the game")