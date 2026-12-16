class Animal:
    def display(self):
        print("This is an animal")

class Dog(Animal):
    def bark(self):
        print("Dog is barking")

class Cat(Animal):
    def meow(self):
        print("Cat is meowing")

d = Dog()
d.display()
d.bark()

c = Cat()
c.display()
c.meow()