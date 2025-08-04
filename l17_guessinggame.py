import random

num=random.randint(1,20)
print(num)

n=int(input("Guess the number between 1 and 20"))
while num != n:
    n=int(input("Guess the number between 1 and 20"))

    if n == num :
        print("You guessed it!")

    else :
        print("try again")
    n=int(input("Guess the number between 1 and 20"))
