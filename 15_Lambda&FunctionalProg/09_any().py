# ---------------- any() Function ----------------

"""
Definition:
-----------
The `any()` function checks whether at least one element in an iterable is truthy.
It returns `True` if at least one element is truthy; otherwise, it returns `False`.

Syntax:
-------
any(iterable)

Examples:
---------
numbers = [0, 0, 10, 0]
result = any(numbers)

numbers = [1, 2, 3, 4, 5]
result = any(number > 4 for number in numbers)

Logic:
------
Step 1: Pass an iterable to `any()`.
Step 2: `any()` checks the elements one by one.
Step 3: If any element is truthy, it returns `True`.
Step 4: If all elements are falsy, it returns `False`.
Step 5: `any()` can also be used with conditions or generator expressions.

Important Points:
-----------------
1. `any()` returns `True` when at least one element is truthy.
2. `any()` returns `False` when all elements are falsy.
3. `0`, `False`, `None`, and empty values are generally falsy.
4. `any()` stops checking once it finds a truthy value.
5. `any()` is commonly used to check whether at least one condition is satisfied.
6. `any()` works with lists, tuples, sets, generators, and other iterables.
"""


# ---------------- Concept 1: Basic any() ----------------

numbers = [0, 0, 10, 0]

# Check whether at least one value is truthy
result = any(numbers)

print("Result:", result)



# ---------------- Concept 2: any() with All Falsy Values ----------------

numbers = [0, False, None, 0]

# Check whether any value is truthy
result = any(numbers)

print("Result:", result)



# ---------------- Concept 3: any() with Condition ----------------

numbers = [1, 2, 3, 4, 5]

# Check whether any number is greater than 4
result = any(number > 4 for number in numbers)

print("Any Number Greater Than 4:", result)



# ---------------- Concept 4: any() with Multiple Conditions ----------------

numbers = [2, 4, 6, 9, 10]

# Check whether any number is both odd and greater than 7
result = any(number % 2 != 0 and number > 7 for number in numbers)

print("Condition Exists:", result)



# ---------------- Concept 5: any() with Strings ----------------

names = ["Rahul", "Aman", "Aditya", "Priya"]

# Check whether any name starts with A
result = any(name.startswith("A") for name in names)

print("Name Starts with A:", result)



# ---------------- Concept 6: any() with Empty Iterable ----------------

numbers = []

# Empty iterable contains no truthy value
result = any(numbers)

print("Result:", result)