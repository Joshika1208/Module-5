class Grandfather:
    def show_grandfather(self):
        print("This is Grandfather class")

class Father(Grandfather):
    def show_father(self):
        print("This is Father class")

class Son(Father):
    def show_son(self):
        print("This is Son class")

s = Son()
s.show_grandfather()
s.show_father()
s.show_son()