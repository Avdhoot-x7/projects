num = int(input("Enter your withdraw ammount:"))

balance = 12000

if num <= balance :
    if num % 100 == 0:
        print("Transaction Sucessful!")
    else:
        print("Please enter the withdraw ammount in multiple of 100!")