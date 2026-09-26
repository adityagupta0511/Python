# ---------------- Creating Sets ----------------
"""
Definition:
-----------
Creating a Set means creating a collection of unique elements.
A Set can be created using:
1. Curly braces {}
2. The set() constructor
3. A list
4. A tuple
5. A string
6. Other iterables.

Syntax:
-------
set_name = {element1, element2, element3, ...}
set_name = set(iterable)

Examples:
---------
numbers = {10, 20, 30, 40}
fruits = {"Apple", "Banana", "Mango"}
numbers = set([10, 20, 30, 40])

Logic:
------
Step 1: Decide what elements you want to store.
Step 2: Use curly braces {} or the set() function.
Step 3: Add the elements inside the Set.
Step 4: Python stores only unique elements.
Step 5: If duplicate elements are provided, they are automatically removed.

Important Points:
-----------------
1. A Set is created using curly braces {} or set().
2. Sets store only unique elements.
3. Duplicate elements are automatically removed.
4. Sets are unordered.
5. Sets are mutable.
6. Sets are unindexed.
7. An empty Set must be created using set().
8. {} creates an empty dictionary, not an empty Set.
9. The set() function can convert other iterables into a Set.
10. Set elements must be immutable (hashable).
"""


# ---------------- Concept 1: Creating a Set with Numbers ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Display the Set
print(numbers)



# ---------------- Concept 2: Creating a Set with Strings ----------------

# Create a Set containing Strings
fruits = {"Apple", "Banana", "Mango"}

# Display the Set
print(fruits)



# ---------------- Concept 3: Creating a Set with Duplicate Values ----------------

# Create a Set with duplicate values
numbers = {10, 20, 20, 30, 30, 40}

# Display the Set
print(numbers)

# Duplicate values are automatically removed.



# ---------------- Concept 4: Creating a Set with Mixed Data Types ----------------

# Create a Set containing different data types
data = {"Aditya", 21, 95.5, True}

# Display the Set
print(data)



# ---------------- Concept 5: Creating an Empty Set ----------------

# Create an Empty Set using set()
empty_set = set()

# Display the Set
print(empty_set)

# Check the data type
print(type(empty_set))



# ---------------- Concept 6: Creating an Empty Dictionary ----------------

# Curly braces create an Empty Dictionary
empty_dictionary = {}

# Display the Dictionary
print(empty_dictionary)

# Check the data type
print(type(empty_dictionary))



# ---------------- Concept 7: Creating a Set Using set() ----------------

# Create a Set using set()
numbers = set([10, 20, 30, 40, 50])

# Display the Set
print(numbers)



# ---------------- Concept 8: Creating a Set from a List ----------------

# Create a List
numbers_list = [10, 20, 30, 20, 40, 10]

# Convert List into Set
numbers_set = set(numbers_list)

# Display the Set
print(numbers_set)

# Duplicate values from the List are removed.



# ---------------- Concept 9: Creating a Set from a Tuple ----------------

# Create a Tuple
numbers_tuple = (10, 20, 30, 20, 40, 10)

# Convert Tuple into Set
numbers_set = set(numbers_tuple)

# Display the Set
print(numbers_set)



# ---------------- Concept 10: Creating a Set from a String ----------------

# Create a String
text = "Python"

# Convert String into Set
characters = set(text)

# Display the Set
print(characters)

# Each unique character becomes an element of the Set.



# ---------------- Concept 11: Creating a Set from a String with Duplicate Characters ----------------

# Create a String containing duplicate characters
text = "banana"

# Convert String into Set
characters = set(text)

# Display unique characters
print(characters)

# Duplicate characters are automatically removed.



# ---------------- Concept 12: Creating a Set from range() ----------------

# Create a Set from range()
numbers = set(range(1, 6))

# Display the Set
print(numbers)

# Output:
# {1, 2, 3, 4, 5}



# ---------------- Concept 13: Creating a Set with Boolean Values ----------------

# Create a Set with Boolean values
values = {True, False}

# Display the Set
print(values)



# ---------------- Concept 14: Creating a Set with Numbers and Boolean Values ----------------

# Create a Set
values = {1, True, 2, False}

# Display the Set
print(values)

# True is equal to 1.
# False is equal to 0.
# Therefore, 1 and True are treated as the same Set element.



# ---------------- Concept 15: Checking the Type of a Set ----------------

# Create a Set
numbers = {10, 20, 30}

# Check the data type
print(type(numbers))

# Output:
# <class 'set'>



# ---------------- Concept 16: Checking the Number of Elements ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Find the number of elements
print(len(numbers))

# Output:
# 5



# ---------------- Concept 17: Creating a Set from a List with Duplicates ----------------

# Create a List with duplicate values
numbers_list = [10, 20, 20, 30, 30, 40, 40]

# Convert List into Set
numbers_set = set(numbers_list)

# Display the Set
print(numbers_set)



# ---------------- Concept 18: Creating a Set from a Tuple with Duplicates ----------------

# Create a Tuple with duplicate values
numbers_tuple = (10, 20, 20, 30, 30, 40)

# Convert Tuple into Set
numbers_set = set(numbers_tuple)

# Display the Set
print(numbers_set)