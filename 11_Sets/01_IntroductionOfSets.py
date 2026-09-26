# ---------------- Python Sets ----------------
"""
Definition:
-----------
A Set is an unordered collection of unique elements.

Sets are useful when you want to:
1. Store unique values.
2. Remove duplicate values.
3. Perform mathematical set operations.

Syntax:
-------
set_name = {element1, element2, element3, ...}

set_name = set(iterable)

Examples:
---------
numbers = {10, 20, 30, 40}

numbers = set([10, 20, 30, 40])

Logic:
------
Step 1: Create a set using curly braces {} or set().
Step 2: Add the elements inside the set.
Step 3: Python automatically removes duplicate elements.
Step 4: The elements are stored as unique values.
Step 5: Set operations can be performed on the collection.

Example:
--------
numbers = {10, 20, 20, 30, 30, 40}

print(numbers)

Output:
{10, 20, 30, 40}

Logic:
------
20 and 30 appear more than once, but a set stores each value only once.

Important Points:
-----------------
1. Sets are unordered.
2. Sets do not allow duplicate values.
3. Sets are mutable (elements can be added or removed).
4. Sets are unindexed.
5. Sets can contain different data types.
6. Sets are created using curly braces {} or set().
7. An empty set is created using set(), not {}.
8. Sets support mathematical operations such as union, intersection, difference, and symmetric difference.
9. Set elements must be immutable (hashable).
10. A set can contain numbers, strings, and other immutable data types.
11. A set cannot contain a list, dictionary, or another set as an element.

Examples:
---------
# Set of numbers
numbers = {10, 20, 30, 40}

# Set of strings
languages = {"Python", "Java", "C++"}

# Set with duplicate values
numbers = {10, 20, 20, 30, 30}
# Result: {10, 20, 30}

# Mixed data types
data = {10, "Python", 3.14, True}

# Empty set
empty_set = set()
"""

# ---------------- Concept 1: Set with Numbers ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Display the Set
print(numbers)

# Check the data type
print(type(numbers))



# ---------------- Concept 2: Set with Strings ----------------

# Create a Set containing Strings
fruits = {"Apple", "Banana", "Mango"}

# Display the Set
print(fruits)



# ---------------- Concept 3: Duplicate Values ----------------

# Create a Set with duplicate values
numbers = {10, 20, 10, 30, 20, 40}

# Duplicate values are automatically removed
print(numbers)



# ---------------- Concept 4: Duplicate Strings ----------------

# Create a Set with duplicate Strings
fruits = {"Apple", "Banana", "Apple", "Mango", "Banana"}

# Display unique values
print(fruits)



# ---------------- Concept 5: Unordered Collection ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# The display order is not guaranteed
print(numbers)



# ---------------- Concept 6: Mixed Data Types ----------------

# Create a Set containing different data types
data = {"Aditya", 21, 95.5, True}

# Display the Set
print(data)



# ---------------- Concept 7: Creating an Empty Set ----------------

# Curly braces create an Empty Dictionary, NOT an Empty Set
empty_dictionary = {}

# Check the data type
print(type(empty_dictionary))



# ---------------- Concept 8: Correct Way to Create an Empty Set ----------------

# Use set() to create an Empty Set
empty_set = set()

# Display the Set
print(empty_set)

# Check the data type
print(type(empty_set))



# ---------------- Concept 9: Create Set from a List ----------------

# Create a List with duplicate values
numbers_list = [10, 20, 30, 10, 20, 40]

# Convert List into a Set
numbers_set = set(numbers_list)

# Display the Set
print(numbers_set)



# ---------------- Concept 10: Create Set from a Tuple ----------------

# Create a Tuple
numbers_tuple = (10, 20, 30, 10, 20)

# Convert Tuple into a Set
numbers_set = set(numbers_tuple)

# Display the Set
print(numbers_set)



# ---------------- Concept 11: Create Set from a String ----------------

# Create a String
text = "Python"

# Convert String into a Set
characters = set(text)

# Display unique characters
print(characters)



# ---------------- Concept 12: Cannot Use Indexing ----------------

# Create a Set
fruits = {"Apple", "Banana", "Mango"}

# The following is NOT allowed
# print(fruits[0])

# It causes:
# TypeError: 'set' object is not subscriptable

print(fruits)



# ---------------- Concept 13: Using in ----------------

# Create a Set
fruits = {"Apple", "Banana", "Mango"}

# Check whether Banana exists
print("Banana" in fruits)

# Check whether Orange exists
print("Orange" in fruits)



# ---------------- Concept 14: Using not in ----------------

# Create a Set
fruits = {"Apple", "Banana", "Mango"}

# Check whether Orange does not exist
print("Orange" not in fruits)



# ---------------- Concept 15: Finding Number of Elements ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Find the number of elements
length = len(numbers)

# Display the length
print("Length:", length)




# ---------------- Concept 16: Using for Loop ----------------

# Create a Set
fruits = {"Apple", "Banana", "Mango"}

# Loop through the Set
for fruit in fruits:
    print(fruit)



# ---------------- Concept 17: Sets Can Be Modified ----------------

# Create a Set
numbers = {10, 20, 30}

# Add a new element
numbers.add(40)

# Display updated Set
print(numbers)



# ---------------- Concept 18: Remove an Element ----------------

# Create a Set
numbers = {10, 20, 30}

# Remove an element
numbers.remove(20)

# Display updated Set
print(numbers)



# ---------------- Concept 19: Immutable Elements ----------------

# Sets can contain Integers
numbers = {10, 20, 30}

print(numbers)


# Sets can contain Strings
fruits = {"Apple", "Banana"}

print(fruits)



# ---------------- Concept 20: List Cannot Be a Set Element ----------------

# Lists are mutable, so they cannot be Set elements

# The following causes an error
# data = {10, [20, 30]}

# Error:
# TypeError: unhashable type: 'list'



# ---------------- Concept 21: Tuple Can Be a Set Element ----------------

# Tuples containing immutable values can be Set elements
points = {
    (10, 20),
    (30, 40),
    (50, 60)
}

# Display the Set
print(points)



# ---------------- Concept 22: Remove Duplicate Numbers ----------------

# Create a List with duplicates
numbers = [10, 20, 10, 30, 20, 40, 30]

# Convert List into Set
unique_numbers = set(numbers)

# Display unique values
print(unique_numbers)



# ---------------- Concept 23: Remove Duplicate Names ----------------

# Create a List with duplicate names
names = [
    "Aditya",
    "Rahul",
    "Aditya",
    "Aman",
    "Rahul"
]

# Convert List into Set
unique_names = set(names)

# Display unique names
print(unique_names)



# ---------------- Concept 24: Unique Student Names ----------------

# Store unique student names
students = {
    "Aditya",
    "Rahul",
    "Aman"
}

# Display students
print(students)



# ---------------- Concept 25: Unique Programming Languages ----------------

# Create a List with duplicate languages
languages = [
    "Python",
    "Java",
    "Python",
    "C++",
    "Java"
]

# Convert to Set to remove duplicates
unique_languages = set(languages)

# Display unique languages
print(unique_languages)



# ---------------- Concept 26: Unique Cities ----------------

# Store unique city names
cities = {
    "Lucknow",
    "Delhi",
    "Mumbai",
    "Delhi"
}

# Duplicate Delhi is removed
print(cities)