# ---------------- Python - Conditional Dictionary Comprehension ----------------
"""
Definition:
-----------
Conditional Dictionary Comprehension is a Dictionary Comprehension that uses
conditions to filter items or choose different values while creating a Dictionary.

Syntax:
-------
new_dictionary = {key: value for item in iterable if condition}
new_dictionary = {key: value_if_true if condition else value_if_false for item in iterable}

Examples:
---------
even_numbers = {x: x for x in range(1, 11) if x % 2 == 0}
result = {x: "Even" if x % 2 == 0 else "Odd" for x in range(1, 6)}

Logic:
------
Step 1: Choose the key and value expressions.
Step 2: Use for to iterate through the iterable.
Step 3: Use if to filter items when only specific items are required.
Step 4: Use if-else to choose different values based on a condition.
Step 5: Store the resulting key-value pairs in a new Dictionary.

Important Points:
-----------------
1. Use if to filter items from a Dictionary or iterable.
2. Use if-else to choose different values.
3. The filtering if comes after the for loop.
4. The if-else expression comes before the for loop.
5. Conditional Dictionary Comprehension creates a new Dictionary.
6. It is commonly used for filtering and transforming data.
"""


# ---------------- Concept 1: Filtering Even Numbers ----------------

# Create a Dictionary containing only even numbers
even_numbers = {
    x: x
    for x in range(1, 11)
    if x % 2 == 0
}

# Display the Dictionary
print(even_numbers)



# ---------------- Concept 2: Filtering Odd Numbers ----------------

# Create a Dictionary containing only odd numbers
odd_numbers = {
    x: x
    for x in range(1, 11)
    if x % 2 != 0
}

# Display the Dictionary
print(odd_numbers)



# ---------------- Concept 3: Filtering Values from an Existing Dictionary ----------------

# Create a Dictionary
marks = {
    "Rahul": 85,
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



# ---------------- Concept 4: Using if-else in Dictionary Comprehension ----------------

# Create a Dictionary containing numbers and their status
result = {
    x: "Even" if x % 2 == 0 else "Odd"
    for x in range(1, 6)
}

# Display the Dictionary
print(result)



# ---------------- Concept 5: Conditional Value Transformation ----------------

# Create a Dictionary
marks = {
    "Rahul": 85,
    "Amit": 65,
    "Priya": 90
}

# Add 5 marks to passing students and 2 marks to others
updated_marks = {
    name: mark + 5 if mark >= 70 else mark + 2
    for name, mark in marks.items()
}

# Display the Dictionary
print(updated_marks)



# ---------------- Concept 6: Filtering with Multiple Conditions ----------------

# Create a Dictionary
marks = {
    "Rahul": 85,
    "Amit": 65,
    "Priya": 90,
    "Neha": 75
}

# Select students with marks between 70 and 90
selected = {
    name: mark
    for name, mark in marks.items()
    if mark >= 70 and mark <= 90
}

# Display the Dictionary
print(selected)