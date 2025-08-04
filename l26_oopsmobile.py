class Mobile:
    screen=1
    motherboard=1
    button=1
    rectangle_screen=1


    def call(self):
        print("ring-ring")

    def picture(self):
        print("click")


iphone=Mobile()
samsung=Mobile()
oppo=Mobile()
moto=Mobile()
nokia=Mobile()


print(iphone.screen , samsung.button)
