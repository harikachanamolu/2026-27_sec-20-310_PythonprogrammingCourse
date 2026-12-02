
# Addition module

def add(a, b):
    return a + b

# Multiplication module

def multiply(a, b):
    return a * b

# Package initialization file

# Importing custom package

from mypackage import addition, multiplication

a = 10
b = 5

print("First Number:", a)
print("Second Number:", b)

print("Addition:", addition.add(a, b))
print("Multiplication:", multiplication.multiply(a, b))
