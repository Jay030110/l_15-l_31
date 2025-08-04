class Animal:
    def move(self):
        pass

class Dog(Animal):
    def move(self):
        print("I can run")

class Horse(Animal):
    def move(self):
        print("I can jump")

class Snake(Animal):
    def move(self):
        print("I can slither")

class Tortoise(Animal):
    def move(self):
        print("I can crawl")

class Human(Animal):
    def move(self):
        print("i can walk")


man= Human ()
man.move()

cobra=Snake()
cobra.move()

horse=Horse ()
horse.move()

dog=Dog ()
dog.move()