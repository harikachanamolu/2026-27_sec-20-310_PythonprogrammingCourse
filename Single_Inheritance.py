
# Single Inheritance

class Parent:
    def display_parent(self):
        print("This is the Parent class")

class Child(Parent):
    def display_child(self):
        print("This is the Child class")

# Creating object of Child class
obj = Child()

# Calling parent and child methods
obj.display_parent()
obj.display_child()
