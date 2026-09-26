# ---------------- all() Function ----------------

"""
Definition:
-----------
The `all()` function checks whether all elements in an iterable are truthy.
It returns `True` if every element is truthy; otherwise, it returns `False`.

Syntax:
-------
all(iterable)

Examples:
---------
numbers = [1, 2, 3, 4]
result = all(numbers)

numbers = [1, 2, 3, 4, 5]
result = all(number > 0 for number in numbers)

Logic:
------
Step 1: Pass an iterable to `all()`.
Step 2: `all()` checks the elements one by one.
Step 3: If every element is truthy, it returns `True`.
Step 4: If even one element is falsy, it returns `False`.
Step 5: `all()` can also be used with conditions or generator expressions.

Important Points:
-----------------
1. `all()` returns `True` when all elements are truthy.
2. `all()` returns `False` when at least one element is falsy.
3. `0`, `False`, `None`, and empty values are generally falsy.
4. `all()` stops checking when it finds a falsy value.
5. `all()` is commonly used to check whether every condition is satisfied.
6. `all()` works with lists, tuples, sets, generators, and other iterables.
7. `all([])` returns `True` because there is no falsy element.
"""


# ---------------- Concept 1: Basic all() ----------------

numbers = [1, 2, 3, 4, 5]

# Check whether all values are truthy
result = all(numbers)

print("Result:", result)



# ---------------- Concept 2: all() with a Falsy Value ----------------

numbers = [1, 2, 0, 4, 5]

# Check whether all values are truthy
result = all(numbers)

print("Result:", result)



# ---------------- Concept 3: all() with Condition ----------------

numbers = [2, 4, 6, 8, 10]

# Check whether all numbers are even
result = all(number % 2 == 0 for number in numbers)

print("All Numbers Are Even:", result)



# ---------------- Concept 4: all() with Multiple Conditions ----------------

numbers = [10, 20, 30, 40, 50]

# Check whether all numbers are positive and even
result = all(number > 0 and number % 2 == 0 for number in numbers)

print("All Conditions Satisfied:", result)



# ---------------- Concept 5: all() with Strings ----------------

names = ["Aditya", "Rahul", "Aman", "Priya"]

# Check whether all names have more than 2 characters
result = all(len(name) > 2 for name in names)

print("All Names Valid:", result)



# ---------------- Concept 6: all() with Empty Iterable ----------------

numbers = []

# Empty iterable has no falsy element
result = all(numbers)

print("Result:", result)