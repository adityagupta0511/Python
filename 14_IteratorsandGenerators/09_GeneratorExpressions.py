# ---------------- Generator Expressions ----------------

"""
Definition:
-----------
A Generator Expression is a short and simple way to create a generator.
It uses a syntax similar to list comprehension but uses parentheses `()` instead of square brackets `[]`.
A generator expression generates values one by one instead of creating all values in memory at once.

Syntax:
-------
generator = (expression for item in iterable)
generator = (expression for item in iterable if condition)

Examples:
---------
numbers = (number for number in range(1, 6))
squares = (number ** 2 for number in range(1, 6))
even_numbers = (number for number in range(1, 11) if number % 2 == 0)

Logic:
------
Step 1: The generator expression is created using `()`.
Step 2: It does not immediately generate all values.
Step 3: A value is generated only when requested.
Step 4: `next()` can be used to get values one by one.
Step 5: A `for` loop can be used to automatically iterate through all values.

Important Points:
-----------------
1. Generator expressions use parentheses `()`.
2. They are similar to list comprehensions.
3. They produce values lazily, one at a time.
4. They are memory-efficient for large data.
5. `next()` can be used to retrieve the next value.
6. A generator expression can be directly used with functions like `sum()`, `max()`, and `min()`.
7. Use a generator expression when you do not need the complete result stored in memory.
"""


# ---------------- Concept 1: Basic Generator Expression ----------------

numbers = (number for number in range(1, 6))

print(numbers)

print(next(numbers))
print(next(numbers))
print(next(numbers))



# ---------------- Concept 2: Generator Expression with for Loop ----------------

numbers = (number for number in range(1, 6))

for number in numbers:
    print(number)



# ---------------- Concept 3: Generator Expression for Calculations ----------------

squares = (number ** 2 for number in range(1, 6))

for square in squares:
    print(square)



# ---------------- Concept 4: Generator Expression with Condition ----------------

even_numbers = (number for number in range(1, 11) if number % 2 == 0)

for number in even_numbers:
    print(number)



# ---------------- Concept 5: Generator Expression with sum() ----------------

numbers = (number for number in range(1, 6))

total = sum(numbers)

print("Total:", total)



# ---------------- Concept 6: Generator Expression vs List Comprehension ----------------

# List Comprehension creates and stores all values in memory
squares_list = [number ** 2 for number in range(1, 6)]

# Generator Expression generates values one by one
squares_generator = (number ** 2 for number in range(1, 6))

print("List:", squares_list)
print("Generator:", squares_generator)



# ---------------- Concept 7: Generator Expression is Consumed Only Once ----------------

numbers = (number for number in range(1, 4))

for number in numbers:
    print("First Loop:", number)

for number in numbers:
    print("Second Loop:", number)