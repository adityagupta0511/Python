# ---------------- sorted() Function ----------------

"""
Definition:
-----------
The `sorted()` function returns a new sorted list from an iterable.
It can sort values in ascending or descending order and can use a `key` function for custom sorting.

Syntax:
-------
sorted(iterable)
sorted(iterable, reverse=True)
sorted(iterable, key=function)
sorted(iterable, key=function, reverse=True)

Examples:
---------
numbers = [40, 10, 30, 20]
result = sorted(numbers)
result = sorted(numbers, reverse=True)

Logic:
------
Step 1: Pass an iterable to `sorted()`.
Step 2: `sorted()` compares the elements.
Step 3: By default, elements are sorted in ascending order.
Step 4: Use `reverse=True` for descending order.
Step 5: Use `key` when sorting based on a specific value or property.

Important Points:
-----------------
1. `sorted()` returns a new list.
2. The original iterable is not changed.
3. By default, sorting is in ascending order.
4. `reverse=True` sorts in descending order.
5. `key` defines the value used for sorting.
6. `sorted()` works with lists, tuples, strings, dictionaries, and other iterables.
7. `sorted()` is commonly used with lambda functions for custom sorting.
"""


# ---------------- Concept 1: Basic sorted() ----------------

numbers = [40, 10, 30, 20, 50]

# Sort numbers in ascending order
result = sorted(numbers)

print("Sorted:", result)



# ---------------- Concept 2: sorted() in Descending Order ----------------

numbers = [40, 10, 30, 20, 50]

# Sort numbers in descending order
result = sorted(numbers, reverse=True)

print("Descending:", result)



# ---------------- Concept 3: sorted() with Strings ----------------

names = ["Rahul", "Aditya", "Priya", "Aman"]

# Sort names alphabetically
result = sorted(names)

print("Sorted Names:", result)



# ---------------- Concept 4: sorted() with key ----------------

names = ["Aditya", "Rahul", "Aman", "Priyanka"]

# Sort names according to their length
result = sorted(names, key=len)

print("Sorted by Length:", result)



# ---------------- Concept 5: sorted() with Lambda ----------------

students = [
    ("Aditya", 85),
    ("Rahul", 92),
    ("Aman", 78),
    ("Priya", 95)
]

# Sort students according to marks
result = sorted(students, key=lambda student: student[1])

print("Sorted Students:", result)



# ---------------- Concept 6: sorted() with Lambda and reverse ----------------

students = [
    ("Aditya", 85),
    ("Rahul", 92),
    ("Aman", 78),
    ("Priya", 95)
]

# Sort students by marks from highest to lowest
result = sorted(students, key=lambda student: student[1], reverse=True)

print("Students by Marks:", result)



# ---------------- Concept 7: sorted() Does Not Change Original Data ----------------

numbers = [40, 10, 30, 20]

# Create a new sorted list
sorted_numbers = sorted(numbers)

print("Original:", numbers)
print("Sorted:", sorted_numbers)