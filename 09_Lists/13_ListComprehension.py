# ---------------- Python List Comprehension ----------------

"""
Definition:
-----------
List Comprehension is a short and powerful way to create a new List
using a single line of code.

Basic Syntax:
-------------
new_list = [expression for item in iterable]

With Condition:
---------------
new_list = [expression for item in iterable if condition]

With if-else:
-------------
new_list = [expression_if_true if condition else expression_if_false
            for item in iterable]

Important Points:
-----------------
1. List Comprehension creates a new List.
2. It can replace simple for loops.
3. Conditions can be added using if.
4. Multiple loops can also be used.
5. Keep List Comprehensions simple and readable.

"""


# ---------------- Concept 1: Create a List Using List Comprehension ----------------

# Create numbers from 1 to 5
numbers = [number for number in range(1, 6)]

# Display the List
print(numbers)



# ---------------- Concept 2: Square of Numbers ----------------

# Create square values
squares = [number ** 2 for number in range(1, 6)]

# Display squares
print(squares)



# ---------------- Concept 3: Cube of Numbers ----------------

# Create cube values
cubes = [number ** 3 for number in range(1, 6)]

# Display cubes
print(cubes)



# ---------------- Concept 4: Double Every Number ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Double every number
doubled_numbers = [number * 2 for number in numbers]

# Display result
print(doubled_numbers)



# ---------------- Concept 5: Add 10 to Every Number ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Add 10 to every element
updated_numbers = [number + 10 for number in numbers]

# Display result
print(updated_numbers)



# ---------------- Concept 6: Get Even Numbers ----------------

# Create numbers from 1 to 10
even_numbers = [
    number
    for number in range(1, 11)
    if number % 2 == 0
]

# Display Even Numbers
print(even_numbers)



# ---------------- Concept 7: Get Odd Numbers ----------------

# Create numbers from 1 to 10
odd_numbers = [
    number
    for number in range(1, 11)
    if number % 2 != 0
]

# Display Odd Numbers
print(odd_numbers)



# ---------------- Concept 8: Get Positive Numbers ----------------

# Create a List
numbers = [-10, 20, -30, 40, 50]

# Keep only positive numbers
positive_numbers = [
    number
    for number in numbers
    if number > 0
]

# Display result
print(positive_numbers)



# ---------------- Concept 9: Get Numbers Greater Than 50 ----------------

# Create a List
numbers = [20, 60, 40, 80, 100]

# Keep numbers greater than 50
result = [
    number
    for number in numbers
    if number > 50
]

# Display result
print(result)



# ---------------- Concept 10: Even or Odd ----------------

# Create numbers from 1 to 10
result = [
    "Even" if number % 2 == 0 else "Odd"
    for number in range(1, 11)
]

# Display result
print(result)



# ---------------- Concept 11: Positive or Negative ----------------

# Create a List
numbers = [-10, 20, -30, 40, 0]

# Classify every number
result = [
    "Positive" if number > 0
    else "Negative" if number < 0
    else "Zero"
    for number in numbers
]

# Display result
print(result)



# ---------------- Concept 12: Pass or Fail ----------------

# Create marks List
marks = [90, 35, 80, 25, 60]

# Classify students
result = [
    "Pass" if mark >= 40 else "Fail"
    for mark in marks
]

# Display result
print(result)



# ---------------- Concept 13: Convert Strings to Uppercase ----------------

# Create a List
names = ["aditya", "rahul", "aman"]

# Convert every name to uppercase
uppercase_names = [
    name.upper()
    for name in names
]

# Display result
print(uppercase_names)



# ---------------- Concept 14: Convert Strings to Title Case ----------------

# Create a List
names = ["aditya", "rahul", "aman"]

# Convert every name to Title Case
title_names = [
    name.title()
    for name in names
]

# Display result
print(title_names)



# ---------------- Concept 15: Get String Lengths ----------------

# Create a List
words = ["Python", "Java", "C++", "JavaScript"]

# Get length of every word
lengths = [
    len(word)
    for word in words
]

# Display result
print(lengths)



# ---------------- Concept 16: Words Starting with A ----------------

# Create a List
names = ["Aditya", "Rahul", "Aman", "Priya"]

# Keep names starting with A
result = [
    name
    for name in names
    if name.startswith("A")
]

# Display result
print(result)



# ---------------- Concept 17: Words Longer Than 5 Characters ----------------

# Create a List
words = ["Python", "Java", "C", "JavaScript"]

# Keep words with length greater than 5
result = [
    word
    for word in words
    if len(word) > 5
]

# Display result
print(result)



# ---------------- Concept 18: Even Numbers Greater Than 10 ----------------

# Create numbers
numbers = range(1, 21)

# Apply multiple conditions
result = [
    number
    for number in numbers
    if number % 2 == 0 and number > 10
]

# Display result
print(result)



# ---------------- Concept 19: Numbers Divisible by 2 and 3 ----------------

# Create numbers
numbers = range(1, 31)

# Keep numbers divisible by both 2 and 3
result = [
    number
    for number in numbers
    if number % 2 == 0 and number % 3 == 0
]

# Display result
print(result)



# ---------------- Concept 20: Flatten a Nested List ----------------

# Create a Nested List
matrix = [
    [1, 2, 3],
    [4, 5, 6]
]

# Convert Nested List into a single List
flat_list = [
    value
    for row in matrix
    for value in row
]

# Display result
print(flat_list)



# ---------------- Concept 21: Create a Matrix ----------------

# Create a 3 x 3 Matrix
matrix = [
    [0 for column in range(3)]
    for row in range(3)
]

# Display Matrix
print(matrix)



# ---------------- Concept 22: Multiplication Table ----------------

# Create multiplication table for 5
table = [
    5 * number
    for number in range(1, 11)
]

# Display table
print(table)



# ---------------- Concept 23: Apply abs() ----------------

# Create a List
numbers = [-10, 20, -30, 40]

# Convert all values to positive
positive_numbers = [
    abs(number)
    for number in numbers
]

# Display result
print(positive_numbers)



# ---------------- Concept 24: Round Decimal Numbers ----------------

# Create a List
numbers = [10.123, 20.567, 30.999]

# Round every number
rounded_numbers = [
    round(number, 2)
    for number in numbers
]

# Display result
print(rounded_numbers)



# ---------------- Concept 25: Traditional for Loop ----------------

# Create an Empty List
squares = []

# Loop through numbers
for number in range(1, 6):

    # Add square to List
    squares.append(number ** 2)

# Display result
print("Using Loop:", squares)



# ---------------- Concept 26: Using List Comprehension ----------------

# Create squares using List Comprehension
squares = [
    number ** 2
    for number in range(1, 6)
]

# Display result
print("Using List Comprehension:", squares)



# ---------------- Concept 27: Square User Input Numbers ----------------

# Take input from the user
values = input("Enter numbers separated by spaces: ").split()

# Convert values into integers
numbers = [
    int(value)
    for value in values
]

# Create squares
squares = [
    number ** 2
    for number in numbers
]

# Display result
print("Squares:", squares)



# ---------------- Concept 28: Filter Even Numbers from User Input ----------------

# Take input from the user
values = input("Enter numbers separated by spaces: ").split()

# Convert values and filter Even Numbers
even_numbers = [
    int(value)
    for value in values
    if int(value) % 2 == 0
]

# Display result
print("Even Numbers:", even_numbers)



# ---------------- Concept 29: Apply Discount to Prices ----------------

# Create a List of prices
prices = [1000, 2000, 3000, 4000]

# Apply 10 percent discount
discounted_prices = [
    price * 0.90
    for price in prices
]

# Display discounted prices
print("Discounted Prices:", discounted_prices)



# ---------------- Concept 30: Student Pass List ----------------

# Create student marks
marks = [90, 35, 80, 25, 60, 45]

# Keep only passing marks
passed_students = [
    mark
    for mark in marks
    if mark >= 40
]

# Display passed student marks
print("Passed Marks:", passed_students)



# ---------------- Concept 31: Convert Names to Username ----------------

# Create names
names = ["Aditya Gupta", "Rahul Kumar", "Aman Singh"]

# Create usernames
usernames = [
    name.lower().replace(" ", "_")
    for name in names
]

# Display usernames
print("Usernames:", usernames)



# ---------------- Concept 32: Filter Expensive Products ----------------

# Create product prices
prices = [500, 1500, 2500, 800, 3000]

# Keep products costing more than 1000
expensive_prices = [
    price
    for price in prices
    if price > 1000
]

# Display result
print("Expensive Products:", expensive_prices)