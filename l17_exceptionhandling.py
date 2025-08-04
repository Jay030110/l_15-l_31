#Expection handling is error handling
try:
    age=int(input("Enter your age"))
    if age < 0 :
        raise ValueError
    else:
        print("You can live for a very long time")


except ValueError:
    print("age can't be negative")