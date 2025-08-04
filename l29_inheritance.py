class Person() :
    def __init__(self,name,age) :
        self.name=name
        self.age=age


    def display(self):
        print(self.name)
        print(self.age)

jaydeep=Person("jay",14)
print(jaydeep.age,jaydeep.name)
jaydeep.display()


class Student(Person) :
    def __init__(self,name,age,roll_no,school,grade):
        Person.__init__(self,name,age)
        self.roll_no=roll_no
        self.school=school
        self.grade=grade


student1 =Student("geeta" , 15 , 5 , "abc_school" , 10 )
student1.display()



class Employee(Person) :
    def __init__(self,name,age,emp_id,dept,DOJ):
        Person.__init__(self,name,age)
        self.emp_id=emp_id
        self.dept=dept
        self.DOJ=DOJ


employee1 =Employee("Seeta" , 35 , 105 , "IT" , "12-12-2000" )
employee1.display()