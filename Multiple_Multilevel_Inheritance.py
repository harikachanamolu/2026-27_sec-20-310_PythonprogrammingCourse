
# Multiple Inheritance

class Father:
    def father_property(self):
        print("Father: Owns a house")

class Mother:
    def mother_property(self):
        print("Mother: Owns a car")

class Child(Father, Mother):
    def child_property(self):
        print("Child: Owns a bike")


print("Multiple Inheritance:")
c = Child()
c.father_property()
c.mother_property()
c.child_property()


