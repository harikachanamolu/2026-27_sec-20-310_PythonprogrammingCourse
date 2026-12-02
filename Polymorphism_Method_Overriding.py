
# Polymorphism using Method Overriding

class Shape:
    def area(self):
        print("Area of shape")

class Circle(Shape):
    def area(self):
        r = 5
        print("Area of Circle:", 3.14 * r * r)

class Rectangle(Shape):
    def area(self):
        l = 10
        b = 5
        print("Area of Rectangle:", l * b)

# Creating objects
c = Circle()
r = Rectangle()

# Calling overridden methods
c.area()
r.area()
