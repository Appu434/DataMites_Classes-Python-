
# Python Types and Operators
# Python Types
# Numeric Types
int_var = 10          # Integer
float_var = 10.5     # Float
complex_var = 3 + 4j # Complex
# Sequence Types
str_var = "Hello"     # String
list_var = [1, 2, 3] # List
tuple_var = (1, 2, 3) # Tuple
# Mapping Type
dict_var = {"name": "Alice", "age": 30} # Dictionary
# Set Types
set_var = {1, 2, 3} # Set
frozenset_var = frozenset({1, 2, 3}) # Frozenset
# Boolean Type
bool_var = True      # Boolean
# Binary Types
bytes_var = b"Hello" # Bytes
bytearray_var = bytearray([1, 2, 3]) # Bytearray
memoryview_var = memoryview(bytes_var) # Memoryview
# None Type
none_var = None      # NoneType

# Syntex, Identation, and Comments
# Python uses indentation to define the scope of loops, functions, and classes.
# Comments start with a '#' symbol and continue to the end of the line.
# Single-line comments
# This is a single-line comment

"""
Multi-line comments can be done using triple quotes.
This is a multi-line comment.
"""
# Variables and Constants
# Variables are created by assigning a value to a name.
# Constants are typically defined in uppercase, but Python does not enforce immutability.

PI = 3.14  # Constant
radius = 5  # Variable
area = PI * radius ** 2  # Calculate area of a circle

print(f"The area of the circle with radius {radius} is {area}")

#Arithmatic Operators
a = 10
b = 20

print(a + b)  # Addition
print(a - b)  # Subtraction
print(a * b)  # Multiplication
print(a / b)  # Division
print(a // b)  # Floor Division
print(a % b)  # Modulus
print(a ** b)  # Exponentiationb = 20

# Comparison Operators
print(a == b)  # Equal to
print(a != b)  # Not equal to
print(a > b)   # Greater than
print(a < b)   # Less than
print(a >= b)  # Greater than or equal to
print(a <= b)  # Less than or equal to

# Logical Operators
print(a > 5 and b < 30)  # Logical AND
print(a < 5 or b < 30)   # Logical OR
print(not (a < b))        # Logical NOT

# Assignment Operators
c = a + b  # Assigns the sum of a and b to c
print(c)

c += a  # c = c + a
print(c)

c -= b  # c = c - b
print(c)

c *= a  # c = c * a
print(c)

c /= b  # c = c / b
print(c)

c %= a  # c = c % a
print(c)

c **= b  # c = c ** b
print(c)

c //= a  # c = c // a
print(c)

# Identity Operators
x = [1, 2, 3]
y = x
z = [1, 2, 3]

print(x is y)  # True, because y is the same object as x
print(x is z)  # False, because z is a different object with the same content
print(x == z)  # True, because the content of x and z is the same

print(x is not y)  # False, because y is the same object as x
print(x is not z)  # True, because z is a different object

# Membership Operators
my_list = [1, 2, 3, 4, 5]
print(3 in my_list)  # True, because 3 is in the list
print(6 not in my_list)  # True, because 6 is not in the list

# String Operators
str1 = "Hello"
str2 = "World"

print(str1 + " " + str2)  # String concatenation
print(str1 * 3)            # Repeats str1 three times
print("l" in str1)         # Checks if 'l' is in str1
print("z" not in str2)     # Checks if 'z' is not in str2

# List Operators
list1 = [1, 2, 3]
list2 = [4, 5, 6]

print(list1 + list2)      # List concatenation
print(list1 * 2)          # Repeats list1 two times
print(2 in list1)         # Checks if 2 is in list1
print(7 not in list2)     # Checks if 7 is not in list2

# Tuple Operators
tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)

print(tuple1 + tuple2)    # Tuple concatenation
print(tuple1 * 2)          # Repeats tuple1 two times
print(2 in tuple1)         # Checks if 2 is in tuple1
print(7 not in tuple2)     # Checks if 7 is not in tuple2

# Dictionary Operators
dict1 = {"a": 1, "b": 2}
dict2 = {"c": 3, "d": 4}

print(dict1)               # Prints the dictionary
print(dict1.keys())        # Prints the keys of dict1
print(dict1.values())      # Prints the values of dict1
print("a" in dict1)        # Checks if 'a' is a key in dict1
print("e" not in dict2)    # Checks if 'e' is not a key in dict2

# Set Operators
set1 = {1, 2, 3}
set2 = {4, 5, 6}

print(set1 | set2)         # Union of set1 and set2
print(set1 & set2)         # Intersection of set1 and set2
print(set1 - set2)         # Difference of set1 and set2
print(set1 ^ set2)         # Symmetric difference of set1 and set2
print(2 in set1)           # Checks if 2 is in set1
print(7 not in set2)       # Checks if 7 is not in set2

