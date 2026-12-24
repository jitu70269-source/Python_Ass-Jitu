
# Program to demonstrate function arguments and return values

def add(a, b):
    sum = a + b
    return sum

num1 = int(input("Enter first number: "))
num2 = int(input("Enter second number: "))

result = add(num1, num2)

print("The sum is:", result)
