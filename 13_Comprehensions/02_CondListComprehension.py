# ---------------- Python - Conditional List Comprehension ----------------
"""
Definition:
-----------
Conditional List Comprehension is a List Comprehension that uses a condition
to filter elements or choose between different values while creating a List.

Syntax:
-------
new_list = [expression for item in iterable if condition]
new_list = [value_if_true if condition else value_if_false for item in iterable]

Examples:
---------
even_numbers = [x for x in range(1, 11) if x % 2 == 0]
squares = [x * x for x in range(1, 6) if x > 2]
result = ["Even" if x % 2 == 0 else "Odd" for x in range(1, 6)]

Logic:
------
Step 1: Choose the iterable.
Step 2: Use for to iterate through each item.
Step 3: Use if to filter items when only certain items are required.
Step 4: Use if-else when a different value is required based on a condition.
Step 5: Store the resulting elements in a new List.

Important Points:
-----------------
1. Use if to filter elements from a List.
2. Use if-else to choose a value for each element.
3. The filtering if comes after the for loop.
4. The if-else expression comes before the for loop.
5. Conditional List Comprehension creates a new List.
6. It is useful for filtering and transforming data.
"""


# ---------------- Concept 1: Filtering Even Numbers ----------------

# Create a List of numbers
numbers = [1, 2, 3, 4, 5, 6]

# Select only even numbers
even_numbers = [x for x in numbers if x % 2 == 0]

# Display the List
print(even_numbers)



# ---------------- Concept 2: Filtering Odd Numbers ----------------

# Create a List of numbers
numbers = [1, 2, 3, 4, 5, 6]

# Select only odd numbers
odd_numbers = [x for x in numbers if x % 2 != 0]

# Display the List
print(odd_numbers)



# ---------------- Concept 3: Filtering Numbers Greater Than a Value ----------------

# Create a List of numbers
numbers = [10, 20, 5, 30, 15]

# Select numbers greater than 15
result = [x for x in numbers if x > 15]

# Display the List
print(result)



# ---------------- Concept 4: Applying if-else in List Comprehension ----------------

# Create a List of numbers
numbers = [1, 2, 3, 4, 5]

# Label numbers as Even or Odd
result = ["Even" if x % 2 == 0 else "Odd" for x in numbers]

# Display the List
print(result)



# ---------------- Concept 5: Conditional Expression with Calculation ----------------

# Create a List of numbers
numbers = [1, 2, 3, 4, 5]

# Square even numbers and double odd numbers
result = [x * x if x % 2 == 0 else x * 2 for x in numbers]

# Display the List
print(result)



# ---------------- Concept 6: Filtering Strings by Length ----------------

# Create a List of words
words = ["Python", "AI", "Java", "SQL", "Machine Learning"]

# Select words with more than 3 characters
result = [word for word in words if len(word) > 3]

# Display the List
print(result)



# ---------------- Concept 7: Filtering Positive Numbers ----------------

# Create a List of numbers
numbers = [-5, 10, -3, 8, -2, 15]

# Select only positive numbers
positive_numbers = [x for x in numbers if x > 0]

# Display the List
print(positive_numbers)