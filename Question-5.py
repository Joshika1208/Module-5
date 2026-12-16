class Father:
    def father(self):
        print("This is Father class")

class Mother:
    def mother(self):
        print("This is Mother class")

class Child(Father, Mother):
    def child(self):
        print("This is Child class")

c = Child()
c.father()
c.mother()
c.child()