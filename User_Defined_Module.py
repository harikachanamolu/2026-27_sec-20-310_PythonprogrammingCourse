
# Creating a user-defined module

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

# Importing user-defined module

import mymodule

a = 20
b = 10

print("Addition:", mymodule.add(a, b))
print("Subtraction:", mymodule.subtract(a, b))
print("Multiplication:", mymodule.multiply(a, b))

