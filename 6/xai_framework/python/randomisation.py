import random
number = random.randint(1,100)
num = int
while number != num :
    num = int(input("GUess a random number between 1 and 100:"))
    if num> number :
        print("number is greater!")
    elif num < number :
        print("number is less!")
    else:
        print("You Predicted correct number !! Cngratulation you win the game !")

    