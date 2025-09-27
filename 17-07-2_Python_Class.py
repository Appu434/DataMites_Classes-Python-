"""
# Logical Operators
a = 10
b = 20
print(a > 5 and b < 30)  # Logical AND
print(a < 5 or b < 30)   # Logical OR
print(not (a < b))        # Logical NOT

# if else conditional statement
a = 10
b = 20
if a == b:
    print(f"{a} is equal to {b}")
elif a > b:
    print(f"{a} is greater than {b}")
elif a < b:
    print(f"{a} is less than {b}")
elif a >= b:
    print(f"{a} is greater than or equal to {b}")
elif a <= b:
    print(f"{a} is less than or equal to {b}")
elif a != b:
    print(f"{a} is not equal to {b}")
else:
    print(f"{a} is not less than {b}")

# indentation
def check_number(num):
    if num > 0:
        print(f"{num} is a positive number")
    elif num < 0:
        print(f"{num} is a negative number")
    else:
        print("The number is zero")
# Example usage
check_number(10)
# Example usage
check_number(-5)
# Example usage
check_number(0)

# input function
def get_user_input():
    user_input = input("Please enter something: ")
    print(f"You entered: {user_input}")
# Example usage
get_user_input()
# Example usage
def get_number_input():
    try:
        number = int(input("Please enter a number: "))
        print(f"You entered the number: {number}")
    except ValueError:
        print("That's not a valid number!")
# Example usage
get_number_input()
# Example usage
def get_float_input():
    try:
        number = float(input("Please enter a floating-point number: "))
        print(f"You entered the number: {number}")
    except ValueError:
        print("That's not a valid floating-point number!")
# Example usage
get_float_input()
# Example usage
def get_multiple_inputs():
    inputs = input("Please enter multiple values separated by spaces: ")
    values = inputs.split()
    print(f"You entered: {values}")
# Example usage
get_multiple_inputs()
# Example usage
def get_comma_separated_inputs():
    inputs = input("Please enter values separated by commas: ")
    values = inputs.split(',')
    print(f"You entered: {values}")
# Example usage
get_comma_separated_inputs()

def get_x_positive_inputs(x):
    inputs = []
    if x >= 0:
        print("Number is +ve.")
    else:
        print("Number is -ve.")
    for i in range(x):
        value = input(f"Enter value {i + 1}: ")
        inputs.append(value)
    print(f"You entered: {inputs}")
# Example usage
get_x_positive_inputs(3)

# check if a number is even or odd
def check_even_odd(num):
    if num % 2 == 0:
        print(f"{num} is an even number")
    else:
        print(f"{num} is an odd number")
# Example usage
check_even_odd(10)

name = input("Enter Your name: ")
print("Hi!, ",name)
print(int)
"""

x = int(input("Enter 1st number: "))
y = int(input("Enter 2st number: "))

def add(a, b):
    return a + b
def subtract(a, b):
    return a - b
def multiply(a, b):
    return a * b
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b
def modulus(a, b):
    return a % b
def exponentiation(a, b):
    return a ** b
def floor_division(a, b):
    return a // b

def calculator(x, y, operation):
    if operation == 'add':
        return add(x, y)
    elif operation == 'subtract':
        return subtract(x, y)
    elif operation == 'multiply':
        return multiply(x, y)
    elif operation == 'divide':
        return divide(x, y)
    elif operation == 'modulus':
        return modulus(x, y)
    elif operation == 'exponentiation':
        return exponentiation(x, y)
    elif operation == 'floor_division':
        return floor_division(x, y)
    else:
        return "Invalid operation"

# Example usage
print("Select operation:")
print("1. Add")
print("2. Subtract")
print("3. Multiply")
print("4. Divide")
print("5. Modulus")
print("6. Exponentiation")
print("7. Floor Division")
operation = input("Enter operation (add, subtract, multiply, divide, modulus, exponentiation, floor_division): ").strip().lower()
result = calculator(x, y, operation)
print(f"The result of {operation} between {x} and {y} is: {result}")
# Example usage
def main():
    print("Welcome to the Calculator Program!")
    while True:
        x = int(input("Enter 1st number (or type 'exit' to quit): "))
        y = int(input("Enter 2nd number (or type 'exit' to quit): "))
        operation = input("Enter operation (add, subtract, multiply, divide, modulus, exponentiation, floor_division): ").strip().lower()
        result = calculator(x, y, operation)
        print(f"The result of {operation} between {x} and {y} is: {result}")
        if input("Do you want to perform another calculation? (yes/no): ").strip().lower() != 'yes':
            break
if __name__ == "__main__":
    main()
# This code is a simple calculator that performs basic arithmetic operations
# based on user input. It includes functions for addition, subtraction,
# multiplication, division, modulus, exponentiation, and floor division.
# The user can select an operation and input two numbers, and the program
# will return the result of the operation. The program continues to run until
# the user decides to exit by typing 'exit' or answering 'no' to the prompt
# to perform another calculation.

age = int(input("Enter your age: "))
if age < 18:
    print("Teenager")
elif age >= 60:
    print("Senior Citizen")
elif age >= 18:
    print("Adult")
else:
    print("Invalid age input")

# Nested if-else statement
def check_age_group(age):
    if age < 0:
        print("Invalid age")
    else:
        if age < 18:
            print("Teenager")
        elif age >= 60:
            print("Senior Citizen")
        elif age >= 18:
            print("Adult")
        else:
            print("Invalid age input")





