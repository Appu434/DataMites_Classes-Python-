# What is list
# A list is a collection of items that can be of different types.
# Lists are mutable, meaning you can change their content.
# Lists are ordered, meaning the items have a defined order, and that order will not change.
# Lists are defined by enclosing the items in square brackets [].
# Simple Example of a list
my_list = [1, 2, 3, 4, 5]
print(my_list)

# Simple Example of list indexing and slicing with explanation
# Indexing: Accessing elements by their position in the list
print(my_list[0])  # Accessing the first element (index 0)
print(my_list[1])  # Accessing the second element (index 1)
print(my_list[-1]) # Accessing the last element (negative index)
# Slicing: Accessing a range of elements
print(my_list[1:4])  # Accessing elements from index 1 to index 3 (4 is not included)
print(my_list[:3])   # Accessing the first three elements
print(my_list[2:])   # Accessing elements from index 2 to the end
print(my_list[-3:])  # Accessing the last three elements

# Simple Example of list Add, Remove and Change items with explanation
# Adding an item to the end of the list
my_list.append(6)
print(my_list)  # Output: [1, 2, 3, 4, 5, 6]
# Inserting an item at a specific position
my_list.insert(2, 2.5)  # Insert 2.5 at index 2
print(my_list)  # Output: [1, 2, 2.5, 3, 4, 5, 6]
# Removing an item by value
my_list.remove(2.5)  # Remove the first occurrence of 2.5
print(my_list)  # Output: [1, 2, 3, 4, 5, 6]
# Removing an item by index
del my_list[1]  # Remove the item at index 1
print(my_list)  # Output: [1, 3, 4, 5, 6]
# Changing an item at a specific index
my_list[0] = 10  # Change the first item to 10
print(my_list)  # Output: [10, 3, 4, 5, 6]

# Simple Example of list by concatenation with explanation
# Concatenating two lists
list1 = [1, 2, 3]
list2 = [4, 5, 6]
concatenated_list = list1 + list2
print(concatenated_list)  # Output: [1, 2, 3, 4, 5, 6]
# Concatenating a list with itself
repeated_list = list1 * 2
print(repeated_list)  # Output: [1, 2, 3, 1, 2, 3]

# Simple Example of list membership with explanation
# Membership: Checking if an item is in the list
print(1 in my_list)  # Output: True (1 is in the list)
print(7 in my_list)  # Output: False (7 is not in the list
# Membership: Checking if an item is not in the list
print(1 not in my_list)  # Output: False (1 is in the list)
print(7 not in my_list)  # Output: True (7 is not in the list)
# Membership: Checking if a string is in the list
string_list = ['apple', 'banana', 'cherry']
print('apple' in string_list)  # Output: True (apple is in the list)
print('orange' in string_list)  # Output: False (orange is not in the list)

# Simple Example of list Reverse & Sort with explanation
# Reversing a list
my_list.reverse()
print(my_list)  # Output: [6, 5, 4, 3, 10]
# Sorting a list
my_list.sort()  # Sorts the list in ascending order
print(my_list)  # Output: [3, 4, 5, 6, 10]
# Sorting a list in descending order
my_list.sort(reverse=True)  # Sorts the list in descending order
print(my_list)  # Output: [10, 6, 5, 4, 3]
# Sorting a list of strings
string_list = ['banana', 'apple', 'cherry']
string_list.sort()  # Sorts the list in ascending order
print(string_list)  # Output: ['apple', 'banana', 'cherry']
# Sorting a list of strings in descending order
string_list.sort(reverse=True)  # Sorts the list in descending order
print(string_list)  # Output: ['cherry', 'banana', 'apple']

