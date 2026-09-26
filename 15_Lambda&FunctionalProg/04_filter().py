# ---------------- filter() Function ----------------

"""
Definition:
-----------
The `filter()` function selects elements from an iterable based on a condition.
It returns only the elements for which the given function returns `True`.

Syntax:
-------
filter(function, iterable)

Examples:
---------
numbers = [1, 2, 3, 4, 5]
even_numbers = filter(lambda number: number % 2 == 0, numbers)
even_numbers = list(even_numbers)

Logic:
------
Step 1: Provide a function that checks a condition.
Step 2: Provide an iterable such as a list or tuple.
Step 3: `filter()` checks each element.
Step 4: Elements that return `True` are included.
Step 5: Elements that return `False` are excluded.
Step 6: Use `list()` or a `for` loop to access the filtered values.

Important Points:
-----------------
1. `filter()` selects elements based on a condition.
2. It returns a filter object.
3. The function should normally return `True` or `False`.
4. `filter()` is commonly used with lambda functions.
5. `list()` can be used to convert the filter object into a list.
6. `filter()` processes values lazily, one by one.
7. `map()` transforms values, while `filter()` selects values.
"""


# ---------------- Concept 1: Basic filter() ----------------

numbers = [1, 2, 3, 4, 5, 6]

# Keep only even numbers
even_numbers = filter(lambda number: number % 2 == 0, numbers)

# Convert filter object into a list
even_numbers = list(even_numbers)

print("Even Numbers:", even_numbers)



# ---------------- Concept 2: filter() with Normal Function ----------------

numbers = [10, 15, 20, 25, 30]

# Check whether a number is greater than 20
def greater_than_20(number):
    return number > 20


# Keep numbers that satisfy the condition
result = list(filter(greater_than_20, numbers))

print("Numbers:", result)



# ---------------- Concept 3: filter() with Lambda Function ----------------

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# Keep numbers greater than 5
result = list(filter(lambda number: number > 5, numbers))

print("Numbers:", result)



# ---------------- Concept 4: filter() with Strings ----------------

names = ["Aditya", "Aman", "Rahul", "Ankit", "Priya"]

# Keep names starting with A
result = list(filter(lambda name: name.startswith("A"), names))

print("Names:", result)



# ---------------- Concept 5: filter() with String Length ----------------

names = ["Ram", "Aditya", "Rahul", "Aman", "Priyanka"]

# Keep names having more than 4 characters
result = list(filter(lambda name: len(name) > 4, names))

print("Names:", result)



# ---------------- Concept 6: filter() with Multiple Conditions ----------------

numbers = [10, 15, 20, 25, 30, 35, 40]

# Keep even numbers greater than 20
result = list(filter(lambda number: number > 20 and number % 2 == 0, numbers))

print("Numbers:", result)



# ---------------- Concept 7: filter() with for Loop ----------------

numbers = [1, 2, 3, 4, 5, 6]

# Create a filter object
even_numbers = filter(lambda number: number % 2 == 0, numbers)

# Access filtered values one by one
for number in even_numbers:
    print("Even Number:", number)