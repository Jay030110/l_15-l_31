horse=["Victoria","Callery","Bob","Duke Hemisphere", "Dutches Rustings","Arithmatic","Victoria" , "Scot", "Mohini" , "Arithmatic"]
print(horse)
print(type(horse))

print(len(horse))

#first
print(horse[0])
print(horse[0:3])
#last
print(horse[-1])


#Add items to list
horse.append("Maya")
print(horse[-1])
print(horse)


#delete items
horse.remove("Maya")
print(horse)

horse.pop()
print(horse)

#Replace
horse[-1]="Amazon"
print(horse)


print(horse.count("Victoria"))


# reverse list
reverse_list=horse[::-1]

print(reverse_list)

