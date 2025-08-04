numbers=[i for i in range (1,51)]
print(numbers)


even=[i for i in range (1,51) if i%2==0]
print(even)

square=[i**2 for i in range (1,21) ]
print(square)


#list combination
students=["Jaydeep" , "Renuka" , "Rohan" ]
fav_sub=("math","CS" , "IP")

interests=list(zip(students , fav_sub))
print(interests)
horse=["Victoria" , "Arithmatic" , "Drake" , "Classic" ,"Earl Phoenix" , "Firaaz" , "Alaska" , "Duke Dianne"]
rider=["Jaydeep" , "Aahil" , "Harshil" , "Siri" , "Siri" , "Aahil" , "Jaydeep" , "Santosh"]

match=list(zip(horse,rider))
print(match)



#Map
def cube (n):
    return n*n*n 

numbers=(5,10,15,20)
result=map(cube,numbers)
print(list(result))