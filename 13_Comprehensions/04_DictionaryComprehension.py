# ---------------- Python - Dictionary Comprehension ----------------
"""
Definition:
-----------
Dictionary Comprehension is a concise way to create a Dictionary using
a single expression.
It allows us to create key-value pairs using a for loop and an optional condition.

Syntax:
-------
new_dictionary = {key: value for item in iterable}
new_dictionary = {key: value for item in iterable if condition}
new_dictionary = {key: value_if_true if condition else value_if_false for item in iterable}

Examples:
---------
squares = {x: x * x for x in range(1, 6)}
even_numbers = {x: x for x in range(1, 11) if x % 2 == 0}
result = {x: "Even" if x % 2 == 0 else "Odd" for x in range(1, 6)}

Logic:
------
Step 1: Choose the key expression.
Step 2: Choose the value expression.
Step 3: Use for to iterate through the iterable.
Step 4: Optionally use if to filter elements.
Step 5: Python creates a new Dictionary containing the resulting key-value pairs.

Important Points:
-----------------
1. Dictionary Comprehension creates a new Dictionary.
2. It uses curly braces {}.
3. It contains a key-value pair separated by a colon (:).
4. A for loop is required.
5. An if condition can be used for filtering.
6. if-else can be used to choose different values.
7. It is useful for transforming and filtering data.
"""


# ---------------- Concept 1: Basic Dictionary Comprehension ----------------

# Create a Dictionary of numbers and their squares
squares = {x: x * x for x in range(1, 6)}

# Display the Dictionary
print(squares)



# ---------------- Concept 2: Dictionary Comprehension with a List ----------------

# Create a List of numbers
numbers = [1, 2, 3, 4, 5]

# Create a Dictionary of numbers and their squares
squares = {x: x * x for x in numbers}

# Display the Dictionary
print(squares)



# ---------------- Concept 3: Dictionary Comprehension with Condition ----------------

# Create a Dictionary containing only even numbers
even_numbers = {x: x for x in range(1, 11) if x % 2 == 0}

# Display the Dictionary
print(even_numbers)



# ---------------- Concept 4: Transforming Values in a Dictionary ----------------

# Create a Dictionary
marks = {
    "Rahul": 80,
    "Amit": 70,
    "Priya": 90
}

# Increase every mark by 5
updated_marks = {
    name: mark + 5
    for name, mark in marks.items()
}

# Display the Dictionary
print(updated_marks)



# ---------------- Concept 5: Filtering an Existing Dictionary ----------------

# Create a Dictionary
marks = {
    "Rahul": 80,
    "Amit": 65,
    "Priya": 90,
    "Neha": 55
}

# Select students who scored 70 or more
passed = {
    name: mark
    for name, mark in marks.items()
    if mark >= 70
}

# Display the Dictionary
print(passed)



# ---------------- Concept 6: Dictionary Comprehension with if-else ----------------

# Create a Dictionary of numbers and their status
result = {
    x: "Even" if x % 2 == 0 else "Odd"
    for x in range(1, 6)
}

# Display the Dictionary
print(result)



# ---------------- Concept 7: Swapping Keys and Values ----------------

# Create a Dictionary
student = {
    "Rahul": 20,
    "Amit": 21,
    "Priya": 19
}

# Swap keys and values
swapped = {
    age: name
    for name, age in student.items()
}

# Display the Dictionary
print(swapped)