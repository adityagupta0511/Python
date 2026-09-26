# ---------------- Python - Nested List Comprehension ----------------
"""
Definition:
-----------
Nested List Comprehension means using one or more for loops inside a
List Comprehension.
It is mainly used for working with nested Lists, matrices, and combinations
of multiple iterables.

Syntax:
-------
new_list = [expression for item1 in iterable1 for item2 in iterable2]
new_list = [expression for row in matrix for item in row]

Examples:
---------
numbers = [[1, 2], [3, 4], [5, 6]]
result = [x for row in numbers for x in row]

pairs = [(x, y) for x in [1, 2] for y in [3, 4]]

Logic:
------
Step 1: Identify the outer iterable.
Step 2: Identify the inner iterable.
Step 3: Write the outer for loop.
Step 4: Write the inner for loop.
Step 5: Apply the expression to each inner element.
Step 6: Store the results in a new List.

Important Points:
-----------------
1. Nested List Comprehension contains multiple for loops.
2. The order of for loops is the same as nested for loops.
3. It is commonly used with nested Lists and matrices.
4. Conditions can be added to filter elements.
5. Too many nested loops can make the code difficult to read.
6. Use Nested List Comprehension when it makes the code simpler and clearer.
"""


# ---------------- Concept 1: Flattening a Nested List ----------------

# Create a nested List
matrix = [
    [1, 2],
    [3, 4],
    [5, 6]
]

# Flatten the nested List
result = [number for row in matrix for number in row]

# Display the result
print(result)



# ---------------- Concept 2: Nested List Comprehension with Calculation ----------------

# Create a nested List
matrix = [
    [1, 2],
    [3, 4],
    [5, 6]
]

# Multiply every element by 2
result = [number * 2 for row in matrix for number in row]

# Display the result
print(result)



# ---------------- Concept 3: Flattening a 3D Nested List ----------------

# Create a 3D List
data = [
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
]

# Flatten the 3D List
result = [
    number
    for group in data
    for row in group
    for number in row
]

# Display the result
print(result)



# ---------------- Concept 4: Nested List Comprehension with Condition ----------------

# Create a nested List
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Select only even numbers
even_numbers = [
    number
    for row in matrix
    for number in row
    if number % 2 == 0
]

# Display the result
print(even_numbers)



# ---------------- Concept 5: Creating a Matrix ----------------

# Create a 3 x 3 matrix
matrix = [
    [number for number in range(1, 4)]
    for row in range(3)
]

# Display the matrix
print(matrix)



# ---------------- Concept 6: Creating a Multiplication Table Matrix ----------------

# Create a 3 x 3 multiplication table
table = [
    [row * column for column in range(1, 4)]
    for row in range(1, 4)
]

# Display the table
print(table)



# ---------------- Concept 7: Creating All Possible Pairs ----------------

# Create two Lists
numbers1 = [1, 2, 3]
numbers2 = [4, 5]

# Create all possible pairs
pairs = [
    (x, y)
    for x in numbers1
    for y in numbers2
]

# Display the pairs
print(pairs)