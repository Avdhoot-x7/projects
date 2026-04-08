import random

list = [1,2,3,4,5,6,7,8,9]

random.shuffle(list)

number = random.choice(list)

num = random.random()

if num < 0.5 :
    multiplier = 1
else :
    multiplier = 2

dice = random.randint(1,6)

score = number * multiplier + dice
print(score)