# ---------------- Python - Dictionary Comprehension ----------------
"""
Definition:
-----------
Dictionary Comprehension is a short and efficient way to create a Dictionary
using a single expression.
It allows us to create key-value pairs using a for loop and an optional condition.

Syntax:
-------
dictionary = {key: value for item in iterable}
dictionary = {key: value for item in iterable if condition}

Examples:
---------
squares = {x: x * x for x in range(1, 6)}
even_numbers = {x: x for x in range(1, 11) if x % 2 == 0}

Logic:
------
Step 1: Choose the key expression.
Step 2: Choose the value expression.
Step 3: Iterate through an iterable using for.
Step 4: Optionally apply a condition using if.
Step 5: Python creates the Dictionary with the resulting key-value pairs.

Important Points:
-----------------
1. Dictionary Comprehension creates Dictionaries in a concise way.
2. It uses curly braces {}.
3. It must contain a key and a value separated by a colon (:).
4. A for loop is used inside the comprehension.
5. An if condition can be added when filtering is required.
6. Dictionary Comprehension is often shorter than a normal for loop.
7. It is useful for transforming and filtering data.
8. Dictionary Comprehension can be used with lists, ranges, strings, and other iterables.
"""


# ---------------- Concept 1: Basic Dictionary Comprehension ----------------

# Create a Dictionary containing numbers and their squares
squares = {x: x * x for x in range(1, 6)}

# Display the Dictionary
print(squares)



# ---------------- Concept 2: Dictionary Comprehension from a Range ----------------

# Create a Dictionary of numbers and their cubes
cubes = {x: x ** 3 for x in range(1, 6)}

# Display the Dictionary
print(cubes)



# ---------------- Concept 3: Dictionary Comprehension with a Condition ----------------

# Create a Dictionary containing only even numbers
even_numbers = {x: x for x in range(1, 11) if x % 2 == 0}

# Display the Dictionary
print(even_numbers)



# ---------------- Concept 4: Creating Key-Value Pairs from a List ----------------

# Create a list of numbers
numbers = [1, 2, 3, 4, 5]

# Create a Dictionary of numbers and their squares
squares = {x: x * x for x in numbers}

# Display the Dictionary
print(squares)



# ---------------- Concept 5: Converting a List into a Dictionary ----------------

# Create a list of names
names = ["Rahul", "Amit", "Priya"]

# Create a Dictionary using index as key
students = {index: name for index, name in enumerate(names)}

# Display the Dictionary
print(students)



# ---------------- Concept 6: Dictionary Comprehension with String ----------------

# Create a string
word = "Python"

# Create a Dictionary containing characters and their lengths
characters = {char: len(char) for char in word}

# Display the Dictionary
print(characters)



# ---------------- Concept 7: Applying an Expression to Values ----------------

# Create a Dictionary
numbers = {
    "a": 10,
    "b": 20,
    "c": 30
}

# Create a new Dictionary with doubled values
doubled = {key: value * 2 for key, value in numbers.items()}

# Display the Dictionary
print(doubled)



# ---------------- Concept 8: Filtering an Existing Dictionary ----------------

# Create a Dictionary
marks = {
    "Rahul": 85,
    "Amit": 65,
    "Priya": 90,
    "Neha": 55
}

# Create a Dictionary containing students who scored 70 or more
passed = {name: mark for name, mark in marks.items() if mark >= 70}

# Display the Dictionary
print(passed)



# ---------------- Concept 9: Swapping Keys and Values ----------------

# Create a Dictionary
student = {
    "Rahul": 20,
    "Amit": 21,
    "Priya": 19
}

# Swap keys and values
swapped = {age: name for name, age in student.items()}

# Display the Dictionary
print(swapped)



# ---------------- Concept 10: Dictionary Comprehension with if-else ----------------

# Create a Dictionary containing numbers and their status
numbers = {x: "Even" if x % 2 == 0 else "Odd" for x in range(1, 6)}

# Display the Dictionary
print(numbers)