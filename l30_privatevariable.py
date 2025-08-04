class Myclass:
    publicvar=20

    __privatevar=10
    #this is a private variable of the class

    def myfunction(self):
        print("I am inside my class")


    def hello(self):
        print("the value of private variable is",Myclass.__privatevar)



myc=Myclass()
myc.hello()
myc.myfunction()
print(myc.publicvar)
print(myc.__privatevar)