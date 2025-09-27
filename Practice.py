# Exercise 1: Calculate the multiplication and sum of two numbers
# Given two integer numbers, write a Python program to return their product only if the product is equal to or lower than 1000. Otherwise, return their sum.
def calculate_product_or_sum(a, b):
    product = a * b
    if product <= 1000:
        return product
    else:
        return a + b
# Example usage
result1 = calculate_product_or_sum(20, 30)  # Should return 600
result2 = calculate_product_or_sum(50, 30)  # Should return 80
print(result1)  # Output: 600
print(result2)  # Output: 80
# Exercise 2: Print the Sum of a Current Number and a Previous number
# Write Python code to iterate through the first 10 numbers and, in each iteration, print the sum of the current and previous number.
def print_sum_of_current_and_previous():
    previous_number = 0
    for current_number in range(10):
        current_sum = current_number + previous_number
        print(f"Current number: {current_number}, Previous number: {previous_number}, Sum: {current_sum}")
        previous_number = current_number
# Example usage
print_sum_of_current_and_previous()
# Exercise 3: Print characters present at an even index number
# Write a Python code to accept a string from the user and display characters present at an even index number.
# For example, str = "PYnative". so your code should display ‘P’, ‘n’, ‘t’, ‘v’.
def print_even_index_characters(input_string):
    even_index_characters = [input_string[i] for i in range(len(input_string)) if i % 2 == 0]
    print("Characters at even index positions:", ' '.join(even_index_characters))
# Example usage
user_input = input("Enter a string: ")
print_even_index_characters(user_input)
#method 2
def print_even_index_characters_method2(input_string):
    even_index_characters = []
    for i in range(len(input_string)):
        if i % 2 == 0:
            even_index_characters.append(input_string[i])
    print("Characters at even index positions:", ' '.join(even_index_characters))
# Example usage
user_input2 = input("Enter a string: ")
print_even_index_characters_method2(user_input2)


# Exercise 4: Remove first n characters from a string
# Write a Python code to remove characters from a string from 0 to n and return a new string.
def remove_first_n_characters(input_string, n):
    if n < len(input_string):
        return input_string[n:]
    else:
        return ""
# Example usage
result_string = remove_first_n_characters("Hello, World!", 5)  # Should return ", World!"
print(result_string)  # Output: ", World!"
# Exercise 5: Check if the first and last numbers of a list are the same
# Write a code to return True if the list’s first and last numbers are the same. If the numbers are different, return False.
def check_first_and_last_same(numbers):
    if len(numbers) < 2:
        return False  # Not enough elements to compare
    return numbers[0] == numbers[-1]
# Example usage
result_check = check_first_and_last_same([10, 20, 30, 10])  # Should return True
result_check2 = check_first_and_last_same([10, 20, 30, 40])  # Should return False
print(result_check)  # Output: True
print(result_check2)  # Output: False
#Exercise 6: Display numbers divisible by 5
#Write a Python code to display numbers from a list divisible by 5
def display_numbers_divisible_by_five(numbers):
    divisible_by_five = [num for num in numbers if num % 5 == 0]
    return divisible_by_five
# Example usage
numbers_list = [10, 23, 45, 60, 77, 90, 100]
result_divisible = display_numbers_divisible_by_five(numbers_list)  # Should return [10, 45, 60, 90, 100]
print("Numbers divisible by 5:", result_divisible)  # Output: [10, 45, 60, 90, 100]
# Exercise 7: Find the number of occurrences of a substring in a string
# Write a Python code to find how often the substring “Emma” appears in the given string.
def count_substring_occurrences(input_string, substring="Emma"):
    return input_string.count(substring)
# Example usage
input_string = "Emma is a good developer. Emma loves coding. Emma is also a great teacher."
result_occurrences = count_substring_occurrences(input_string)  # Should return 3
print(f"The substring 'Emma' appears {result_occurrences} times.")  # Output: 3
# Exercise 8: Print the following pattern
# 1
# 2 2
# 3 3 3
# 4 4 4 4
# 5 5 5 5 5
def print_number_pattern(n):
    for i in range(1, n + 1):
        print((str(i) + ' ') * i)
# Example usage
print_number_pattern(5)  # Should print the pattern up to 5
# Exercise 9: Check Palindrome Number
# Write a Python code to check if the given number is a palindrome. A palindrome number reads the same forwards and backward. For example, 545 is a palindrome number.
def is_palindrome_number(num):
    str_num = str(num)
    return str_num == str_num[::-1]
# Example usage
result_palindrome = is_palindrome_number(545)  # Should return True
result_palindrome2 = is_palindrome_number(123)  # Should return False
print(f"Is 545 a palindrome? {result_palindrome}")  # Output: True
print(f"Is 123 a palindrome? {result_palindrome2}")  # Output: False
# Exercise 10: Merge two lists using the following condition
# Given two lists of numbers, write Python code to create a new list containing odd numbers from the first list and even numbers from the second list.
def merge_odd_even_lists(list1, list2):
    odd_numbers = [num for num in list1 if num % 2 != 0]
    even_numbers = [num for num in list2 if num % 2 == 0]
    return odd_numbers + even_numbers
# Example usage
list1 = [1, 2, 3, 4, 5]
list2 = [6, 7, 8, 9, 10]
result_merged = merge_odd_even_lists(list1, list2)  # Should return [1, 3, 5, 6, 8, 10]
print("Merged list of odd and even numbers:", result_merged)  # Output: [1, 3, 5, 6, 8, 10]
# Exercise 11: Get each digit from a number in the reverse order.
# For example, If the given integer number is 7536, the output shall be “6 3 5 7“, with a space separating the digits.
def reverse_digits(num):
    return ' '.join(reversed(str(num)))
# Example usage
result_reverse_digits = reverse_digits(7536)  # Should return "6 3 5 7"
print("Digits in reverse order:", result_reverse_digits)  # Output: "6 3 5 7"
# Exercise 12: Calculate income tax
# Calculate income tax for the given income by adhering to the rules below
#
# Taxable Income	Rate (in %)
# First $10,000	0
# Next $10,000	10
# The remaining	20
# Expected Output:
#
# For example, suppose the income is 45000, and the income tax payable is
# 10000*0% + 10000*10%  + 25000*20% = $6000
def calculate_income_tax(income):
    tax = 0
    if income <= 10000:
        tax = 0
    elif income <= 20000:
        tax = (income - 10000) * 0.10
    else:
        tax = 10000 * 0.10 + (income - 20000) * 0.20
    return tax
# Example usage
income = 45000
tax_payable = calculate_income_tax(income)  # Should return 6000
print(f"The income tax payable for an income of ${income} is ${tax_payable}.")  # Output: 6000
# Exercise 13: Print multiplication table from 1 to 10
# The multiplication table from 1 to 10 is a table that shows the products of numbers from 1 to 10.
#
# Write a code to generates a complete multiplication table for numbers 1 through 10.
#
# Expected Output:
#
# 1  2 3 4 5 6 7 8 9 10
# 2  4 6 8 10 12 14 16 18 20
# 3  6 9 12 15 18 21 24 27 30
# 4  8 12 16 20 24 28 32 36 40
# 5  10 15 20 25 30 35 40 45 50
# 6  12 18 24 30 36 42 48 54 60
# 7  14 21 28 35 42 49 56 63 70
# 8  16 24 32 40 48 56 64 72 80
# 9  18 27 36 45 54 63 72 81 90
# 10 20 30 40 50 60 70 80 90 100
def print_multiplication_table():
    for i in range(1, 11):
        row = [i * j for j in range(1, 11)]
        print(' '.join(f"{num:2}" for num in row))
# Example usage
print_multiplication_table()  # Should print the multiplication table from 1 to 10
# Exercise 14: Print a downward half-pyramid pattern of stars
# * * * * *
# * * * *
# * * *
# * *
# *
def print_downward_half_pyramid(rows):
    for i in range(rows, 0, -1):
        print('* ' * i)
# Example usage
print_downward_half_pyramid(5)  # Should print a downward half-pyramid of stars with 5 rows
# Exercise 15: Get an int value of base raises to the power of exponent
# Write a function called exponent(base, exp) that returns an int value of base raises to the power of exp.
#
# Note here exp is a non-negative integer, and the base is an integer.
#
# Expected output
#
# Case 1:
#
# base = 2
# exponent = 5
#
# 2 raises to the power of 5: 32 i.e. (2 *2 * 2 *2 *2 = 32)
# Case 2:
#
# base = 5
# exponent = 4
#
# 5 raises to the power of 4 is: 625
# i.e. (5 *5 * 5 *5 = 625)
def exponent(base, exp):
    if exp < 0:
        raise ValueError("Exponent must be a non-negative integer.")
    result = 1
    for _ in range(exp):
        result *= base
    return result
# Example usage
result_exponent1 = exponent(2, 5)  # Should return 32
result_exponent2 = exponent(5, 4)  # Should return 625
print(f"2 raises to the power of 5: {result_exponent1}")  # Output: 32
print(f"5 raises to the power of 4: {result_exponent2}")  # Output: 625
# Exercise 16: Check Palindrome Number
# A palindrome number is a number that remains the same when its digits are reversed. In simpler terms, it reads the same forwards and backward. For example 121, 5005.
#
# Write a code to check if given number is palindrome.
def is_palindrome(num):
    str_num = str(num)
    return str_num == str_num[::-1]
# Example usage
result_palindrome_check1 = is_palindrome(121)  # Should return True
result_palindrome_check2 = is_palindrome(123)  # Should return False
print(f"Is 121 a palindrome? {result_palindrome_check1}")  # Output: True
print(f"Is 123 a palindrome? {result_palindrome_check2}")  # Output: False
# Exercise 17: Generate Fibonacci series up to 15 terms
# Have you ever wondered about the Fibonacci Sequence? It’s a series of numbers in which the next number is found by adding up the two numbers before it. The first two numbers are 0 and 1.
#
# For example, 0, 1, 1, 2, 3, 5, 8, 13, 21. The next number in this series is 13 + 21 = 34.
#
# Expected output:
#
# Fibonacci sequence:
# 0  1  1  2  3  5  8  13  21  34  55  89  144  233  377
def generate_fibonacci_series(n):
    fib_series = []
    a, b = 0, 1
    for _ in range(n):
        fib_series.append(a)
        a, b = b, a + b
    return fib_series
# Example usage
fibonacci_series = generate_fibonacci_series(15)  # Should return the first 15 terms of the Fibonacci series
print("Fibonacci sequence:")
print(' '.join(map(str, fibonacci_series)))  # Output: 0 1 1 2 3 5 8 13 21 34 55 89 144 233 377
# Exercise 18: Check if a given year is a leap year
# A leap year is a year in the Gregorian calendar that contains an extra day, making it 366 days long instead of the usual 365. This extra day, February 29th, is added to keep the calendar synchronized with the Earth’s revolution around the Sun.
#
# Rules for leap years: a year is a leap year if it’s divisible by 4, unless it’s also divisible by 100 but not by 400.
#
# Write a code find if a given year is a leap year.
#
# Given:
#
# year1 = 2020
# # Output True
#
# year2 = 2025
# # Output False
def is_leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return True
    return False
# Example usage
year1 = 2020
year2 = 2025
result_leap_year1 = is_leap_year(year1)  # Should return True
result_leap_year2 = is_leap_year(year2)  # Should return False
print(f"Is {year1} a leap year? {result_leap_year1}")  # Output: True
print(f"Is {year2} a leap year? {result_leap_year2}")  # Output: False
# Exercise: 19: Print Alternate Prime Numbers till 20
# A Prime Number is a number that can only be divided by itself and 1 without remainders (e.g., 2, 3, 5, 7, 11).
#
# For example:
#
# All prime numbers from 1 to 20: 2, 3, 5, 7, 11, 13, 17, 19
#
# Alternate prime numbers from 1 to 20:
# 2, 5, 11, 17
def is_prime(num):
    if num < 2:
        return False
    for i in range(2, int(num**0.5) + 1):
        if num % i == 0:
            return False
    return True
def alternate_prime_numbers(limit):
    primes = []
    for num in range(2, limit + 1):
        if is_prime(num):
            primes.append(num)
    return primes[::2]  # Return every second prime number
# Example usage
limit = 20
alternate_primes = alternate_prime_numbers(limit)  # Should return [2, 5, 11, 17]
print("Alternate prime numbers from 1 to 20:", alternate_primes)  # Output: [2, 5, 11, 17]
# Exercise 20: Print Reverse Number Pattern
# Expected Output:
#
# 1 1 1 1 1
# 2 2 2 2
# 3 3 3
# 4 4
# 5
def print_reverse_number_pattern(n):
    for i in range(n, 0, -1):
        print((str(i) + ' ') * i)
# Example usage
print_reverse_number_pattern(5)  # Should print the reverse number pattern with 5 rows
# Exercise 21: Check if a user-entered string contains any digits using a for loop
# Expected Output:
#
# Enter a string: Pynative123Python
# The string contains at least one digit.
#
# Enter a string: PYnative
# The string does not contain any digits.
def contains_digit(input_string):
    for char in input_string:
        if char.isdigit():
            return True
    return False
# Example usage
user_input_string = input("Enter a string: ")
if contains_digit(user_input_string):
    print("The string contains at least one digit.")
else:
    print("The string does not contain any digits.")
# Exercise 22: Capitalize the first letter of each word in a string
# Expected Output:
#
# str1 = "pynative.com is for python lovers"
# # Output Pynative.com Is For Python Lovers
def capitalize_first_letter_of_each_word(input_string):
    return ' '.join(word.capitalize() for word in input_string.split())
# Example usage
input_string = "pynative.com is for python lovers"
result_capitalized = capitalize_first_letter_of_each_word(input_string)  # Should return "Pynative.com Is For Python Lovers"
print("Capitalized string:", result_capitalized)  # Output: "Pynative.com Is For Python Lovers"
# Exercise 23: Create a simple countdown timer using a while loop.
# Write a code to create a simple countdown timer of 5 seconds using a while loop.
#
# Once the timer finishes (when the remaining time reaches zero), print a “Time’s up!” message.
#
# Expected Output:
#
# Time remaining: 5 seconds
# Time remaining: 4 seconds
# Time remaining: 3 seconds
# Time remaining: 2 seconds
# Time remaining: 1 seconds
# Time's up!
import time
def countdown_timer(seconds):
    while seconds > 0:
        print(f"Time remaining: {seconds} seconds")
        time.sleep(1)  # Wait for 1 second
        seconds -= 1
    print("Time's up!")
# Example usage
countdown_timer(5)  # Should print countdown from 5 to 1 and then "Time's up!"


number = input("Enter a number: ")

