# ---------------- reduce() Function ----------------

"""
Definition:
-----------
The `reduce()` function repeatedly applies a function to the elements of an iterable
and reduces all elements to a single final value.
It is available in the `functools` module.

Syntax:
-------
from functools import reduce
reduce(function, iterable)
reduce(function, iterable, initializer)

Examples:
---------
numbers = [1, 2, 3, 4, 5]
total = reduce(lambda a, b: a + b, numbers)

Logic:
------
Step 1: Import `reduce()` from the `functools` module.
Step 2: Provide a function that combines two values.
Step 3: `reduce()` takes the first two values and applies the function.
Step 4: The result is combined with the next value.
Step 5: This continues until all elements are processed.
Step 6: A single final value is returned.

Important Points:
-----------------
1. `reduce()` reduces multiple values to one final value.
2. It is imported from the `functools` module.
3. It commonly works with lambda functions.
4. The function receives two values at a time.
5. Without an initializer, the first element is used as the initial value.
6. An initializer can provide the starting value.
7. `map()` transforms values, `filter()` selects values, and `reduce()` combines values.
"""


# ---------------- Concept 1: Basic reduce() ----------------

from functools import reduce

numbers = [1, 2, 3, 4, 5]

# Add all numbers together
total = reduce(lambda a, b: a + b, numbers)

print("Total:", total)



# ---------------- Concept 2: reduce() with Multiplication ----------------

numbers = [1, 2, 3, 4, 5]

# Multiply all numbers together
product = reduce(lambda a, b: a * b, numbers)

print("Product:", product)



# ---------------- Concept 3: How reduce() Works ----------------

numbers = [10, 20, 30, 40]

# Combine values step by step
result = reduce(lambda a, b: a + b, numbers)

print("Result:", result)

# 10 + 20 = 30
# 30 + 30 = 60
# 60 + 40 = 100



# ---------------- Concept 4: reduce() with Normal Function ----------------

numbers = [5, 10, 15, 20]

# Define a function to add two values
def add(a, b):
    return a + b


# Reduce all values to one result
total = reduce(add, numbers)

print("Total:", total)



# ---------------- Concept 5: reduce() with Initializer ----------------

numbers = [10, 20, 30]

# Start the reduction with 100
total = reduce(lambda a, b: a + b, numbers, 100)

print("Total:", total)



# ---------------- Concept 6: reduce() for Finding Maximum ----------------

numbers = [25, 10, 45, 30, 15]

# Compare two values and keep the larger value
maximum = reduce(lambda a, b: a if a > b else b, numbers)

print("Maximum:", maximum)



# ---------------- Concept 7: reduce() with Strings ----------------

words = ["Python", "is", "easy"]

# Combine all strings into one string
sentence = reduce(lambda a, b: a + " " + b, words)

print("Sentence:", sentence)