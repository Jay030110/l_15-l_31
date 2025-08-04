class Square:
    def __init__(self):
        self.__side = 5

    def area(self):
        print("The Side of tHE square is ",self.__side)
        print("The area of the square is",self.__side*self.__side)

square=Square()
square.area()
square.__side=100
square.area()