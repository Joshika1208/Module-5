class Student:
    def __init__(self, name):
        self.name = name
        print("Welcome", self.name)

    def __del__(self):
        print("Destructor called for", self.name)

name = input("Enter student name: ")

s = Student(name)

del s