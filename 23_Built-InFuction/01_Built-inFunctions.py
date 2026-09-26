# ---------------- Built-in Functions ----------------

"""
Definition:
-----------
Built-in Functions are functions that are already available in Python.
They can be used directly without importing a module.

Syntax:
-------
len(object)
type(object)
range(start, stop, step)
sum(iterable)
min(iterable)
max(iterable)
abs(number)
round(number, ndigits)
sorted(iterable)
isinstance(object, type)

Examples:
---------
len("Python")
type(10)
range(1, 6)
sum([10, 20, 30])
min([10, 20, 30])
max([10, 20, 30])
abs(-25)
round(10.567, 2)
sorted([30, 10, 20])
isinstance(10, int)

Logic:
------
Step 1: Identify the operation you need.
Step 2: Choose the appropriate built-in function.
Step 3: Pass the required value or iterable as an argument.
Step 4: Store or directly use the returned result.
Step 5: Use the result in your program.

Important Points:
-----------------
1. Built-in functions are available directly in Python.
2. They do not normally require an import statement.
3. len() returns the number of items or characters.
4. type() returns the type of an object.
5. range() generates a sequence of numbers.
6. sum() calculates the total of numeric values.
7. min() returns the smallest value.
8. max() returns the largest value.
9. abs() returns the absolute value.
10. round() rounds a number to the specified number of decimal places.
11. sorted() returns a new sorted list and does not change the original iterable.
12. isinstance() checks whether an object belongs to a specified type.
"""


# ---------------- Concept 1: len() ----------------

# Count the number of characters
name = "Python"
print(len(name))

# Count the number of elements
numbers = [10, 20, 30, 40]
print(len(numbers))



# ---------------- Concept 2: type() ----------------

# Check the data type of a value
age = 20
marks = 95.5
name = "Aditya"

print(type(age))
print(type(marks))
print(type(name))



# ---------------- Concept 3: range() ----------------

# Generate numbers from 0 to 4
for number in range(5):
    print(number)

# Generate numbers from 1 to 5
for number in range(1, 6):
    print(number)

# Generate numbers with a step of 2
for number in range(2, 11, 2):
    print(number)



# ---------------- Concept 4: sum() ----------------

numbers = [10, 20, 30, 40]

# Calculate the total
total = sum(numbers)

print("Total:", total)



# ---------------- Concept 5: min() ----------------

numbers = [40, 10, 30, 20]

# Find the smallest value
smallest = min(numbers)

print("Smallest:", smallest)



# ---------------- Concept 6: max() ----------------

numbers = [40, 10, 30, 20]

# Find the largest value
largest = max(numbers)

print("Largest:", largest)



# ---------------- Concept 7: abs() ----------------

number = -25

# Convert the value to its absolute value
result = abs(number)

print("Absolute value:", result)

# Difference between two numbers
a = 20
b = 35

print("Difference:", abs(a - b))



# ---------------- Concept 8: round() ----------------

number = 10.56789

# Round to 2 decimal places
result = round(number, 2)

print(result)

# Round to the nearest integer
print(round(10.6))



# ---------------- Concept 9: sorted() ----------------

numbers = [40, 10, 30, 20]

# Create a new sorted list
sorted_numbers = sorted(numbers)

print("Original:", numbers)
print("Sorted:", sorted_numbers)

# Sort in descending order
descending = sorted(numbers, reverse=True)

print("Descending:", descending)



# ---------------- Concept 10: isinstance() ----------------

age = 20
name = "Aditya"

# Check whether age is an integer
print(isinstance(age, int))

# Check whether name is a string
print(isinstance(name, str))

# Check multiple possible types
value = 10
print(isinstance(value, (int, float)))



# ---------------- Concept 11: Combining Built-in Functions ----------------

numbers = [10, 20, 30, 40, 50]

# Calculate basic information
print("Count:", len(numbers))
print("Total:", sum(numbers))
print("Minimum:", min(numbers))
print("Maximum:", max(numbers))
print("Sorted:", sorted(numbers))

# Calculate the average
average = sum(numbers) / len(numbers)

print("Average:", average)



# ---------------- Concept 12: Built-in Functions Summary ----------------

"""
len()          -> Returns the number of items.
type()         -> Returns the type of an object.
range()        -> Generates a sequence of numbers.
sum()          -> Returns the total of numeric values.
min()          -> Returns the smallest value.
max()          -> Returns the largest value.
abs()          -> Returns the absolute value.
round()        -> Rounds a number.
sorted()       -> Returns a new sorted list.
isinstance()   -> Checks whether an object is an instance of a type.
"""