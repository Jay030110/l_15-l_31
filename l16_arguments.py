calc=float(input("Enter the amount to be paid"))

tip=2
def tip_perc(tip,calc):
    result=(tip/100*calc) + calc
    print(result)

tip_perc(tip,calc)

