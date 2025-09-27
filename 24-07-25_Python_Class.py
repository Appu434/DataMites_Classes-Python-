# Def function
def greet(name):
    """Function to greet a person with their name."""
    print(f"Hello, {name}!")
# Call function
greet("Alice")

# Define addition function
def add(a, b):
    """Function to add two numbers."""
    return a + b
# Call addition function
result = add(5, 3)
print(f"The sum of 5 and 3 is: {result}")

a = add(10, 20)
# Print the result of addition
print(f"The result of adding 10 and 20 is: {a}")
# Define a function to calculate the square of a number
def square(num):
    """Function to calculate the square of a number."""
    return num * num
# Call the square function
result_square = square(4)
# Print the result of squaring
print(f"The square of 4 is: {result_square}")
# Def perimeter of rectangle
def perimeter_rectangle(length, width):
    """Function to calculate the perimeter of a rectangle."""
    return 2 * (length + width)
# Call the perimeter function

length = 5
width = 3
result_perimeter = perimeter_rectangle(length, width)
# Print the perimeter of the rectangle
print(f"The perimeter of a rectangle with length {length} and width {width} is: {result_perimeter}")
# Define a function to calculate the area of a rectangle
def area_rectangle(length, width):
    """Function to calculate the area of a rectangle."""
    return length * width
# Call the area function
result_area = area_rectangle(length, width)
# Print the area of the rectangle
print(f"The area of a rectangle with length {length} and width {width} is: {result_area}")
# Define a function to calculate the factorial of a number
def factorial(n):
    """Function to calculate the factorial of a number."""
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)
# Call the factorial function
result_factorial = factorial(5)
# Print the factorial of 5
print(f"The factorial of 5 is: {result_factorial}")




#What is class?
# A class is a blueprint for creating objects. It defines a set of attributes and methods that the created objects will have.
# Classes allow for encapsulation, inheritance, and polymorphism in object-oriented programming.
# Example of a class in Python

# finding Even or Odd number uning class, for loop and if else statement and user input
class NumberChecker:
    """A class to check if a number is even or odd."""

    def __init__(self, number):
        """Initialize the number."""
        self.number = number

    def check_even_odd(self):
        """Check if the number is even or odd."""
        if self.number % 2 == 0:
            return f"{self.number} is even."
        else:
            return f"{self.number} is odd."
# Get user input
user_input = int(input("Enter a number to check if it is even or odd: "))
# Create an instance of NumberChecker
number_checker = NumberChecker(user_input)
# Call the method to check even or odd
result_check = number_checker.check_even_odd()
# Print the result
print(result_check)

# finding Even or Odd number fron a list using class, for loop and if else statement and user input
class ListNumberChecker:
    """A class to check even or odd numbers in a list."""

    def __init__(self, numbers):
        """Initialize the list of numbers."""
        self.numbers = numbers

    def check_even_odd(self):
        """Check if each number in the list is even or odd."""
        results = []
        for number in self.numbers:
            if number % 2 == 0:
                results.append(f"{number} is even.")
            else:
                results.append(f"{number} is odd.")
        return results
# Get user input for a list of numbers
user_input_list = input("Enter a list of numbers separated by spaces: ")
numbers_list = list(map(int, user_input_list.split()))
# Create an instance of ListNumberChecker
list_number_checker = ListNumberChecker(numbers_list)
# Call the method to check even or odd for the list
results_list_check = list_number_checker.check_even_odd()
# Print the results for the list
for result in results_list_check:
    print(result)





# Defining  a class
class Dog:
    """A simple class to represent a dog."""

    def __init__(self, name, age):
        """Initialize the dog's name and age."""
        self.name = name
        self.age = age

    def bark(self):
        """Make the dog bark."""
        print(f"{self.name} says Woof!")
# Create an instance of the Dog class
my_dog = Dog("Buddy", 3)
# Call the bark method
my_dog.bark()
# Print the dog's name and age
print(f"My dog's name is {my_dog.name} and he is {my_dog.age} years old.")

# Define a class for a simple calculator
class SimpleCalculator:
    """A simple calculator class to perform basic arithmetic operations."""

    def add(self, a, b):
        """Return the sum of two numbers."""
        return a + b

    def subtract(self, a, b):
        """Return the difference of two numbers."""
        return a - b

    def multiply(self, a, b):
        """Return the product of two numbers."""
        return a * b

    def divide(self, a, b):
        """Return the quotient of two numbers."""
        if b == 0:
            return "Cannot divide by zero!"
        return a / b
# Create an instance of the SimpleCalculator class
calculator = SimpleCalculator()
# Perform some calculations
sum_result = calculator.add(10, 5)
difference_result = calculator.subtract(10, 5)
product_result = calculator.multiply(10, 5)
quotient_result = calculator.divide(10, 5)
# Print the results of the calculations
print(f"Sum: {sum_result}")
print(f"Difference: {difference_result}")
print(f"Product: {product_result}")
print(f"Quotient: {quotient_result}")

# What is Lambda Function?
# A lambda function is a small anonymous function defined with the `lambda` keyword.
# It can take any number of arguments but can only have one expression.
# Lambda functions are often used for short, throwaway functions that are not needed elsewhere in the code.
# Example of a lambda function
# Define a lambda function to add two numbers
add_lambda = lambda x, y: x + y
# Call the lambda function
result_lambda = add_lambda(5, 3)
# Print the result of the lambda function
print(f"The result of the lambda function adding 5 and 3 is: {result_lambda}")
# Lambda function to check if a number is even
is_even = lambda x: x % 2 == 0
# Call the lambda function to check if a number is even
number_to_check = 10
result_even_check = is_even(number_to_check)
# Print the result of the even check
print(f"The number {number_to_check} is even: {result_even_check}")
# Lambda function to square a number
square_lambda = lambda x: x * x
# Call the lambda function to square a number
number_to_square = 4
result_square_lambda = square_lambda(number_to_square)
# Print the result of the square
print(f"The square of {number_to_square} is: {result_square_lambda}")
# Lambda function to filter even numbers from a list
filter_even = lambda numbers: [num for num in numbers if num % 2 == 0]
# List of numbers to filter
numbers_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Call the lambda function to filter even numbers
result_filtered_even = filter_even(numbers_list)
# Print the filtered even numbers
print(f"The even numbers from the list {numbers_list} are: {result_filtered_even}")

# Lambda function with map to square numbers in a list
square_numbers = lambda numbers: list(map(lambda x: x * x, numbers))
# List of numbers to square
numbers_to_square = [1, 2, 3, 4, 5]
# Call the lambda function to square the numbers
result_squared_numbers = square_numbers(numbers_to_square)
# Print the squared numbers
print(f"The squared numbers from the list {numbers_to_square} are: {result_squared_numbers}")
# Lambda function with filter to get odd numbers from a list
filter_odd = lambda numbers: list(filter(lambda x: x % 2 != 0, numbers))
# List of numbers to filter
numbers_to_filter = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# Call the lambda function to filter odd numbers
result_filtered_odd = filter_odd(numbers_to_filter)
# Print the filtered odd numbers
print(f"The odd numbers from the list {numbers_to_filter} are: {result_filtered_odd}")
# Lambda function to sort a list of tuples by the second element
sort_tuples = lambda tuples_list: sorted(tuples_list, key=lambda x: x[1])
# List of tuples to sort
tuples_to_sort = [(1, 3), (2, 1), (3, 2)]
# Call the lambda function to sort the tuples
result_sorted_tuples = sort_tuples(tuples_to_sort)
# Print the sorted tuples
print(f"The sorted tuples by the second element are: {result_sorted_tuples}")

List1 = [1, 2, 3, 4, 5]
List2 = [6, 7, 8, 9, 10]
list(map(lambda x, y: x + y, List1, List2))
# Lambda function to add corresponding elements of two lists
add_lists = lambda list1, list2: list(map(lambda x, y: x + y, list1, list2))
# Call the lambda function to add corresponding elements of List1 and List2
result_added_lists = add_lists(List1, List2)
# Print the result of adding corresponding elements of the two lists
print(f"The result of adding corresponding elements of {List1} and {List2} is: {result_added_lists}")

# String List sagrigation using lambda function
string_list = ["apple", "banana", "cherry", "date", "elderberry"]
list(map(list,string_list))
# Lambda function to convert a list of strings to a list of lists
convert_to_list = lambda strings: list(map(list, strings))
# Call the lambda function to convert the string list
result_converted_list = convert_to_list(string_list)
# Print the result of converting the string list to a list of lists
print(f"The result of converting the string list {string_list} to a list of lists is: {result_converted_list}")

# Lambda function to filter
# even numbers from a list
filter_even_numbers = lambda numbers: list(filter(lambda x: x % 2 == 0, numbers))
# Call the lambda function to filter even numbers from a list
numbers_to_filter_even = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
result_filtered_even_numbers = filter_even_numbers(numbers_to_filter_even)
# Print the filtered even numbers
print(f"The even numbers from the list {numbers_to_filter_even} are: {result_filtered_even_numbers}")
# Lambda function to reduce
# a list of numbers to their sum
from functools import reduce
sum_numbers = lambda numbers: reduce(lambda x, y: x + y, numbers)
# Call the lambda function to sum a list of numbers
numbers_to_sum = [1, 2, 3, 4, 5]
result_sum_numbers = sum_numbers(numbers_to_sum)
# Print the sum of the numbers
print(f"The sum of the numbers in the list {numbers_to_sum} is: {result_sum_numbers}")















