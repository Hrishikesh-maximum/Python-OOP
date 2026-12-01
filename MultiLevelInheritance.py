class Father:
    def FatherInfo(self):
        print("This is a parent class for all fathers")


class Mother(Father):
    def MotherInfo(self):
        print("This is a child class for all mothers")


class Child(Mother):
    def ChildInfo(self):
        print("This is a child class for all children")


s2 = Child()
s2.FatherInfo()
s2.MotherInfo()
s2.ChildInfo()
