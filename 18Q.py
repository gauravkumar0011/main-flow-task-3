# Swap two numbers without using a third variable

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# Method 1: Using arithmetic operations
a = a + b
b = a - b
a = a - b

print("After swapping:")
print("a =", a)
print("b =", b)
