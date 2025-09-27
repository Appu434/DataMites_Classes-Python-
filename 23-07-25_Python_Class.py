#### LOOPS ?
#### 1. For Loop
#### 2. While Loop
#### 3. Nested Loop
#### 4. Loop Control Statements
#### 5. Looping through a string
#### 6. Looping through a list
#### 7. Looping through a dictionary
#### 8. Looping through a set
#### 9. Looping through a tuple
#### 10. Looping through a file
#### 11. Looping through a range
#### 12. Looping through an iterable
#### 13. Looping through a generator
#### 14. Looping through a collection
#### 15. Looping through a sequence
#### 16. Looping through a map
#### 17. Looping through a filter
#### 18. Looping through a zip
#### 19. Looping through a list comprehension
#### 20. Looping through a dictionary comprehension
#### 21. Looping through a set comprehension
#### 22. Looping through a tuple comprehension
#### 23. Looping through a string comprehension

# While Loop ?
# A while loop is used to execute a block of code repeatedly as long as a given condition is true.
# The syntax of a while loop is:
# while condition:
#     # code to be executed
# Example of a while loop
count = 0
while count < 5:
    print("Count is:", count)
    count += 1
# In this example, the loop will continue to execute as long as the value of count is less than 5.
# When the condition becomes false, the loop will terminate.
# The output will be:
# Count is: 0
# Count is: 1
# Count is: 2
# Count is: 3
# Count is: 4

# Print a list in while loop.
my_list = [1, 2, 3, 4, 5]
index = 0
while index < len(my_list):
    print(my_list[index])
    index += 1
# In this example, we use a while loop to iterate through the list my_list and print each element.
# The loop continues until the index reaches the length of the list.
# The output will be:
# 1
# 2
# 3
# 4
# 5

# Print list1 = [1,12,133,1444,15555]
list1 = [1, 12, 133, 1444, 15555]
index = 0
while index < len(list1):
    print(list1[index])
    index += 1
# In this example, we use a while loop to iterate through the list list1 and print each element.
# The loop continues until the index reaches the length of the list.
# The output will be:
# 1
# 12
# 133
# 1444
# 15555

# For Loop ?
# A for loop is used to iterate over a sequence (like a list, tuple, string, or range) and execute a block of code for each item in the sequence.
# The syntax of a for loop is:
# for item in sequence:
#     # code to be executed
# Example of a for loop
for i in range(5):
    print("Iteration:", i)
# In this example, the loop will iterate over the range of numbers from 0 to 4 (inclusive) and print the current iteration number.
# The output will be:
# Iteration: 0
# Iteration: 1
# Iteration: 2
# Iteration: 3
# Iteration: 4
# Print a list in for loop.
my_list = [1, 2, 3, 4, 5]
for item in my_list:
    print(item)
# In this example, we use a for loop to iterate through the list my_list and print each element.
# The output will be:
# 1
# 2
# 3
# 4
# 5
# Print list1 = [1,12,133,1444,15555]
list1 = [1, 12, 133, 1444, 15555]
for item in list1:
    print(item)
# In this example, we use a for loop to iterate through the list list1 and print each element.
# The output will be:
# 1
# 12
# 133
# 1444
# 15555
# Nested Loop ?
# A nested loop is a loop inside another loop. It allows you to iterate over multiple sequences or perform more complex iterations.
# The syntax of a nested loop is:
# for item1 in sequence1:
#     for item2 in sequence2:
#         # code to be executed
# Example of a nested loop
for i in range(3):
    for j in range(2):
        print("i:", i, "j:", j)
# In this example, the outer loop iterates over the range of numbers from 0 to 2 (inclusive), and for each iteration of the outer loop, the inner loop iterates over the range of numbers from 0 to 1 (inclusive).
# The output will be:
# i: 0 j: 0
# i: 0 j: 1
# i: 1 j: 0
# i: 1 j: 1
# i: 2 j: 0
# i: 2 j: 1
# Print a list in nested loop.
my_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
for sublist in my_list:
    for item in sublist:
        print(item)
# In this example, we use a nested loop to iterate through a list of lists (my_list) and print each element.
# The outer loop iterates through each sublist, and the inner loop iterates through each item in the sublist.
# The output will be:
# 1
# 2
# 3
# 4
# 5
# 6
# Print list1 = [[1,12,133],[1444,15555]]
list1 = [[1, 12, 133], [1444, 15555]]
for sublist in list1:
    for item in sublist:
        print(item)
# In this example, we use a nested loop to iterate through a list of lists (list1) and print each element.
# The outer loop iterates through each sublist, and the inner loop iterates through each item in the sublist.
# The output will be:
# 1
# 12
# 133
# 1444
# 15555
a = ["red", "green", "blue"]
b = ["apple", "banana", "cherry"]
for i in a:
    for h in b:
        print(i,h)
# In this example, we use a nested loop to iterate through two lists (a and b) and print each combination of elements.
# The outer loop iterates through each element in list a, and the inner loop iterates through each element in list b.
# The output will be:
# red apple
# red banana
# red cherry
# green apple
# green banana
# green cherry
# blue apple
# blue banana
# blue cherry
# multiply numbers 1 to 10
for i in range(1, 11):
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)
# In this example, we use a nested loop to multiply numbers from 1 to 10.
# The outer loop iterates through the numbers from 1 to 10, and the inner loop iterates through the same range to perform the multiplication.
# The output will be:
# 1 x 1 = 1
# 1 x 2 = 2
# 1 x 3 = 3
# 1 x 4 = 4

# print numbers from 1 to n
n = 10
for i in range(1, n + 1):
    print(i)
# In this example, we use a for loop to print numbers from 1 to n (where n is 10).
# The loop iterates through the range from 1 to n (inclusive) and prints each number.
# The output will be:
# 1
# 2
# ......

i=1
while i<10:
    print(i)
    i += 1
# In this example, we use a while loop to print numbers from 1 to 9.
# The loop continues as long as the value of i is less than 10, and it increments i by 1 in each iteration.




#factorial of a number
# user input to get the number
n = int(input("Enter a number to calculate its factorial: "))
# Initialize the factorial variable
factorial = 1
# Calculate the factorial using a for loop
for i in range(1, n + 1):
    factorial *= i

# Print the result
print(f"The factorial of {n} is: {factorial}")
# In this example, we use a for loop to calculate the factorial of a number entered by the user.


# find the factorial of a number using a while loop
n = int(input("Enter a number to calculate its factorial: "))
# Initialize the factorial variable
factorial = 1
# Initialize the counter variable
counter = 1
# Calculate the factorial using a while loop
while counter <= n:
    factorial *= counter
    counter += 1
# Print the result
print(f"The factorial of {n} is: {factorial}")
# In this example, we use a while loop to calculate the factorial of a number entered by the user.

# Print numbers 10 to 1 in reverse order using a for loop
for i in range(10, 0, -1):
    print(i)
# In this example, we use a for loop to print numbers from 10 to 1 in reverse order.

# functions
def print_numbers_reverse(n):
    for i in range(n, 0, -1):
        print(i)
# In this example, we define a function called print_numbers_reverse that takes a number n as an argument and prints numbers from n to 1 in reverse order.
# Call the function with n = 10
print_numbers_reverse(10)
# In this example, we call the function print_numbers_reverse with the argument 10, which will print numbers from 10 to 1 in reverse order.
# Print numbers 10 to 1 in reverse order using a while loop
def print_numbers_reverse_while(n):
    i = n
    while i > 0:
        print(i)
        i -= 1
# In this example, we define a function called print_numbers_reverse_while that takes a number n as an argument and prints numbers from n to 1 in reverse order using a while loop.
# Call the function with n = 10
print_numbers_reverse_while(10)
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

# what is for loop?
# A for loop is a control flow statement that allows you to iterate over a sequence (like a list, tuple, string, or range) and execute a block of code for each item in the sequence.
# The syntax of a for loop is:
# for item in sequence:
#     # code to be executed
# Example of a for loop
for i in range(5):
    print("Iteration:", i)
# In this example, the loop will iterate over the range of numbers from 0 to 4 (inclusive) and print the current iteration number.

# Print first 10 natural numbers using while loop and for loop
def print_natural_numbers_while(n):
    count = 1
    while count <= n:
        print(count)
        count += 1
# In this example, we define a function called print_natural_numbers_while that takes a number n as an argument and prints the first n natural numbers using a while loop.
# Call the function with n = 10
print_natural_numbers_while(10)
def print_natural_numbers_for(n):
    for i in range(1, n + 1):
        print(i)
# In this example, we define a function called print_natural_numbers_for that takes a number n as an argument and prints the first n natural numbers using a for loop.
# Call the function with n = 10
print_natural_numbers_for(10)

# Print first 10 natural numbers using while loop and for loop using input
def print_natural_numbers_while_input():
    n = int(input("Enter a number to print first n natural numbers: "))
    count = 1
    while count <= n:
        print(count)
        count += 1
# In this example, we define a function called print_natural_numbers_while_input that prompts the user to enter a number n and prints the first n natural numbers using a while loop.
# Call the function
print_natural_numbers_while_input()

def print_natural_numbers_for_input():
    n = int(input("Enter a number to print first n natural numbers: "))
    for i in range(1, n + 1):
        print(i)
# In this example, we define a function called print_natural_numbers_for_input that prompts the user to enter a number n and prints the first n natural numbers using a for loop.
# Call the function
print_natural_numbers_for_input()

#Print the following pattern
#Write a Python code to print the following number pattern using a loop.
#1
#1 2
#1 2 3
#1 2 3 4
#1 2 3 4 5
def print_number_pattern(n):
    for i in range(1, n + 1):
        for j in range(1, i + 1):
            print(j, end=' ')
        print()  # Move to the next line after each row
# In this example, we define a function called print_number_pattern that takes a number n as an argument and prints the specified number pattern using nested loops.
# Call the function with n = 5
print_number_pattern(5)
# In this example, we call the function print_number_pattern with the argument 5, which will print the following pattern:

# now using while loop
def print_number_pattern_while(n):
    i = 1
    while i <= n:
        j = 1
        while j <= i:
            print(j, end=' ')
            j += 1
        print()  # Move to the next line after each row
        i += 1
# In this example, we define a function called print_number_pattern_while that takes a number n as an argument and prints the specified number pattern using nested while loops.
# Call the function with n = 5
print_number_pattern_while(5)
# In this example, we call the function print_number_pattern_while with the argument 5, which will print the following pattern:

# Calculate sum of all numbers from 1 to a given number using user input
def sum_of_numbers(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total
# In this example, we define a function called sum_of_numbers that takes a number n as an argument and calculates the sum of all numbers from 1 to n using a for loop.
# Call the function with user input
def sum_of_numbers_input():
    n = int(input("Enter a number to calculate the sum of all numbers from 1 to n: "))
    total = sum_of_numbers(n)
    print(f"The sum of all numbers from 1 to {n} is: {total}")
# In this example, we define a function called sum_of_numbers_input that prompts the user to enter a number n and calculates the sum of all numbers from 1 to n using the sum_of_numbers function.
# Call the function
sum_of_numbers_input()
# Calculate sum of all numbers from 1 to a given number using while loop
def sum_of_numbers_while(n):
    total = 0
    count = 1
    while count <= n:
        total += count
        count += 1
    return total
# In this example, we define a function called sum_of_numbers_while that takes a number n as an argument and calculates the sum of all numbers from 1 to n using a while loop.
# Call the function with user input
def sum_of_numbers_while_input():
    n = int(input("Enter a number to calculate the sum of all numbers from 1 to n: "))
    total = sum_of_numbers_while(n)
    print(f"The sum of all numbers from 1 to {n} is: {total}")
# In this example, we define a function called sum_of_numbers_while_input that prompts the user to enter a number n and calculates the sum of all numbers from 1 to n using the sum_of_numbers_while function.
# Call the function
sum_of_numbers_while_input()






