# What is list
# A list is a collection of items that can be of different types.
# Lists are mutable, meaning you can change their content.
# Lists are defined by enclosing the items in square brackets [].
# Example of a list
my_list = [1, 2, 3, 4, 5]
# Accessing elements in a list
print(my_list[0])  # Output: 1
print(my_list[1])  # Output: 2
# Modifying elements in a list
my_list[0] = 10
print(my_list)  # Output: [10, 2, 3, 4, 5]
# Adding elements to a list
my_list.append(6)
print(my_list)  # Output: [10, 2, 3, 4, 5, 6]
# Removing elements from a list
my_list.remove(2)
print(my_list)  # Output: [10, 3, 4, 5, 6]
# List methods
print(len(my_list))  # Output: 5
# Sorting a list
my_list.sort()
print(my_list)  # Output: [3, 4, 5, 6, 10]
# Reversing a list
my_list.reverse()
print(my_list)  # Output: [10, 6, 5, 4, 3]
# List comprehensions
squared_list = [x**2 for x in my_list]
print(squared_list)  # Output: [100, 36, 25, 16, 9]
# Nested lists
nested_list = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
# Accessing elements in a nested list
print(nested_list[0][1])  # Output: 2
# Iterating through a list
for item in my_list:
    print(item)  # Output: 10, 6, 5, 4, 3 (each on a new line)
# List slicing
print(my_list[1:4])  # Output: [6, 5, 4]
# List concatenation
another_list = [7, 8, 9]
concatenated_list = my_list + another_list
print(concatenated_list)  # Output: [10, 6, 5, 4, 3, 7, 8, 9]
# List membership
print(5 in my_list)  # Output: True
print(20 in my_list)  # Output: False
# List unpacking
a, b, c, *rest = my_list
print(a, b, c)  # Output: 10 6 5
print(rest)  # Output: [4, 3]
# List copying
copied_list = my_list.copy()
print(copied_list)  # Output: [10, 6, 5, 4, 3]
# List clearing
my_list.clear()
print(my_list)  # Output: []
# List comparison
list1 = [1, 2, 3]
list2 = [1, 2, 3]
print(list1 == list2)  # Output: True
# List identity
print(list1 is list2)  # Output: False (different objects in memory)
# List iteration with index
for index, value in enumerate(my_list):
    print(f"Index: {index}, Value: {value}")
# List filtering
filtered_list = [x for x in my_list if x > 4]
print(filtered_list)  # Output: [10, 6, 5]
# List functions
def list_functions_example():
    # Create a list
    my_list = [1, 2, 3, 4, 5]

    # Find the maximum and minimum values
    max_value = max(my_list)
    min_value = min(my_list)
    print(f"Max: {max_value}, Min: {min_value}")  # Output: Max: 5, Min: 1

    # Sum of all elements
    total_sum = sum(my_list)
    print(f"Sum: {total_sum}")  # Output: Sum: 15

    # Check if all elements are greater than a value
    all_greater_than_zero = all(x > 0 for x in my_list)
    print(f"All greater than zero: {all_greater_than_zero}")  # Output: True

    # Check if any element is even
    any_even = any(x % 2 == 0 for x in my_list)
    print(f"Any even: {any_even}")  # Output: True

    # Count occurrences of an element
    count_of_two = my_list.count(2)
    print(f"Count of 2: {count_of_two}")  # Output: Count of 2: 1
list_functions_example()
# List sorting with custom key
def custom_sort_key(x):
    return -x  # Sort in descending order
my_list = [5, 2, 9, 1, 5, 6]
my_list.sort(key=custom_sort_key)
print(my_list)  # Output: [9, 6, 5, 5, 2, 1]
# List sorting with lambda function
my_list = [5, 2, 9, 1, 5, 6]
my_list.sort(key=lambda x: -x)  # Sort in descending order
print(my_list)  # Output: [9, 6, 5, 5, 2, 1]
# List sorting with reverse parameter
my_list = [5, 2, 9, 1, 5, 6]
my_list.sort(reverse=True)  # Sort in descending order
print(my_list)  # Output: [9, 6, 5, 5, 2, 1]
# List sorting with sorted function
my_list = [5, 2, 9, 1, 5, 6]
sorted_list = sorted(my_list, reverse=True)  # Sort in descending order
print(sorted_list)  # Output: [9, 6, 5, 5, 2, 1]
# List sorting with sorted function and custom key
def custom_sort_key(x):
    return -x  # Sort in descending order
my_list = [5, 2, 9, 1, 5, 6]
sorted_list = sorted(my_list, key=custom_sort_key)
print(sorted_list)  # Output: [9, 6, 5, 5, 2, 1]
# List sorting with sorted function and lambda function
my_list = [5, 2, 9, 1, 5, 6]
sorted_list = sorted(my_list, key=lambda x: -x)  # Sort in descending order
print(sorted_list)  # Output: [9, 6, 5, 5, 2, 1]
# List sorting with sorted function and reverse parameter
my_list = [5, 2, 9, 1, 5, 6]
sorted_list = sorted(my_list, reverse=True)  # Sort in descending order
print(sorted_list)  # Output: [9, 6, 5, 5, 2, 1]
# List sorting with sorted function and custom key and reverse parameter
my_list = [5, 2, 9, 1, 5, 6]
sorted_list = sorted(my_list, key=lambda x: -x, reverse=True)  # Sort in descending order
print(sorted_list)  # Output: [9, 6, 5, 5, 2, 1]

#List insert, remove, pop, and clear
def list_operations_example():
    my_list = [1, 2, 3, 4, 5]

    # Insert an element at a specific index
    my_list.insert(2, 10)  # Insert 10 at index 2
    print(my_list)  # Output: [1, 2, 10, 3, 4, 5]

    # Remove an element by value
    my_list.remove(10)  # Remove the first occurrence of 10
    print(my_list)  # Output: [1, 2, 3, 4, 5]

    # Pop an element from a specific index
    popped_element = my_list.pop(1)  # Pop the element at index 1
    print(popped_element)  # Output: 2
    print(my_list)  # Output: [1, 3, 4, 5]

    # Clear the list
    my_list.clear()
    print(my_list)  # Output: []

list_operations_example()

# List string operations
def list_string_operations_example():
    my_list = ["apple", "banana", "cherry"]

    # Join the list into a single string
    joined_string = ", ".join(my_list)
    print(joined_string)  # Output: apple, banana, cherry

    # Split a string into a list
    split_string = joined_string.split(", ")
    print(split_string)  # Output: ['apple', 'banana', 'cherry']

    # Check if a substring exists in any of the list elements
    contains_banana = any("banana" in fruit for fruit in my_list)
    print(contains_banana)  # Output: True

    # Convert all elements to uppercase
    uppercase_list = [fruit.upper() for fruit in my_list]
    print(uppercase_list)  # Output: ['APPLE', 'BANANA', 'CHERRY']
    # Convert all elements to lowercase
    lowercase_list = [fruit.lower() for fruit in my_list]
    print(lowercase_list)  # Output: ['apple', 'banana', 'cherry']
    # Count occurrences of a substring in the list
    count_banana = sum(fruit.count("banana") for fruit in my_list)
    print(count_banana)  # Output: 1
list_string_operations_example()

# List in & not in operations
def list_in_not_in_example():
    my_list = [1, 2, 3, 4, 5]

    # Check if an element is in the list
    print(3 in my_list)  # Output: True
    print(6 in my_list)  # Output: False

    # Check if an element is not in the list
    print(3 not in my_list)  # Output: False
    print(6 not in my_list)  # Output: True
list_in_not_in_example()
# List index and count methods
def list_index_count_example():
    my_list = [1, 2, 3, 4, 5, 2]

    # Find the index of the first occurrence of an element
    index_of_two = my_list.index(2)
    print(index_of_two)  # Output: 1

    # Count the occurrences of an element
    count_of_two = my_list.count(2)
    print(count_of_two)  # Output: 2

    # Attempt to find the index of an element not in the list
    try:
        index_of_six = my_list.index(6)
    except ValueError:
        print("6 is not in the list")  # Output: 6 is not in the list
list_index_count_example()

# what is tuple
# A tuple is a collection of items that can be of different types.
# Tuples are immutable, meaning you cannot change their content after creation.
# Tuples are defined by enclosing the items in parentheses ().
# Example of a tuple
my_tuple = (1, 2, 3, 4, 5)
# Accessing elements in a tuple
print(my_tuple[0])  # Output: 1
print(my_tuple[1])  # Output: 2
# Modifying elements in a tuple (not allowed, will raise an error)
try:
    my_tuple[0] = 10
except TypeError as e:
    print(f"Error: {e}")
# Output: Error: 'tuple' object does not support item assignment
# Adding elements to a tuple (not allowed, will raise an error)
try:
    my_tuple.append(6)
except AttributeError as e:
    print(f"Error: {e}")
# Output: Error: 'tuple' object has no attribute 'append'
# Removing elements from a tuple (not allowed, will raise an error)
try:
    my_tuple.remove(2)
except AttributeError as e:
    print(f"Error: {e}")
# Output: Error: 'tuple' object has no attribute 'remove'
# Tuple methods
print(len(my_tuple))  # Output: 5
# Tuple unpacking
a, b, c, d, e = my_tuple
print(a, b, c, d, e)  # Output: 1 2 3 4 5
# Tuple concatenation
another_tuple = (6, 7, 8)
concatenated_tuple = my_tuple + another_tuple
print(concatenated_tuple)  # Output: (1, 2, 3, 4, 5, 6, 7, 8)
# Tuple membership
print(3 in my_tuple)  # Output: True
print(10 in my_tuple)  # Output: False
# Tuple iteration
for item in my_tuple:
    print(item)  # Output: 1, 2, 3, 4, 5 (each on a new line)
# Tuple slicing
print(my_tuple[1:4])  # Output: (2, 3, 4)
# Tuple comparison
tuple1 = (1, 2, 3)
tuple2 = (1, 2, 3)
print(tuple1 == tuple2)  # Output: True
# Tuple identity
print(tuple1 is tuple2)  # Output: False (different objects in memory)
# Tuple iteration with index
for index, value in enumerate(my_tuple):
    print(f"Index: {index}, Value: {value}")
# Tuple functions
def tuple_functions_example():
    # Create a tuple
    my_tuple = (1, 2, 3, 4, 5)

    # Find the maximum and minimum values
    max_value = max(my_tuple)
    min_value = min(my_tuple)
    print(f"Max: {max_value}, Min: {min_value}")  # Output: Max: 5, Min: 1

    # Sum of all elements
    total_sum = sum(my_tuple)
    print(f"Sum: {total_sum}")  # Output: Sum: 15

    # Check if all elements are greater than a value
    all_greater_than_zero = all(x > 0 for x in my_tuple)
    print(f"All greater than zero: {all_greater_than_zero}")  # Output: True

    # Check if any element is even
    any_even = any(x % 2 == 0 for x in my_tuple)
    print(f"Any even: {any_even}")  # Output: True
tuple_functions_example()
# Tuple packing and unpacking
def tuple_packing_unpacking_example():
    # Packing a tuple
    packed_tuple = (1, 2, 3)
    print(f"Packed Tuple: {packed_tuple}")  # Output: Packed Tuple: (1, 2, 3)

    # Unpacking a tuple
    a, b, c = packed_tuple
    print(f"Unpacked Values: {a}, {b}, {c}")  # Output: Unpacked Values: 1, 2, 3
tuple_packing_unpacking_example()
# Tuple with single element
def single_element_tuple_example():
    # Creating a tuple with a single element
    single_element_tuple = (42,)  # Note the comma
    print(single_element_tuple)  # Output: (42,)

    # Accessing the single element
    print(single_element_tuple[0])  # Output: 42

    # Attempting to create a tuple without a comma (not a tuple)
    not_a_tuple = (42)
    print(type(not_a_tuple))  # Output: <class 'int'>
single_element_tuple_example()
# Tuple with mixed data types
def mixed_data_types_tuple_example():
    # Creating a tuple with mixed data types
    mixed_tuple = (1, "hello", 3.14, True)
    print(mixed_tuple)  # Output: (1, 'hello', 3.14, True)

    # Accessing elements in the mixed tuple
    print(mixed_tuple[0])  # Output: 1
    print(mixed_tuple[1])  # Output: hello
    print(mixed_tuple[2])  # Output: 3.14
    print(mixed_tuple[3])  # Output: True
mixed_data_types_tuple_example()
# Tuple with nested tuples
def nested_tuples_example():
    # Creating a tuple with nested tuples
    nested_tuple = (1, (2, 3), (4, 5, 6))
    print(nested_tuple)  # Output: (1, (2, 3), (4, 5, 6))

    # Accessing elements in the nested tuple
    print(nested_tuple[0])  # Output: 1
    print(nested_tuple[1])  # Output: (2, 3)
    print(nested_tuple[1][0])  # Output: 2
    print(nested_tuple[2][1])  # Output: 5
nested_tuples_example()
# Tuple with slicing
def tuple_slicing_example():
    # Creating a tuple
    my_tuple = (1, 2, 3, 4, 5)

    # Slicing the tuple
    sliced_tuple = my_tuple[1:4]
    print(sliced_tuple)  # Output: (2, 3, 4)

    # Slicing with step
    stepped_tuple = my_tuple[::2]
    print(stepped_tuple)  # Output: (1, 3, 5)
tuple_slicing_example()
# Tuple with methods
def tuple_methods_example():
    # Creating a tuple
    my_tuple = (1, 2, 3, 4, 5, 2)

    # Finding the index of the first occurrence of an element
    index_of_two = my_tuple.index(2)
    print(index_of_two)  # Output: 1

    # Counting the occurrences of an element
    count_of_two = my_tuple.count(2)
    print(count_of_two)  # Output: 2

    # Attempting to find the index of an element not in the tuple
    try:
        index_of_six = my_tuple.index(6)
    except ValueError:
        print("6 is not in the tuple")  # Output: 6 is not in the tuple
tuple_methods_example()
# Tuple with immutability
def tuple_immutability_example():
    # Creating a tuple
    my_tuple = (1, 2, 3)

    # Attempting to modify an element (will raise an error)
    try:
        my_tuple[0] = 10
    except TypeError as e:
        print(f"Error: {e}")  # Output: Error: 'tuple' object does not support item assignment

    # Attempting to add an element (will raise an error)
    try:
        my_tuple.append(4)
    except AttributeError as e:
        print(f"Error: {e}")  # Output: Error: 'tuple' object has no attribute 'append'
tuple_immutability_example()
# Tuple with iteration
def tuple_iteration_example():
    # Creating a tuple
    my_tuple = (1, 2, 3, 4, 5)

    # Iterating through the tuple
    for item in my_tuple:
        print(item)  # Output: 1, 2, 3, 4, 5 (each on a new line)

    # Iterating with index
    for index, value in enumerate(my_tuple):
        print(f"Index: {index}, Value: {value}")
tuple_iteration_example()
# Tuple with functions
def tuple_functions_example():
    # Creating a tuple
    my_tuple = (1, 2, 3, 4, 5)

    # Finding the maximum and minimum values
    max_value = max(my_tuple)
    min_value = min(my_tuple)
    print(f"Max: {max_value}, Min: {min_value}")  # Output: Max: 5, Min: 1

    # Sum of all elements
    total_sum = sum(my_tuple)
    print(f"Sum: {total_sum}")  # Output: Sum: 15

    # Check if all elements are greater than a value
    all_greater_than_zero = all(x > 0 for x in my_tuple)
    print(f"All greater than zero: {all_greater_than_zero}")  # Output: True

    # Check if any element is even
    any_even = any(x % 2 == 0 for x in my_tuple)
    print(f"Any even: {any_even}")  # Output: True
tuple_functions_example()
# Tuple with sorting
def tuple_sorting_example():
    # Creating a tuple
    my_tuple = (5, 2, 9, 1, 5, 6)

    # Sorting the tuple (convert to list first)
    sorted_tuple = tuple(sorted(my_tuple))
    print(sorted_tuple)  # Output: (1, 2, 5, 5, 6, 9)

    # Sorting in reverse order
    sorted_tuple_reverse = tuple(sorted(my_tuple, reverse=True))
    print(sorted_tuple_reverse)  # Output: (9, 6, 5, 5, 2, 1)
tuple_sorting_example()
# Tuple with custom sorting
def tuple_custom_sorting_example():
    # Creating a tuple
    my_tuple = (5, 2, 9, 1, 5, 6)

    # Custom sorting using a lambda function
    sorted_tuple = tuple(sorted(my_tuple, key=lambda x: -x))  # Sort in descending order
    print(sorted_tuple)  # Output: (9, 6, 5, 5, 2, 1)

    # Custom sorting with a custom function
    def custom_sort_key(x):
        return -x  # Sort in descending order
    sorted_tuple_custom = tuple(sorted(my_tuple, key=custom_sort_key))
    print(sorted_tuple_custom)  # Output: (9, 6, 5, 5, 2, 1)
tuple_custom_sorting_example()
# Tuple with sorting and reverse parameter
def tuple_sorting_reverse_example():
    # Creating a tuple
    my_tuple = (5, 2, 9, 1, 5, 6)

    # Sorting in reverse order using the sorted function
    sorted_tuple = tuple(sorted(my_tuple, reverse=True))  # Sort in descending order
    print(sorted_tuple)  # Output: (9, 6, 5, 5, 2, 1)

    # Sorting with a custom key and reverse parameter
    sorted_tuple_custom = tuple(sorted(my_tuple, key=lambda x: -x, reverse=True))  # Sort in descending order
    print(sorted_tuple_custom)  # Output: (9, 6, 5, 5, 2, 1)
tuple_sorting_reverse_example()
# Tuple with sorting and sorted function
def tuple_sorted_function_example():
    # Creating a tuple
    my_tuple = (5, 2, 9, 1, 5, 6)

    # Using the sorted function to sort the tuple
    sorted_tuple = tuple(sorted(my_tuple))  # Sort in ascending order
    print(sorted_tuple)  # Output: (1, 2, 5, 5, 6, 9)

    # Using the sorted function with reverse parameter
    sorted_tuple_reverse = tuple(sorted(my_tuple, reverse=True))  # Sort in descending order
    print(sorted_tuple_reverse)  # Output: (9, 6, 5, 5, 2, 1)
tuple_sorted_function_example()
# Tuple with sorting and custom key
def tuple_sorted_custom_key_example():
    # Creating a tuple
    my_tuple = (5, 2, 9, 1, 5, 6)

    # Using the sorted function with a custom key
    sorted_tuple = tuple(sorted(my_tuple, key=lambda x: -x))  # Sort in descending order
    print(sorted_tuple)  # Output: (9, 6, 5, 5, 2, 1)

    # Using a custom sort key function
    def custom_sort_key(x):
        return -x  # Sort in descending order
    sorted_tuple_custom = tuple(sorted(my_tuple, key=custom_sort_key))
    print(sorted_tuple_custom)  # Output: (9, 6, 5, 5, 2, 1)
tuple_sorted_custom_key_example()
# Tuple with sorting and sorted function with custom key
def tuple_sorted_function_custom_key_example():
    # Creating a tuple
    my_tuple = (5, 2, 9, 1, 5, 6)

    # Using the sorted function with a custom key
    sorted_tuple = tuple(sorted(my_tuple, key=lambda x: -x))  # Sort in descending order
    print(sorted_tuple)  # Output: (9, 6, 5, 5, 2, 1)

    # Using a custom sort key function with the sorted function
    def custom_sort_key(x):
        return -x  # Sort in descending order
    sorted_tuple_custom = tuple(sorted(my_tuple, key=custom_sort_key))
    print(sorted_tuple_custom)  # Output: (9, 6, 5, 5, 2, 1)
tuple_sorted_function_custom_key_example()
# Tuple with sorting and sorted function with reverse parameter
def tuple_sorted_function_reverse_example():
    # Creating a tuple
    my_tuple = (5, 2, 9, 1, 5, 6)

    # Using the sorted function with reverse parameter
    sorted_tuple = tuple(sorted(my_tuple, reverse=True))  # Sort in descending order
    print(sorted_tuple)  # Output: (9, 6, 5, 5, 2, 1)

    # Using the sorted function with a custom key and reverse parameter
    sorted_tuple_custom = tuple(sorted(my_tuple, key=lambda x: -x, reverse=True))  # Sort in descending order
    print(sorted_tuple_custom)  # Output: (9, 6, 5, 5, 2, 1)

tuple_sorted_function_reverse_example()
# Tuple with sorting and sorted function with custom key and reverse parameter
def tuple_sorted_function_custom_key_reverse_example():
    # Creating a tuple
    my_tuple = (5, 2, 9, 1, 5, 6)

    # Using the sorted function with a custom key and reverse parameter
    sorted_tuple = tuple(sorted(my_tuple, key=lambda x: -x, reverse=True))  # Sort in descending order
    print(sorted_tuple)  # Output: (9, 6, 5, 5, 2, 1)

    # Using a custom sort key function with the sorted function and reverse parameter
    def custom_sort_key(x):
        return -x  # Sort in descending order
    sorted_tuple_custom = tuple(sorted(my_tuple, key=custom_sort_key, reverse=True))
    print(sorted_tuple_custom)  # Output: (9, 6, 5, 5, 2, 1)
tuple_sorted_function_custom_key_reverse_example()

# Tuple counting and indexing
def tuple_counting_indexing_example():
    # Creating a tuple
    my_tuple = (1, 2, 3, 4, 5, 2)

    # Counting occurrences of an element
    count_of_two = my_tuple.count(2)
    print(f"Count of 2: {count_of_two}")  # Output: Count of 2: 2

    # Finding the index of the first occurrence of an element
    index_of_two = my_tuple.index(2)
    print(f"Index of first occurrence of 2: {index_of_two}")  # Output: Index of first occurrence of 2: 1

    # Attempting to find the index of an element not in the tuple
    try:
        index_of_six = my_tuple.index(6)
    except ValueError:
        print("6 is not in the tuple")  # Output: 6 is not in the tuple
tuple_counting_indexing_example()

# what is set
# A set is a collection of unique items that can be of different types.
# Sets are mutable, meaning you can change their content.
# Sets are defined by enclosing the items in curly braces {} or using the set() constructor.
# uses of sets include removing duplicates from a list, performing mathematical set operations like union, intersection, and difference, and checking for membership.
# Example of a set
my_set = {1, 2, 3, 4, 5}
# Accessing elements in a set (not ordered, so no indexing)
print(1 in my_set)  # Output: True
print(6 in my_set)  # Output: False
# Modifying elements in a set (not allowed, will raise an error)
try:
    my_set[0] = 10
except TypeError as e:
    print(f"Error: {e}")
# Output: Error: 'set' object does not support item assignment
# Adding elements to a set
my_set.add(6)
print(my_set)  # Output: {1, 2, 3, 4, 5, 6}
# Removing elements from a set
my_set.remove(2)
print(my_set)  # Output: {1, 3, 4, 5, 6}
# Set methods
print(len(my_set))  # Output: 5
# Set union
set1 = {1, 2, 3}
set2 = {3, 4, 5}
union_set = set1.union(set2)
print(union_set)  # Output: {1, 2, 3, 4, 5}
# Set intersection
intersection_set = set1.intersection(set2)
print(intersection_set)  # Output: {3}
# Set difference
difference_set = set1.difference(set2)
print(difference_set)  # Output: {1, 2}
# Set symmetric difference
symmetric_difference_set = set1.symmetric_difference(set2)
print(symmetric_difference_set)  # Output: {1, 2, 4, 5}
# Set membership
print(3 in set1)  # Output: True
print(6 in set1)  # Output: False
# Set iteration
for item in my_set:
    print(item)  # Output: 1, 3, 4, 5, 6 (each on a new line)
# Set comprehension
squared_set = {x**2 for x in my_set}
print(squared_set)  # Output: {1, 9, 16, 25, 36}
# Set copying
copied_set = my_set.copy()
print(copied_set)  # Output: {1, 3, 4, 5, 6}
# Set clearing
my_set.clear()
print(my_set)  # Output: set()
# Set comparison
set1 = {1, 2, 3}
set2 = {1, 2, 3}
print(set1 == set2)  # Output: True
# Set identity
print(set1 is set2)  # Output: False (different objects in memory)
# Set iteration with index
def set_iteration_with_index_example():
    my_set = {1, 2, 3, 4, 5}
    for index, value in enumerate(my_set):
        print(f"Index: {index}, Value: {value}")
set_iteration_with_index_example()
# Set filtering
def set_filtering_example():
    my_set = {1, 2, 3, 4, 5, 6}
    filtered_set = {x for x in my_set if x > 3}
    print(filtered_set)  # Output: {4, 5, 6}
set_filtering_example()
# Set functions
def set_functions_example():
    # Create a set
    my_set = {1, 2, 3, 4, 5}

    # Find the maximum and minimum values
    max_value = max(my_set)
    min_value = min(my_set)
    print(f"Max: {max_value}, Min: {min_value}")  # Output: Max: 5, Min: 1

    # Sum of all elements
    total_sum = sum(my_set)
    print(f"Sum: {total_sum}")  # Output: Sum: 15

    # Check if all elements are greater than a value
    all_greater_than_zero = all(x > 0 for x in my_set)
    print(f"All greater than zero: {all_greater_than_zero}")  # Output: True

    # Check if any element is even
    any_even = any(x % 2 == 0 for x in my_set)
    print(f"Any even: {any_even}")  # Output: True
set_functions_example()
# Set union, intersection, difference, and symmetric difference
def set_operations_example():
    set1 = {1, 2, 3}
    set2 = {3, 4, 5}

    # Union
    union_set = set1.union(set2)
    print(f"Union: {union_set}")  # Output: Union: {1, 2, 3, 4, 5}

    # Intersection
    intersection_set = set1.intersection(set2)
    print(f"Intersection: {intersection_set}")  # Output: Intersection: {3}

    # Difference
    difference_set = set1.difference(set2)
    print(f"Difference: {difference_set}")  # Output: Difference: {1, 2}

    # Symmetric Difference
    symmetric_difference_set = set1.symmetric_difference(set2)
    print(f"Symmetric Difference: {symmetric_difference_set}")  # Output: Symmetric Difference: {1, 2, 4, 5}
set_operations_example()
# Set with custom sorting
def set_custom_sorting_example():
    my_set = {5, 2, 9, 1, 5, 6}

    # Convert to a sorted list
    sorted_list = sorted(my_set, key=lambda x: -x)  # Sort in descending order
    print(sorted_list)  # Output: [9, 6, 5, 2, 1]

    # Convert back to a set
    sorted_set = set(sorted_list)
    print(sorted_set)  # Output: {1, 2, 5, 6, 9}
set_custom_sorting_example()
# Set with sorted function
def set_sorted_function_example():
    my_set = {5, 2, 9, 1, 5, 6}

    # Using the sorted function to sort the set
    sorted_list = sorted(my_set)  # Sort in ascending order
    print(sorted_list)  # Output: [1, 2, 5, 6, 9]

    # Using the sorted function with reverse parameter
    sorted_list_reverse = sorted(my_set, reverse=True)  # Sort in descending order
    print(sorted_list_reverse)  # Output: [9, 6, 5, 2, 1]
    # Convert back to a set
    sorted_set = set(sorted_list_reverse)
    print(sorted_set)  # Output: {1, 2, 5, 6, 9}
set_sorted_function_example()
# Set with custom key and reverse parameter
def set_custom_key_reverse_example():
    my_set = {5, 2, 9, 1, 5, 6}

    # Using the sorted function with a custom key and reverse parameter
    sorted_list = sorted(my_set, key=lambda x: -x, reverse=True)  # Sort in descending order
    print(sorted_list)  # Output: [9, 6, 5, 2, 1]

    # Convert back to a set
    sorted_set = set(sorted_list)
    print(sorted_set)  # Output: {1, 2, 5, 6, 9}
set_custom_key_reverse_example()
# Set with sorted function and custom key
def set_sorted_function_custom_key_example():
    my_set = {5, 2, 9, 1, 5, 6}

    # Using the sorted function with a custom key
    sorted_list = sorted(my_set, key=lambda x: -x)  # Sort in descending order
    print(sorted_list)  # Output: [9, 6, 5, 2, 1]

    # Convert back to a set
    sorted_set = set(sorted_list)
    print(sorted_set)  # Output: {1, 2, 5, 6, 9}
set_sorted_function_custom_key_example()
# Set with sorted function and reverse parameter
def set_sorted_function_reverse_example():
    my_set = {5, 2, 9, 1, 5, 6}

    # Using the sorted function with reverse parameter
    sorted_list = sorted(my_set, reverse=True)  # Sort in descending order
    print(sorted_list)  # Output: [9, 6, 5, 2, 1]

    # Convert back to a set
    sorted_set = set(sorted_list)
    print(sorted_set)  # Output: {1, 2, 5, 6, 9}
set_sorted_function_reverse_example()
# Set with sorted function and custom key and reverse parameter
def set_sorted_function_custom_key_reverse_example():
    my_set = {5, 2, 9, 1, 5, 6}

    # Using the sorted function with a custom key and reverse parameter
    sorted_list = sorted(my_set, key=lambda x: -x, reverse=True)  # Sort in descending order
    print(sorted_list)  # Output: [9, 6, 5, 2, 1]

    # Convert back to a set
    sorted_set = set(sorted_list)
    print(sorted_set)  # Output: {1, 2, 5, 6, 9}
set_sorted_function_custom_key_reverse_example()
# Set operations with union, intersection, difference, and symmetric difference
def set_operations_union_intersection_example():
    set1 = {1, 2, 3}
    set2 = {3, 4, 5}

    # Union
    union_set = set1 | set2
    print(f"Union: {union_set}")  # Output: Union: {1, 2, 3, 4, 5}

    # Intersection
    intersection_set = set1 & set2
    print(f"Intersection: {intersection_set}")  # Output: Intersection: {3}

    # Difference
    difference_set = set1 - set2
    print(f"Difference: {difference_set}")  # Output: Difference: {1, 2}

    # Symmetric Difference
    symmetric_difference_set = set1 ^ set2
    print(f"Symmetric Difference: {symmetric_difference_set}")  # Output: Symmetric Difference: {1, 2, 4, 5}
set_operations_union_intersection_example()
# Set with membership testing
def set_membership_testing_example():
    my_set = {1, 2, 3, 4, 5}

    # Check if an element is in the set
    print(3 in my_set)  # Output: True
    print(6 in my_set)  # Output: False

    # Check if an element is not in the set
    print(3 not in my_set)  # Output: False
    print(6 not in my_set)  # Output: True
set_membership_testing_example()

# Dictionary operations
def dictionary_operations_example():
    # Create a dictionary
    my_dict = {
        "name": "Alice",
        "age": 30,
        "city": "New York"
    }

    # Accessing values by key
    print(my_dict["name"])  # Output: Alice
    print(my_dict.get("age"))  # Output: 30

    # Adding a new key-value pair
    my_dict["job"] = "Engineer"
    print(my_dict)  # Output: {'name': 'Alice', 'age': 30, 'city': 'New York', 'job': 'Engineer'}

    # Updating an existing key-value pair
    my_dict["age"] = 31
    print(my_dict)  # Output: {'name': 'Alice', 'age': 31, 'city': 'New York', 'job': 'Engineer'}

    # Removing a key-value pair
    del my_dict["city"]
    print(my_dict)  # Output: {'name': 'Alice', 'age': 31, 'job': 'Engineer'}

    # Checking if a key exists
    print("name" in my_dict)  # Output: True
    print("city" in my_dict)  # Output: False

    # Iterating through keys and values
    for key, value in my_dict.items():
        print(f"{key}: {value}")
    # Output:
    # name: Alice
    # age: 31
    # job: Engineer
    # Getting all keys and values
    keys = my_dict.keys()
    values = my_dict.values()
    print(keys)  # Output: dict_keys(['name', 'age', 'job'])
    print(values)  # Output: dict_values(['Alice', 31, 'Engineer'])
    # Copying a dictionary
    copied_dict = my_dict.copy()
    print(copied_dict)  # Output: {'name': 'Alice', 'age': 31, 'job': 'Engineer'}
    # Clearing a dictionary
    my_dict.clear()
    print(my_dict)  # Output: {}
dictionary_operations_example()
# Dictionary with nested structures
def dictionary_nested_example():
    # Create a nested dictionary
    nested_dict = {
        "person1": {
            "name": "Alice",
            "age": 30,
            "city": "New York"
        },
        "person2": {
            "name": "Bob",
            "age": 25,
            "city": "Los Angeles"
        }
    }

    # Accessing nested values
    print(nested_dict["person1"]["name"])  # Output: Alice
    print(nested_dict["person2"]["age"])   # Output: 25

    # Adding a new nested dictionary
    nested_dict["person3"] = {
        "name": "Charlie",
        "age": 35,
        "city": "Chicago"
    }
    print(nested_dict)  # Output: {'person1': {'name': 'Alice', 'age': 30, 'city': 'New York'}, 'person2': {'name': 'Bob', 'age': 25, 'city': 'Los Angeles'}, 'person3': {'name': 'Charlie', 'age': 35, 'city': 'Chicago'}}
    # Updating a nested value
    nested_dict["person1"]["age"] = 31
    print(nested_dict["person1"])  # Output: {'name': 'Alice', 'age': 31, 'city': 'New York'}
    # Removing a nested dictionary
    del nested_dict["person2"]
    print(nested_dict)  # Output: {'person1': {'name': 'Alice', 'age': 31, 'city': 'New York'}, 'person3': {'name': 'Charlie', 'age': 35, 'city': 'Chicago'}}
    # Iterating through nested dictionaries
    for person, details in nested_dict.items():
        print(f"{person}: {details}")
    # Output:
    # person1: {'name': 'Alice', 'age': 31, 'city': 'New York'}
    # person3: {'name': 'Charlie', 'age': 35, 'city': 'Chicago'}
    # Getting all keys and values from nested dictionaries
    for person, details in nested_dict.items():
        print(f"Keys for {person}: {details.keys()}")
        print(f"Values for {person}: {details.values()}")
        # Output:
        # Keys for person1: dict_keys(['name', 'age', 'city'])
        # Values for person1: dict_values(['Alice', 31, 'New York'])
        # Keys for person3: dict_keys(['name', 'age', 'city'])
        # Values for person3: dict_values(['Charlie', 35, 'Chicago'])
    # Copying a nested dictionary
    copied_nested_dict = nested_dict.copy()
    print(copied_nested_dict)  # Output: {'person1': {'name': 'Alice', 'age': 31, 'city': 'New York'}, 'person3': {'name': 'Charlie', 'age': 35, 'city': 'Chicago'}}
    # Clearing a nested dictionary
    nested_dict.clear()
    print(nested_dict)  # Output: {}
dictionary_nested_example()
# Dictionary with list values
def dictionary_list_values_example():
    # Create a dictionary with list values
    my_dict = {
        "fruits": ["apple", "banana", "cherry"],
        "vegetables": ["carrot", "broccoli"]
    }

    # Accessing list values
    print(my_dict["fruits"])  # Output: ['apple', 'banana', 'cherry']
    print(my_dict["vegetables"])  # Output: ['carrot', 'broccoli']

    # Adding an item to a list in the dictionary
    my_dict["fruits"].append("orange")
    print(my_dict["fruits"])  # Output: ['apple', 'banana', 'cherry', 'orange']

    # Removing an item from a list in the dictionary
    my_dict["vegetables"].remove("carrot")
    print(my_dict["vegetables"])  # Output: ['broccoli']

    # Iterating through the dictionary
    for category, items in my_dict.items():
        print(f"{category}: {items}")
        # Output:
        # fruits: ['apple', 'banana', 'cherry', 'orange']
        # vegetables: ['broccoli']
    # Getting all keys and values
    keys = my_dict.keys()
    values = my_dict.values()
    print(keys)  # Output: dict_keys(['fruits', 'vegetables'])
    print(values)  # Output: dict_values([['apple', 'banana', 'cherry', 'orange'], ['broccoli']])
    # Copying the dictionary
    copied_dict = my_dict.copy()
    print(copied_dict)  # Output: {'fruits': ['apple', 'banana', 'cherry', 'orange'], 'vegetables': ['broccoli']}
    # Clearing the dictionary
    my_dict.clear()
    print(my_dict)  # Output: {}
dictionary_list_values_example()
# Dictionary with mixed data types
def dictionary_mixed_data_types_example():
    # Create a dictionary with mixed data types
    my_dict = {
        "name": "Alice",
        "age": 30,
        "is_student": False,
        "grades": [85, 90, 95],
        "address": {
            "city": "New York",
            "zip_code": "10001"
        }
    }

    # Accessing mixed data types
    print(my_dict["name"])  # Output: Alice
    print(my_dict["age"])  # Output: 30
    print(my_dict["is_student"])  # Output: False
    print(my_dict["grades"])  # Output: [85, 90, 95]
    print(my_dict["address"]["city"])  # Output: New York

    # Adding a new key-value pair
    my_dict["hobbies"] = ["reading", "traveling"]
    print(my_dict)  # Output: {'name': 'Alice', 'age': 30, 'is_student': False, 'grades': [85, 90, 95], 'address': {'city': 'New York', 'zip_code': '10001'}, 'hobbies': ['reading', 'traveling']}

    # Updating an existing value
    my_dict["age"] = 31
    print(my_dict["age"])  # Output: 31

    # Removing a key-value pair
    del my_dict["is_student"]
    print(my_dict)  # Output: {'name': 'Alice', 'age': 31, 'grades': [85, 90, 95], 'address': {'city': 'New York', 'zip_code': '10001'}, 'hobbies': ['reading', 'traveling']}

    # Iterating through the dictionary
    for key, value in my_dict.items():
        print(f"{key}: {value}")
        # Output:
        # name: Alice
        # age: 31
        # grades: [85, 90, 95]
        # address: {'city': 'New York', 'zip_code': '10001'}
        # hobbies: ['reading', 'traveling']

    # Getting all keys and values
    keys = my_dict.keys()
    values = my_dict.values()
    print(keys)  # Output: dict_keys(['name', 'age', 'grades','address', 'hobbies'])
    print(values)  # Output: dict_values(['Alice', 31, [85, 90, 95], {'city': 'New York', 'zip_code': '10001'}, ['reading', 'traveling']])
    # Copying the dictionary
    copied_dict = my_dict.copy()
    print(copied_dict)  # Output: {'name': 'Alice', 'age': 31, 'grades': [85, 90, 95], 'address': {'city': 'New York', 'zip_code': '10001'}, 'hobbies': ['reading', 'traveling']}
    # Clearing the dictionary
    my_dict.clear()
    print(my_dict)  # Output: {}
dictionary_mixed_data_types_example()
# Dictionary with functions
def dictionary_functions_example():
    # Create a dictionary
    my_dict = {
        "name": "Alice",
        "age": 30,
        "city": "New York"
    }

    # Finding the maximum and minimum keys (based on string comparison)
    max_key = max(my_dict.keys())
    min_key = min(my_dict.keys())
    print(f"Max Key: {max_key}, Min Key: {min_key}")  # Output: Max Key: name, Min Key: age

    # Getting the sum of all values (if they are numeric)
    total_age = sum(value for value in my_dict.values() if isinstance(value, int))
    print(f"Total Age: {total_age}")  # Output: Total Age: 30

    # Check if all values are non-empty
    all_non_empty = all(value for value in my_dict.values())
    print(f"All non-empty: {all_non_empty}")  # Output: True

    # Check if any value is a specific type (e.g., string)
    any_string = any(isinstance(value, str) for value in my_dict.values())
    print(f"Any string: {any_string}")  # Output: True
dictionary_functions_example()
# Functions: Add, Remove & Change Items
def dictionary_add_remove_change_example():
    # Create a dictionary
    my_dict = {
        "name": "Alice",
        "age": 30,
        "city": "New York"
    }

    # Adding a new key-value pair
    my_dict["job"] = "Engineer"
    print(my_dict)  # Output: {'name': 'Alice', 'age': 30, 'city': 'New York', 'job': 'Engineer'}

    # Changing an existing value
    my_dict["age"] = 31
    print(my_dict)  # Output: {'name': 'Alice', 'age': 31, 'city': 'New York', 'job': 'Engineer'}

    # Removing a key-value pair
    del my_dict["city"]
    print(my_dict)  # Output: {'name': 'Alice', 'age': 31, 'job': 'Engineer'}
    # Attempting to remove a key that does not exist (will raise KeyError)
    try:
        del my_dict["country"]
    except KeyError as e:
        print(f"Error: {e}")  # Output: Error: 'country'
    # Checking if a key exists before removing
    if "job" in my_dict:
        del my_dict["job"]
    print(my_dict)  # Output: {'name': 'Alice', 'age': 31}
dictionary_add_remove_change_example()
# Functions: Accessing Items
def dictionary_accessing_items_example():
    # Create a dictionary
    my_dict = {
        "name": "Alice",
        "age": 30,
        "city": "New York"
    }

    # Accessing values by key
    print(my_dict["name"])  # Output: Alice
    print(my_dict.get("age"))  # Output: 30

    # Attempting to access a key that does not exist (will raise KeyError)
    try:
        print(my_dict["country"])
    except KeyError as e:
        print(f"Error: {e}")  # Output: Error: 'country'

    # Using the get method with a default value
    print(my_dict.get("country", "Not Found"))  # Output: Not Found
    # Accessing all keys and values
    keys = my_dict.keys()
    values = my_dict.values()
    print(keys)  # Output: dict_keys(['name', 'age', 'city'])
    print(values)  # Output: dict_values(['Alice', 30, 'New York'])
    # Iterating through keys and values
    for key, value in my_dict.items():
        print(f"{key}: {value}")
        # Output:
        # name: Alice
        # age: 30
        # city: New York
    # Accessing a nested dictionary
    nested_dict = {
        "person": {
            "name": "Bob",
            "age": 25
        }
    }
    print(nested_dict["person"]["name"])  # Output: Bob
    print(nested_dict.get("person", {}).get("age", "Not Found"))  # Output: 25
    # Attempting to access a nested key that does not exist
    try:
        print(nested_dict["person"]["country"])
    except KeyError as e:
        print(f"Error: {e}")  # Output: Error: 'country'
    # Accessing a key that does not exist in a nested dictionary
    print(nested_dict.get("person", {}).get("country", "Not Found"))  # Output: Not Found
dictionary_accessing_items_example()
# accessing items with iteration
def dictionary_iteration_example():
    # Create a dictionary
    my_dict = {
        "name": "Alice",
        "age": 30,
        "city": "New York"
    }

    # Iterating through keys
    for key in my_dict:
        print(f"Key: {key}, Value: {my_dict[key]}")
        # Output:
        # Key: name, Value: Alice
        # Key: age, Value: 30
        # Key: city, Value: New York

    # Iterating through items (key-value pairs)
    for key, value in my_dict.items():
        print(f"{key}: {value}")
        # Output:
        # name: Alice
        # age: 30
        # city: New York

    # Iterating through values
    for value in my_dict.values():
        print(f"Value: {value}")
        # Output:
        # Value: Alice
        # Value: 30
        # Value: New York
    # Iterating through keys
    for key in my_dict.keys():
        print(f"Key: {key}")
        # Output:
        # Key: name
        # Key: age
        # Key: city
    # Using a for loop with enumerate to get index and value
    for index, (key, value) in enumerate(my_dict.items()):
        print(f"Index: {index}, Key: {key}, Value: {value}")
        # Output:
        # Index: 0, Key: name, Value: Alice
        # Index: 1, Key: age, Value: 30
        # Index: 2, Key: city, Value: New York
dictionary_iteration_example()



