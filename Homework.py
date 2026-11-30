# 1. Create a class named as Dog
class PetDog:
    def __init__(self, name, breed):
        self.name = name
        self.breed = breed

    def DisplayDogInfo(self):
        print(f"The Dogs name is {self.name} and it is of breed {self.breed}")


# Send its name and breed as parameters to object and print .
# Create 5 objects of dog class and print values .

dog_1 = PetDog("Buddy", "Labrador Retriever")
dog_1.DisplayDogInfo()

dog_2 = PetDog("Luna", "Poodle")
dog_2.DisplayDogInfo()

dog_3 = PetDog("Rocky", "Beagle")
dog_3.DisplayDogInfo()

dog_4 = PetDog("Daisy", "Siberian Husky")
dog_4.DisplayDogInfo()

dog_5 = PetDog("Coco", "Boxer")
dog_5.DisplayDogInfo()


# 2. Create a class Car . Initialize its attributes - name, brand, color, year
#       Print all details and if year is less than 2000 print “ {car name } should go in scrap


class Automobile:
    def __init__(self, name, brand, color, year):
        self.name = name
        self.brand = brand
        self.color = color
        self.year = year

    def DisplayInfo(self):

        print(
            f"Your name is {self.name} and your car is of brand {self.brand} and its year is {self.year} it is of color {self.color}"
        )

        if self.year <= 2000:
            print(
                "Your Car is nor more under maintainable condition. It needs to go to the ScrapYard"
            )
        else:
            print("Your car is in perfect quality ccondition")


car_1 = Automobile("Jatin", "Mercedes", "Blue", 2012)
car_1.DisplayInfo()

car_2 = Automobile("Max", "Chevrolet", "Black", 2015)
car_2.DisplayInfo()
