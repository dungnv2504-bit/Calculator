def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        raise ValueError("Error: Division by zero is not allowed.")
    return a / b
operations = input("Enter the operation (add, subtract, multiply, divide): ")
num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))
if operations == "add":
    print("Result:", num1, "+", num2, "=", add(num1, num2))
elif operations == "subtract":
    print("Result:", num1, "-", num2, "=", subtract(num1, num2))
elif operations == "multiply":
    print("Result:", num1, "*", num2, "=", multiply(num1, num2))
elif operations == "divide":
    print("Result:", num1, "/", num2, "=", divide(num1, num2))    
