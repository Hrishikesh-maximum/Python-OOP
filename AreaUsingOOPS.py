class Circle:
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return 3.14 * self.radius * self.radius


radius = int(input("Enter radius of circle:"))

print("Area of Circle =", Circle(radius).area())
