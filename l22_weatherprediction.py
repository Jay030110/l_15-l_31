weather=(1,0,0,1,0,0,1,0,0,0,0,0,0,1,1,0,0,1,0,1)
sunny_days=0
rainy_days=0
print(len(weather))
for i in range(1,20):
    if weather [i]==1:
        sunny_days=sunny_days+1

    else:
        rainy_days=rainy_days+1

print("The number of rainy days are ",rainy_days )
print("The number of sunny days are ",sunny_days )


if rainy_days > sunny_days:
    print("Bad weather")

else:
    print("Good weather")