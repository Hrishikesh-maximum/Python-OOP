class vehicle:
    print("inside vehicle class")


class car(vehicle):
    def carinfo(self):
        print("inside car class")


class truck(vehicle):
    def truckinfo(self):
        print("inside truck class")


class sportsCar(car, truck,vehicle):
    def sportsCarinfo(self):
        print("inside sports car class")


s1 = sportsCar()
s1.carinfo()
s1.truckinfo()
s1.sportsCarinfo()
