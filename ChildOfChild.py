class Vehicle:
    def VehicleInfo(self):
        print("This is a parent class for all vehicles")


class Car(Vehicle):
    def CarInfo(self):
        print("This is a child class for all cars")


class SportsCar(Car):
    def SportsCarInfo(self):
        print("This is a child class for all sports cars")


a1 = SportsCar()
a1.VehicleInfo()
a1.CarInfo()
a1.SportsCarInfo()
