class Square:
    def __init__(self,side) :
        self.side=side

    def area(self):
        print("The area of the square is", self.side * self.side)

class Circle:
    def __init__(self,radius) :
        self.radius=radius

    def area (self):
        print("the area of the circle is",3.14*(self.radius ** 2))

sq=Square(5)
sq2=Square(10)
cr=Circle(5)
cr2=Circle(20)

for i in (sq,sq2,cr,cr2) :
    i.area()