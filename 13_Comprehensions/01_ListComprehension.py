# ---------------- Python - List Comprehension ----------------
"""
Definition:
-----------
List Comprehension is a short and concise way to create a new List
from an existing iterable.
It combines a for loop and an optional condition in a single line.

Syntax:
-------
new_list = [expression for item in iterable]
new_list = [expression for item in iterable if condition]

Examples:
---------
squares = [x * x for x in range(1, 6)]
even_numbers = [x for x in range(1, 11) if x % 2 == 0]

Logic:
------
Step 1: Choose the expression that produces each List element.
Step 2: Choose the iterable such as a List, range, or String.
Step 3: Use for to iterate through each item.
Step 4: Optionally use if to filter items.
Step 5: Python creates a new List from the resulting elements.

Important Points:
-----------------
1. List Comprehension creates a new List.
2. It uses square brackets [].
3. It contains an expression followed by a for loop.
4. An if condition can be used for filtering.
5. It is usually shorter than writing the equivalent for loop.
6. It is commonly used for transforming and filtering data.
"""


# ---------------- Concept 1: Basic List Comprehension ----------------

# Create a List of numbers
numbers = [1, 2, 3, 4, 5]

# Create a new List
squares = [x * x for x in numbers]

# Display the List
print(squares)



# ---------------- Concept 2: List Comprehension with range() ----------------

# Create a List of numbers from 1 to 5
numbers = [x for x in range(1, 6)]

# Display the List
print(numbers)



# ---------------- Concept 3: Applying an Expression ----------------

# Create a List of numbers
numbers = [1, 2, 3, 4, 5]

# Double every number
doubled = [x * 2 for x in numbers]

# Display the List
print(doubled)



# ---------------- Concept 4: List Comprehension with if Condition ----------------

# Create a List of numbers
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Select only even numbers
even_numbers = [x for x in numbers if x % 2 == 0]

# Display the List
print(even_numbers)



# ---------------- Concept 5: List Comprehension with if-else ----------------

# Create a List of numbers
numbers = [1, 2, 3, 4, 5]

# Label each number as Even or Odd
result = ["Even" if x % 2 == 0 else "Odd" for x in numbers]

# Display the List
print(result)



# ---------------- Concept 6: List Comprehension with Strings ----------------

# Create a List of words
words = ["Python", "Java", "SQL"]

# Convert each word to uppercase
uppercase_words = [word.upper() for word in words]

# Display the List
print(uppercase_words)



# ---------------- Concept 7: Filtering Strings ----------------

# Create a List of words
words = ["Python", "Java", "C", "JavaScript"]

# Select words with more than 3 characters
long_words = [word for word in words if len(word) > 3]

# Display the List
print(long_words)



# ---------------- Concept 8: Converting a String into a List ----------------

# Create a String
word = "Python"

# Create a List of characters
characters = [char for char in word]

# Display the List
print(characters)



# ---------------- Concept 9: Nested List Comprehension ----------------

# Create a nested List
matrix = [
    [1, 2],
    [3, 4],
    [5, 6]
]

# Flatten the nested List
flattened = [number for row in matrix for number in row]

# Display the List
print(flattened)