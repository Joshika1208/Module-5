class Student:
    def __init__(self, name):
        self.name = name

    def display(self):
        print("Welcome", self.name)

name = input("Enter student name: ")
s = Student(name)
s.display()