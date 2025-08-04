class Family:
    def __init__(self,name,age,gender,education,height):
        self.name=name
        self.age=age
        self.gender=gender
        self.education=education
        self.height=height

    def eating(self):
        print("Lets have dinner together")

son1=Family("Jaydeep",15,"male","11th grade",5.8)
son2=Family("abc",11,"male","8th grade",5.1)
mother=Family("def",35,"female","*** diploma",6.0)
father=Family("req",40,"male","****",6.0)

print(son1.age,son1.education)
print(son2.gender,son2.height)

son1.eating()

our_family=[mother,father,son1,son2]
for i in our_family:
    print(i.name,i.age,i.height)