import math
class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius

    def perimeter(self):
        return 2 * math.pi * self.radius


radius = int(input("Enter radius of circle:"))

print("Area of Circle =",round(Circle(radius).area(), 9))
print("Perimeter of Circle =",round(Circle(radius).perimeter(), 9))
