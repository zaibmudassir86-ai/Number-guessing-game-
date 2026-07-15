#small mini project of guessing random number
import random

target = random.randint(1, 100)

while True:
    userchoice = input("Guess the Target or Quit(Q) :")
    if(userchoice == "Q"):
       break
    userchoice = int(userchoice)
    if(userchoice == target):
        print("Success : correct Guess..")
        break
    elif(userchoice < target):
        print("your number was too small.Take a bigger guess...")
    else:
        print("your number was too big.Take a small guess...")


print(" ----Game over----")