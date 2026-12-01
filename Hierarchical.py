class vehicle:
    def info(self):
        print("This is vehicle class")


class car(vehicle):
    def CarInfo(self, name):
        print("This is car class", name)


class truck(vehicle):
    def TruckInfo(self, name):
        print("This is truck class", name)


obj1 = car()
obj1.info()
obj1.CarInfo("BMW")
obj2 = truck()
obj2.info()
obj2.TruckInfo("TATA")
