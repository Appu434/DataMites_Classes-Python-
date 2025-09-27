#string_slicing
#slicing is a way to extract a part of the string

a = 'hello world'
print(a[0])  # h
print(a[1])  # e
print(a[2])  # l
print(a[3])  # l
print(a[4])  # o
print(a[5])  # space
print(a[6])  # w
print(a[7])  # o
print(a[8])  # r
print(a[9])  # l
print(a[10]) # d

print(a[-1]) # d, negative indexing starts from the end
print(a[-2]) # l
print(a[-3]) # r
print(a[-4]) # o
print(a[-5]) # w
print(a[-6]) # space
print(a[-7]) # o
print(a[-8]) # l
print(a[-9]) # l
print(a[-10])# e
print(a[-11])# h

print(a[0:5])  # hello, slicing from index 0 to 4
print(a[6:11]) # world, slicing from index 6 to 10
print(a[:5])   # hello, slicing from start to index 4
print(a[6:])   # world, slicing from index 6 to end
print(a[-5:])  # world, slicing from index -5 to end
print(a[:-6])  # hello, slicing from start to index -7
print(a[::2])  # hlo ol, slicing with step 2
print(a[::-1]) # dlrow olleh, reversing the string
print(a[-1:-6:-1]) # dlrow, slicing from -1 to -5 in reverse order
print(a[6:11:1]) # world, slicing from index 6 to 10 with step 1
print(a[0:11:2]) # hlowrd, slicing from index 0 to 10 with step 2

# String Slicing with Step
print(a[::2])  # hlo ol, every second character
print(a[::-1]) # dlrow olleh, reversing the string
print(a[-1:-6:-1]) # dlrow, slicing from -1 to -5 in reverse order
print(a[6:11:1]) # world, slicing from index 6 to 10 with step 1
print(a[0:11:2]) # hlowrd, slicing from index 0 to 10 with step 2

# String Slicing with Negative Indices
print(a[-1:-6:-1])  # dlrow, slicing from -1 to -5 in reverse order
print(a[-6:-11:-1]) # hello, slicing from -6 to -10 in reverse order
print(a[-11:])      # hello world, slicing from -11 to end
print(a[:-6])       # hello, slicing from start to -6
print(a[-1:0:-1])  # d l o w , slicing from -1 to 0 in reverse order

# String Slicing with Mixed Indices
print(a[0:5])       # hello, slicing from index 0 to 4
print(a[6:11])      # world, slicing from index 6 to 10
print(a[:5])        # hello, slicing from start to index 4
print(a[6:])        # world, slicing from index 6 to end
print(a[-5:])       # world, slicing from index -5 to end
print(a[:-6])       # hello, slicing from start to index -7
print(a[::2])       # hlo ol, every second character
print(a[::-1])      # dlrow olleh, reversing the string

# Functions
def greet(name):
    """Function to greet a person."""
    return f"Hello, {name}!"
def add(a, b):
    """Function to add two numbers."""
    return a + b

# All functions in Python are objects, and they can be passed around like any other object.
def main():
    """Main function to demonstrate the usage of other functions."""
    print(greet("Alice"))
    print(f"Sum of 5 and 3 is: {add(5, 3)}")

# s. replace() method
def replace_example():
    """Example of using the replace method on a string."""
    s = "Hello, World!"
    new_s = s.replace("World", "Python")
    print(new_s)  # Output: Hello, Python!
if __name__ == "__main__":
    main()
    replace_example()

# Import keyword
# The import keyword is used to include the functionality of one module into another.
import math  # Importing the math module
print(math.sqrt(16))  # Output: 4.0, using the sqrt function from the math module

# Delete keyword
# The del keyword is used to delete objects in Python.
x = [1, 2, 3, 4, 5]
print(x)  # Output: [1, 2, 3, 4, 5]
del x[2]  # Deleting the element at index 2
print(x)  # Output: [1, 2, 4, 5]

# The pass keyword
# The pass keyword is used as a placeholder for future code. It does nothing when executed.
def placeholder_function():
    """A function that does nothing."""
    pass  # This function is intentionally left empty
# Using the pass keyword in a loop
for i in range(5):
    if i == 2:
        pass  # Placeholder for future code
    print(i)  # Output: 0, 1, 2, 3, 4

# The assert keyword
# The assert keyword is used for debugging purposes. It tests a condition and raises an AssertionError if the condition is false.
def assert_example():
    """Example of using assert to check a condition."""
    x = 10
    assert x > 5, "x should be greater than 5"  # This will not raise an error
    assert x < 5, "x should be less than 5"  # This will raise an AssertionError
try:
        assert_example()
except AssertionError as e:
    print(f"AssertionError: {e}")

# The with keyword
# The with keyword is used to wrap the execution of a block with methods defined by a context manager.
with open("example.txt", "w") as file:
    file.write("Hello, World!")  # Writing to a file using the with statement

# The global keyword
# The global keyword is used to declare a variable as global, allowing it to be accessed inside a function.
global_var = "I am global"
def global_example():
    """Example of using the global keyword."""
    global global_var  # Declare global_var as global
    global_var = "I have been modified"  # Modify the global variable
    print(global_var)  # Output: I have been modified
if __name__ == "__main__":
    global_example()
    print(global_var)  # Output: I have been modified

#concatination
# Concatenation of strings
def concatenate_strings(str1, str2):
    """Function to concatenate two strings."""
    return str1 + str2
def main_concatenate():
    """Main function to demonstrate string concatenation."""
    str1 = "Hello, "
    str2 = "World!"
    result = concatenate_strings(str1, str2)
    print(result)  # Output: Hello, World!
if __name__ == "__main__":
    main_concatenate()

# Find Questient and Remainder
def find_quotient_remainder(a, b):
    """Function to find the quotient and remainder of two numbers."""
    quotient = a // b
    remainder = a % b
    return quotient, remainder
def main_quotient_remainder():
    """Main function to demonstrate finding quotient and remainder."""
    a = 10
    b = 3
    quotient, remainder = find_quotient_remainder(a, b)
    print(f"Quotient: {quotient}, Remainder: {remainder}")  # Output: Quotient: 3, Remainder: 1
if __name__ == "__main__":
    main_quotient_remainder()

# Relational Operators
def relational_operators_example():
    """Example of using relational operators."""
    a = 5
    b = 10
    print(a < b)   # True, because 5 is less than 10
    print(a <= b)  # True, because 5 is less than or equal to 10
    print(a > b)   # False, because 5 is not greater than 10
    print(a >= b)  # False, because 5 is not greater than or equal to 10
    print(a == b)  # False, because 5 is not equal to 10
    print(a != b)  # True, because 5 is not equal to 10
def main_relational():
    """Main function to demonstrate relational operators."""
    relational_operators_example()
if __name__ == "__main__":
    main_relational()

# string membership operators
def string_membership_example():
    """Example of using membership operators in strings."""
    my_string = "Hello, World!"
    print('H' in my_string)  # True, because 'H' is in the string
    print('h' not in my_string)  # True, because 'h' is not in the string
    print('World' in my_string)  # True, because 'World' is in the string
    print('Python' not in my_string)  # True, because 'Python' is not in the string
def main_string_membership():
    """Main function to demonstrate string membership operators."""
    string_membership_example()
if __name__ == "__main__":
    main_string_membership()

# string partition
def string_partition_example():
    """Example of using the partition method on a string."""
    my_string = "Hello, World!"
    partitioned = my_string.partition(", ")
    print(partitioned)  # Output: ('Hello', ', ', 'World!')
    print(partitioned[0])  # Output: Hello
    print(partitioned[1])  # Output: ,
    print(partitioned[2])  # Output: World!

def main_string_partition():
    """Main function to demonstrate string partitioning."""
    string_partition_example()
if __name__ == "__main__":
    main_string_partition()

# string split
def string_split_example():
    """Example of using the split method on a string."""
    my_string = "Hello, World! Welcome to Python."
    split_string = my_string.split(" ")
    print(split_string)  # Output: ['Hello,', 'World!', 'Welcome', 'to', 'Python.']
    print(split_string[0])  # Output: Hello,
    print(split_string[1])  # Output: World!
def main_string_split():
    """Main function to demonstrate string splitting."""
    string_split_example()
if __name__ == "__main__":
    main_string_split()

# string join
def string_join_example():
    """Example of using the join method on a list of strings."""
    my_list = ['Hello', 'World', 'Welcome', 'to', 'Python']
    joined_string = " ".join(my_list)
    print(joined_string)  # Output: Hello World Welcome to Python
    print(joined_string.split(" "))  # Output: ['Hello', 'World', 'Welcome', 'to', 'Python']
def main_string_join():

    """Main function to demonstrate string joining."""
    string_join_example()
if __name__ == "__main__":
    main_string_join()

# String count
def string_count_example():
    """Example of using the count method on a string."""
    my_string = "Hello, World! Hello, Python!"
    count_hello = my_string.count("Hello")
    count_world = my_string.count("World")
    print(f"'Hello' appears {count_hello} times.")  # Output: 'Hello' appears 2 times.
    print(f"'World' appears {count_world} times.")  # Output: 'World' appears 1 times.
def main_string_count():
    """Main function to demonstrate string counting."""
    string_count_example()
if __name__ == "__main__":
    main_string_count()

# String find
def string_find_example():
    """Example of using the find method on a string."""
    my_string = "Hello, World! Welcome to Python."
    index_hello = my_string.find("Hello")
    index_world = my_string.find("World")
    index_python = my_string.find("Python")
    print(f"'Hello' found at index: {index_hello}")  # Output: 'Hello' found at index: 0
    print(f"'World' found at index: {index_world}")  # Output: 'World' found at index: 7
    print(f"'Python' found at index: {index_python}")  # Output: 'Python' found at index: 22
def main_string_find():
    """Main function to demonstrate string finding."""
    string_find_example()
if __name__ == "__main__":
    main_string_find()

# String replace
def string_replace_example():
    """Example of using the replace method on a string."""
    my_string = "Hello, World! Welcome to Python."
    replaced_string = my_string.replace("World", "Universe")
    print(replaced_string)  # Output: Hello, Universe! Welcome to Python.
    print(my_string)  # Original string remains unchanged
def main_string_replace():
    """Main function to demonstrate string replacing."""
    string_replace_example()
if __name__ == "__main__":
    main_string_replace()

# String upper and lower
def string_case_example():
    """Example of using upper and lower methods on a string."""
    my_string = "Hello, World!"
    upper_string = my_string.upper()
    lower_string = my_string.lower()
    print(upper_string)  # Output: HELLO, WORLD!
    print(lower_string)  # Output: hello, world!
def main_string_case():
    """Main function to demonstrate string case conversion."""
    string_case_example()
if __name__ == "__main__":
    main_string_case()

# String title and capitalize
def string_title_capitalize_example():
    """Example of using title and capitalize methods on a string."""
    my_string = "hello, world! welcome to python."
    title_string = my_string.title()
    capitalize_string = my_string.capitalize()
    print(title_string)  # Output: Hello, World! Welcome To Python.
    print(capitalize_string)  # Output: Hello, world! welcome to python.
def main_string_title_capitalize():
    """Main function to demonstrate string title and capitalize."""
    string_title_capitalize_example()
if __name__ == "__main__":
    main_string_title_capitalize()

# String strip, lstrip, rstrip
def string_strip_example():
    """Example of using strip, lstrip, and rstrip methods on a string."""
    my_string = "   Hello, World!   "
    stripped_string = my_string.strip()
    lstripped_string = my_string.lstrip()
    rstripped_string = my_string.rstrip()
    print(f"Stripped: '{stripped_string}'")  # Output: 'Hello, World!'
    print(f"LStripped: '{lstripped_string}'")  # Output: 'Hello, World!   '
    print(f"RStripped: '{rstripped_string}'")  # Output: '   Hello, World!'
def main_string_strip():
    """Main function to demonstrate string stripping."""
    string_strip_example()
if __name__ == "__main__":
    main_string_strip()

# String trim
def string_trim_example():
    """Example of using the trim method on a string."""
    my_string = "   Hello, World!   "
    trimmed_string = my_string.strip()  # Python does not have a trim method, but strip() serves the same purpose
    print(f"Trimmed: '{trimmed_string}'")  # Output: 'Hello, World!'
def main_string_trim():
    """Main function to demonstrate string trimming."""
    string_trim_example()
if __name__ == "__main__":
    main_string_trim()

# String clean
def string_clean_example():
    """Example of cleaning a string by removing unwanted characters."""
    my_string = "Hello, World! @2023"
    cleaned_string = ''.join(char for char in my_string if char.isalnum() or char.isspace())
    print(f"Cleaned: '{cleaned_string}'")  # Output: 'Hello World 2023'
def main_string_clean():
    """Main function to demonstrate string cleaning."""
    string_clean_example()
if __name__ == "__main__":
    main_string_clean()

# String splitlines
def string_splitlines_example():
    """Example of using the splitlines method on a string."""
    my_string = "Hello, World!\nWelcome to Python.\nHave a great day!"
    split_lines = my_string.splitlines()
    print(split_lines)  # Output: ['Hello, World!', 'Welcome to Python.', 'Have a great day!']
    for line in split_lines:
        print(line)  # Print each line separately
def main_string_splitlines():
    """Main function to demonstrate string splitlines."""
    string_splitlines_example()
if __name__ == "__main__":
    main_string_splitlines()

# String startswith and endswith
def string_startswith_endswith_example():
    """Example of using startswith and endswith methods on a string."""
    my_string = "Hello, World!"
    starts_with_hello = my_string.startswith("Hello")
    ends_with_world = my_string.endswith("World!")
    print(f"Starts with 'Hello': {starts_with_hello}")  # Output: True
    print(f"Ends with 'World!': {ends_with_world}")  # Output: True
def main_string_startswith_endswith():
    """Main function to demonstrate string startswith and endswith."""
    string_startswith_endswith_example()
if __name__ == "__main__":
    main_string_startswith_endswith()


# Typecasting
# Typecasting is the process of converting one data type to another.
# Here are some common typecasting examples in Python:
def typecasting_example():
    """Example of typecasting in Python."""
    # Integer to String
    num = 42
    str_num = str(num)
    print(f"Integer to String: {str_num} (Type: {type(str_num)})")  # Output: '42' (Type: <class 'str'>)

    # String to Integer
    str_value = "100"
    int_value = int(str_value)
    print(f"String to Integer: {int_value} (Type: {type(int_value)})")  # Output: 100 (Type: <class 'int'>)

    # Float to Integer
    float_value = 3.14
    int_from_float = int(float_value)
    print(f"Float to Integer: {int_from_float} (Type: {type(int_from_float)})")  # Output: 3 (Type: <class 'int'>)

    # Integer to Float
    int_to_float = float(num)
    print(f"Integer to Float: {int_to_float} (Type: {type(int_to_float)})")  # Output: 42.0 (Type: <class 'float'>)

    # String to Float
    str_float = "3.14"
    float_from_str = float(str_float)
    print(f"String to Float: {float_from_str} (Type: {type(float_from_str)})")  # Output: 3.14 (Type: <class 'float'>)

    # List to Tuple
    my_list = [1, 2, 3]
    my_tuple = tuple(my_list)
    print(f"List to Tuple: {my_tuple} (Type: {type(my_tuple)})")  # Output: (1, 2, 3) (Type: <class 'tuple'>)

    # Tuple to List
    my_tuple = (4, 5, 6)
    my_list_from_tuple = list(my_tuple)
    print(f"Tuple to List: {my_list_from_tuple} (Type: {type(my_list_from_tuple)})")  # Output: [4, 5, 6] (Type: <class 'list'>)
def main_typecasting():
    """Main function to demonstrate typecasting."""
    typecasting_example()
if __name__ == "__main__":
    main_typecasting()

#typecasting Types
# In Python, typecasting can be done using built-in functions to convert between different data types.
# 1st type is Numeric Typecasting
def numeric_typecasting_example():
    """Example of numeric typecasting in Python."""
    # Integer to Float
    int_value = 10
    float_value = float(int_value)
    print(f"Integer to Float: {float_value} (Type: {type(float_value)})")  # Output: 10.0 (Type: <class 'float'>)

    # Float to Integer
    float_value = 10.75
    int_from_float = int(float_value)
    print(f"Float to Integer: {int_from_float} (Type: {type(int_from_float)})")  # Output: 10 (Type: <class 'int'>)

    # String to Integer
    str_value = "123"
    int_from_str = int(str_value)
    print(f"String to Integer: {int_from_str} (Type: {type(int_from_str)})")  # Output: 123 (Type: <class 'int'>)

    # String to Float
    str_float = "123.45"
    float_from_str = float(str_float)
    print(f"String to Float: {float_from_str} (Type: {type(float_from_str)})")  # Output: 123.45 (Type: <class 'float'>)

def main_numeric_typecasting():
    """Main function to demonstrate numeric typecasting."""
    numeric_typecasting_example()
if __name__ == "__main__":
    main_numeric_typecasting()

# 2nd type is String Typecasting
def string_typecasting_example():
    """Example of string typecasting in Python."""
    # Integer to String
    int_value = 42
    str_from_int = str(int_value)
    print(f"Integer to String: {str_from_int} (Type: {type(str_from_int)})")  # Output: '42' (Type: <class 'str'>)

    # Float to String
    float_value = 3.14
    str_from_float = str(float_value)
    print(f"Float to String: {str_from_float} (Type: {type(str_from_float)})")  # Output: '3.14' (Type: <class 'str'>)

    # List to String
    my_list = ['Hello', 'World']
    str_from_list = ', '.join(my_list)
    print(f"List to String: {str_from_list} (Type: {type(str_from_list)})")  # Output: 'Hello, World' (Type: <class 'str'>)

    # Tuple to String
    my_tuple = (1, 2, 3)
    str_from_tuple = ', '.join(map(str, my_tuple))
    print(f"Tuple to String: {str_from_tuple} (Type: {type(str_from_tuple)})")  # Output: '1, 2, 3' (Type: <class 'str'>)
def main_string_typecasting():
    """Main function to demonstrate string typecasting."""
    string_typecasting_example()
if __name__ == "__main__":
    main_string_typecasting()

# 3rd type is List Typecasting
def list_typecasting_example():
    """Example of list typecasting in Python."""
    # String to List
    my_string = "Hello, World!"
    list_from_string = list(my_string)
    print(f"String to List: {list_from_string} (Type: {type(list_from_string)})")  # Output: ['H', 'e', 'l', 'l', 'o', ',', ' ', 'W', 'o', 'r', 'l', 'd', '!'] (Type: <class 'list'>)

    # Tuple to List
    my_tuple = (1, 2, 3)
    list_from_tuple = list(my_tuple)
    print(f"Tuple to List: {list_from_tuple} (Type: {type(list_from_tuple)})")  # Output: [1, 2, 3] (Type: <class 'list'>)

    # Set to List
    my_set = {4, 5, 6}
    list_from_set = list(my_set)
    print(f"Set to List: {list_from_set} (Type: {type(list_from_set)})")  # Output: [4, 5, 6] (Type: <class 'list'>)
def main_list_typecasting():
    """Main function to demonstrate list typecasting."""
    list_typecasting_example()
if __name__ == "__main__":
    main_list_typecasting()

# 4th type is Tuple Typecasting
def tuple_typecasting_example():
    """Example of tuple typecasting in Python."""
    # List to Tuple
    my_list = [1, 2, 3]
    tuple_from_list = tuple(my_list)
    print(f"List to Tuple: {tuple_from_list} (Type: {type(tuple_from_list)})")  # Output: (1, 2, 3) (Type: <class 'tuple'>)

    # String to Tuple
    my_string = "Hello"
    tuple_from_string = tuple(my_string)
    print(f"String to Tuple: {tuple_from_string} (Type: {type(tuple_from_string)})")  # Output: ('H', 'e', 'l', 'l', 'o') (Type: <class 'tuple'>)

    # Set to Tuple
    my_set = {4, 5, 6}
    tuple_from_set = tuple(my_set)
    print(f"Set to Tuple: {tuple_from_set} (Type: {type(tuple_from_set)})")  # Output: (4, 5, 6) (Type: <class 'tuple'>)
def main_tuple_typecasting():
    """Main function to demonstrate tuple typecasting."""
    tuple_typecasting_example()
if __name__ == "__main__":
    main_tuple_typecasting()

# 5th type is Set Typecasting
def set_typecasting_example():
    """Example of set typecasting in Python."""
    # List to Set
    my_list = [1, 2, 3, 3]
    set_from_list = set(my_list)
    print(f"List to Set: {set_from_list} (Type: {type(set_from_list)})")  # Output: {1, 2, 3} (Type: <class 'set'>)

    # Tuple to Set
    my_tuple = (4, 5, 6, 6)
    set_from_tuple = set(my_tuple)
    print(f"Tuple to Set: {set_from_tuple} (Type: {type(set_from_tuple)})")  # Output: {4, 5, 6} (Type: <class 'set'>)

    # String to Set
    my_string = "Hello"
    set_from_string = set(my_string)
    print(f"String to Set: {set_from_string} (Type: {type(set_from_string)})")  # Output: {'H', 'e', 'l', 'o'} (Type: <class 'set'>)
def main_set_typecasting():
    """Main function to demonstrate set typecasting."""
    set_typecasting_example()
if __name__ == "__main__":
    main_set_typecasting()

# 6th type is Dictionary Typecasting
def dict_typecasting_example():
    """Example of dictionary typecasting in Python."""
    # List of Tuples to Dictionary
    my_list_of_tuples = [('a', 1), ('b', 2), ('c', 3)]
    dict_from_list = dict(my_list_of_tuples)
    print(f"List of Tuples to Dictionary: {dict_from_list} (Type: {type(dict_from_list)})")  # Output: {'a': 1, 'b': 2, 'c': 3} (Type: <class 'dict'>)

    # Tuple of Tuples to Dictionary
    my_tuple_of_tuples = (('x', 10), ('y', 20), ('z', 30))
    dict_from_tuple = dict(my_tuple_of_tuples)
    print(f"Tuple of Tuples to Dictionary: {dict_from_tuple} (Type: {type(dict_from_tuple)})")  # Output: {'x': 10, 'y': 20, 'z': 30} (Type: <class 'dict'>)

    # List of Lists to Dictionary
    my_list_of_lists = [['key1', 'value1'], ['key2', 'value2']]
    dict_from_lists = dict(my_list_of_lists)
    print(f"List of Lists to Dictionary: {dict_from_lists} (Type: {type(dict_from_lists)})")  # Output: {'key1': 'value1', 'key2': 'value2'} (Type: <class 'dict'>)
def main_dict_typecasting():
    """Main function to demonstrate dictionary typecasting."""
    dict_typecasting_example()
if __name__ == "__main__":
    main_dict_typecasting()

# 7th type is Boolean Typecasting
def boolean_typecasting_example():
    """Example of boolean typecasting in Python."""
    # Integer to Boolean
    int_value = 1
    bool_from_int = bool(int_value)
    print(f"Integer to Boolean: {bool_from_int} (Type: {type(bool_from_int)})")  # Output: True (Type: <class 'bool'>)

    # String to Boolean
    str_value = "Hello"
    bool_from_str = bool(str_value)
    print(f"String to Boolean: {bool_from_str} (Type: {type(bool_from_str)})")  # Output: True (Type: <class 'bool'>)

    # Empty String to Boolean
    empty_str = ""
    bool_from_empty_str = bool(empty_str)
    print(f"Empty String to Boolean: {bool_from_empty_str} (Type: {type(bool_from_empty_str)})")  # Output: False (Type: <class 'bool'>)

    # List to Boolean
    my_list = [1, 2, 3]
    bool_from_list = bool(my_list)
    print(f"List to Boolean: {bool_from_list} (Type: {type(bool_from_list)})")  # Output: True (Type: <class 'bool'>)
def main_boolean_typecasting():
    """Main function to demonstrate boolean typecasting."""
    boolean_typecasting_example()
if __name__ == "__main__":
    main_boolean_typecasting()

# 8th type is Complex Typecasting
def complex_typecasting_example():
    """Example of complex typecasting in Python."""
    # Integer to Complex
    int_value = 5
    complex_from_int = complex(int_value)
    print(f"Integer to Complex: {complex_from_int} (Type: {type(complex_from_int)})")  # Output: (5+0j) (Type: <class 'complex'>)

    # Float to Complex
    float_value = 3.14
    complex_from_float = complex(float_value)
    print(f"Float to Complex: {complex_from_float} (Type: {type(complex_from_float)})")  # Output: (3.14+0j) (Type: <class 'complex'>)

    # String to Complex (valid format)
    str_value = "2+3j"
    complex_from_str = complex(str_value)
    print(f"String to Complex: {complex_from_str} (Type: {type(complex_from_str)})")  # Output: (2+3j) (Type: <class 'complex'>)
def main_complex_typecasting():
    """Main function to demonstrate complex typecasting."""
    complex_typecasting_example()
if __name__ == "__main__":
    main_complex_typecasting()

# 9th type is None Typecasting
def none_typecasting_example():
    """Example of None typecasting in Python."""
    # None to Boolean
    none_value = None
    bool_from_none = bool(none_value)
    print(f"None to Boolean: {bool_from_none} (Type: {type(bool_from_none)})")  # Output: False (Type: <class 'bool'>)

    # None to String
    str_from_none = str(none_value)
    print(f"None to String: '{str_from_none}' (Type: {type(str_from_none)})")  # Output: 'None' (Type: <class 'str'>)

def main_none_typecasting():
    """Main function to demonstrate None typecasting."""
    none_typecasting_example()
if __name__ == "__main__":
    main_none_typecasting()

# 10th type is Bytes Typecasting
def bytes_typecasting_example():
    """Example of bytes typecasting in Python."""
    # String to Bytes
    my_string = "Hello, World!"
    bytes_from_string = my_string.encode('utf-8')
    print(f"String to Bytes: {bytes_from_string} (Type: {type(bytes_from_string)})")  # Output: b'Hello, World!' (Type: <class 'bytes'>)

    # List of Integers to Bytes
    my_list = [72, 101, 108, 108, 111]
    bytes_from_list = bytes(my_list)
    print(f"List to Bytes: {bytes_from_list} (Type: {type(bytes_from_list)})")  # Output: b'Hello' (Type: <class 'bytes'>)

def main_bytes_typecasting():
    """Main function to demonstrate bytes typecasting."""
    bytes_typecasting_example()
if __name__ == "__main__":
    main_bytes_typecasting()

# force typecasting
def force_typecasting_example():
    """Example of force typecasting in Python."""
    # Force Integer to Float
    int_value = 10
    float_value = float(int_value)
    print(f"Force Integer to Float: {float_value} (Type: {type(float_value)})")  # Output: 10.0 (Type: <class 'float'>)

    # Force String to Integer
    str_value = "123"
    int_from_str = int(str_value)
    print(f"Force String to Integer: {int_from_str} (Type: {type(int_from_str)})")  # Output: 123 (Type: <class 'int'>)

    # Force String to Float
    str_float = "3.14"
    float_from_str = float(str_float)
    print(f"Force String to Float: {float_from_str} (Type: {type(float_from_str)})")  # Output: 3.14 (Type: <class 'float'>)

def main_force_typecasting():
    """Main function to demonstrate force typecasting."""
    force_typecasting_example()
if __name__ == "__main__":
    main_force_typecasting()

# Typecasting with User Input
def user_input_typecasting_example():
    """Example of typecasting with user input in Python."""
    # Get user input as string
    user_input = input("Enter a number: ")

    # Convert to Integer
    try:
        int_value = int(user_input)
        print(f"Converted to Integer: {int_value} (Type: {type(int_value)})")
    except ValueError:
        print("Invalid input for Integer conversion.")

    # Convert to Float
    try:
        float_value = float(user_input)
        print(f"Converted to Float: {float_value} (Type: {type(float_value)})")
    except ValueError:
        print("Invalid input for Float conversion.")

    # Convert to String (already a string, but demonstrating typecasting)
    str_value = str(user_input)
    print(f"Converted to String: '{str_value}' (Type: {type(str_value)})")  # Output: 'user_input' (Type: <class 'str'>)

def main_user_input_typecasting():
    """Main function to demonstrate typecasting with user input."""
    user_input_typecasting_example()
if __name__ == "__main__":
    main_user_input_typecasting()

