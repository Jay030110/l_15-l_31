student={"name" : "Jaydeep" , "age": 15 , "hobby" : "Horse-Riding" , "school" : "Chirec"}

print(student)
#check the datatype
print(type(student))

#find the no. keys
print(len(student))

#print only keys 
print(student.keys())

#print only Value pairs
print(student.values()) 

#print items
print(student.items())

#adding items
student["module"] = 4
print(student)

#deleting items
student.popitem()
print(student)

#deleting using index no
del student["school"]
print(student)

student["school"]="Chirec"
student["Module"]=4

print(student)
#deleting using pop funct.
student.pop("Module")
print(student)


student["Module"]=4
#Changing a particular value
student["Module"]=5
print(student)