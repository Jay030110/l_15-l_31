weight=float(input("Enter your weight in kg"))

height=float(input("Enter your height in metres"))

bmi=weight/(height**2)

print("Your BMI is",bmi )

if (bmi <= 18.5 ) :
    print("Underweight, increased risk of health problems")

elif (bmi<24.9) :
    print(" Normal weight, least risk to health problems")

elif (bmi< 29.9):
    print("overweight, icreased risk to risk to health problems")

elif (bmi< 34.9) :
    print("obesity , high risk to health problems")

elif (bmi>= 40):
    print("obesity class 2 , extreme risk to health problems")
    