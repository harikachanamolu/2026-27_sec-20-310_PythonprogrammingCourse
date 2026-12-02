
# Operator Overloading

class Addition:
    def __init__(self, a):
        self.a = a

    def __add__(self, other):
        return self.a + other.a

# Creating objects
obj1 = Addition(10)
obj2 = Addition(20)

# Overloading + operator
result = obj1 + obj2

print("First Number:", obj1.a)
print("Second Number:", obj2.a)
print("Addition:", result)
