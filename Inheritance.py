import math


class Shape:
    def area(self):
        pass

    def perimeter(self):
        pass


class circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius**2

    def perimeter(self):
        return 2 * math.pi * self.radius


radius = float(input("Enter the radius of the circle: "))
c1 = circle(radius)
print("Area of the circle:", c1.area())
print("Perimeter of the circle:", c1.perimeter())
