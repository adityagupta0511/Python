# ---------------- map() Function ----------------

"""
Definition:
-----------
The `map()` function applies a function to every element of an iterable.
It returns a map object, which is an iterator that produces the transformed values one by one.

Syntax:
-------
map(function, iterable)
map(function, iterable1, iterable2, ...)

Examples:
---------
numbers = [1, 2, 3, 4, 5]
squares = map(lambda number: number ** 2, numbers)
squares = list(squares)

Logic:
------
Step 1: Provide a function that defines the required operation.
Step 2: Provide an iterable such as a list or tuple.
Step 3: `map()` applies the function to each element.
Step 4: It returns a map object.
Step 5: Use `list()` or a `for` loop to access the results.

Important Points:
-----------------
1. `map()` transforms every element of an iterable.
2. It returns a map object.
3. `map()` works with functions and lambda functions.
4. `list()` can be used to convert the map object into a list.
5. `map()` processes values lazily, one by one.
6. Multiple iterables can be passed to `map()`.
7. With multiple iterables, the function should accept the corresponding number of arguments.
"""


# ---------------- Concept 1: Basic map() ----------------

numbers = [1, 2, 3, 4, 5]

# Double every number
result = map(lambda number: number * 2, numbers)

# Convert map object into a list
result = list(result)

print("Result:", result)



# ---------------- Concept 2: map() with Normal Function ----------------

numbers = [1, 2, 3, 4, 5]

# Define a function to calculate square
def square(number):
    return number ** 2


# Apply the function to every element
squares = list(map(square, numbers))

print("Squares:", squares)



# ---------------- Concept 3: map() with Lambda Function ----------------

numbers = [10, 20, 30, 40]

# Add 5 to every number
result = list(map(lambda number: number + 5, numbers))

print("Result:", result)



# ---------------- Concept 4: map() with Strings ----------------

names = ["aditya", "rahul", "aman", "priya"]

# Convert every name to uppercase
uppercase_names = list(map(lambda name: name.upper(), names))

print("Names:", uppercase_names)



# ---------------- Concept 5: map() with Multiple Iterables ----------------

numbers1 = [10, 20, 30]
numbers2 = [1, 2, 3]

# Add corresponding elements
sums = list(map(lambda a, b: a + b, numbers1, numbers2))

print("Sums:", sums)



# ---------------- Concept 6: map() with Multiple Operations ----------------

numbers = [1, 2, 3, 4, 5]

# Square every number and add 10
result = list(map(lambda number: number ** 2 + 10, numbers))

print("Result:", result)



# ---------------- Concept 7: map() with for Loop ----------------

numbers = [1, 2, 3, 4, 5]

# Create a map object
squares = map(lambda number: number ** 2, numbers)

# Access generated values one by one
for square in squares:
    print("Square:", square)