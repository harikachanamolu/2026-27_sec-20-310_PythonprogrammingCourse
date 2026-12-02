
# Method Overriding using Inheritance

class Animal:
    def sound(self):
        print("Animals make different sounds")

class Dog(Animal):
    def sound(self):
        print("Dog barks")

class Cat(Animal):
    def sound(self):
        print("Cat meows")

# Creating objects
a = Animal()
d = Dog()
c = Cat()

# Calling methods
print("Parent Class:")
a.sound()

print("Child Class:")
d.sound()
c.sound()
