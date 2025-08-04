
print("Welome to this chatbot")
name=input("What is your name ?")
print("Hi",name)
print(name,"This chat bot will give you information on major countries")




city=input("Which country do you want to know about ?1(India)/2(USA)/3(China)/4(Russia)/5(uk)")

if city=="1" :
    india=input("What would you like to know about? 11(Location)/12(National-language)/13(Major-cities)/14(Current prime minister)/15(Mode of governance)/16(Ruling-party)")
    if india == "11" :
        print("South Asia")
    elif india == "12" :
        print("No national language")
    elif india == "13" :
        print("Delhi,Bengaluru,Mumbai,Hyderabad,Kolkata,Chennai")
    elif india == "14" :
        print("Narendra Modi")
    elif india == "15":
        print("Democracy")
    elif india == "16" :
        print("BJP")


elif city=="2":
    usa=input("What would you like to know about? 21(Location)/22(National-language)/23(Major-cities)/24(Current president)/25(Mode of governance)/26(Ruling-party)")
    if usa == "21" :
        print("North America")
    elif usa == "22" :
        print("No national language")
    elif usa == "23" :
        print("New York, Los Angeles, Chicago, Houston, Phoenix, Philadelphia, San Antonio, San Diego")
    elif usa == "24" :
        print("Donald J Trump")
    elif usa == "25":
        print("Democracy")
    elif usa == "26" :
        print("Republican party")

elif city=="3":
    china=input("What would you like to know about? 31(Location)/32(National-language)/33(Major-cities)/34(Current prime minister)/35(Mode of governance)/36(Ruling-party)")
    if china == "31" :
        print("south-east Asia")
    elif china == "32" :
        print("Mandarin")
    elif china == "33" :
        print("Chongqing, Shanghai, Beijing ,Guangzhou ")
    elif china == "34" :
        print("Li Qiang")
    elif china == "35":
        print("Democracy")
    elif china == "36" :
        print("Chinese Communist Party ")


elif city =="4" :
    russia=input("What would you like to know about? 41(Location)/42(National-language)/43(Major-cities)/44(Current president)/45(Mode of governance)/46(Ruling-party)")
    if russia == "41" :
        print("north Asia")
    elif russia == "42" :
        print("Russian")
    elif russia == "43" :
        print("Moscow, St Petersburg, Novosibirsk ")
    elif russia == "44" :
        print("Vladimr Putin")
    elif russia == "45":
        print("federal semi-presidential republic")
    elif russia == "46" :
        print("United Russia")

elif city =="5" :
    uk=input("What would you like to know about? 51(Location)/52(National-language)/53(Major-cities)/54(Current prime minister)/55(Mode of governance)/56(Ruling-party)")
    if uk == "51" :
        print("west-Europe")
    elif uk == "52" :
        print("English")
    elif uk == "53" :
        print("London, Birmingham, Glasgow, Liverpool, Manchester")
    elif uk == "54" :
        print("Keir Starmer")
    elif uk == "55":
        print("parliamentary democracy")
    elif uk == "56" :
        print("Conservative Party")


else:
    print("Enter valid country")