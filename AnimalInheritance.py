class Animal:
    def A_Name(self):
        pass

    def A_Legs(self):
        pass


class Dog(Animal):
    def __init__(self, name, legs):
        self.name = name
        self.legs = legs

    def A_Name(self):
        return self.name

    def A_Legs(self):
        return self.legs


name = input("Enter the Name Of Animal :")
legs = int(input("Enter No of Legs :"))

d1 = Dog(name,legs)
print("Name :", d1.name)
print("Legs :", d1.legs)
