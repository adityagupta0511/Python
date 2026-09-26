# ---------------- Python List Indexing ----------------

"""
Definition:
-----------
List Indexing is used to access individual elements of a List.

Each element in a List has a position called an Index.

Python supports:
1. Positive Indexing
2. Negative Indexing

Positive Indexing:
------------------
Starts from 0 and moves from left to right.

Example:
--------
fruits = ["Apple", "Banana", "Mango"]

Index:
Apple    Banana    Mango
  0         1        2

Negative Index:
Apple    Banana    Mango
 -3        -2       -1

Syntax:
-------
list_name[index]

Important Points:
-----------------
1. List Indexing starts from 0.
2. Positive Indexing starts from the left.
3. Negative Indexing starts from the right.
4. The first element has Index 0.
5. The last element has Index -1.
6. An invalid Index causes an IndexError.

"""


# ---------------- Concept 1: Basic Positive Indexing ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Access the first element
print(fruits[0])

# Access the second element
print(fruits[1])

# Access the third element
print(fruits[2])



# ---------------- Concept 2: Access Last Element Using Positive Index ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Access the last element
print(fruits[2])



# ---------------- Concept 3: Basic Negative Indexing ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Access the last element
print(fruits[-1])

# Access the second-last element
print(fruits[-2])

# Access the first element
print(fruits[-3])



# ---------------- Concept 4: Store Indexed Element in Variable ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Store the first element
first_number = numbers[0]

# Store the last element
last_number = numbers[-1]

# Display the values
print("First:", first_number)
print("Last:", last_number)



# ---------------- Concept 5: Indexing Mixed Data Types ----------------

# Create a List with different data types
student = ["Aditya", 20, 90.5, True]

# Access each element using its Index
print(student[0])
print(student[1])
print(student[2])
print(student[3])



# ---------------- Concept 6: Indexing List with Duplicate Values ----------------

# Create a List containing duplicates
numbers = [10, 20, 10, 30, 10]

# Access values using Index
print(numbers[0])
print(numbers[2])
print(numbers[4])



# ---------------- Concept 7: Find List Length Before Indexing ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango", "Orange"]

# Find the total number of elements
length = len(fruits)

# Display the length
print("Length:", length)

# Access the last element safely
print("Last Fruit:", fruits[length - 1])



# ---------------- Concept 8: Indexing Using a Variable ----------------

# Create a List
colors = ["Red", "Green", "Blue"]

# Store an Index value
index = 1

# Access element using the variable
print(colors[index])



# ---------------- Concept 9: Indexing Inside a Loop ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Loop through List Indexes
for index in range(len(fruits)):

    # Access element using Index
    print("Index:", index, "Value:", fruits[index])



# ---------------- Concept 10: Reverse Indexing Using Negative Index ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Access elements from right to left
for index in range(-1, -len(numbers) - 1, -1):

    # Display the current element
    print(numbers[index])



# ---------------- Concept 11: Indexing a Nested List ----------------

# Create a Nested List
students = [
    ["Aditya", 90],
    ["Rahul", 85],
    ["Aman", 95]
]

# Access the first student's name
print(students[0][0])

# Access the second student's marks
print(students[1][1])

# Access the third student's name
print(students[2][0])



# ---------------- Concept 12: Modify List Element Using Index ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Change the second element
fruits[1] = "Orange"

# Display the updated List
print(fruits)



# ---------------- Concept 13: Modify Multiple Elements ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Change the first element
numbers[0] = 100

# Change the last element
numbers[-1] = 400

# Display the updated List
print(numbers)



# ---------------- Concept 14: IndexError Example ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Incorrect example
"""
print(fruits[10])

This causes an IndexError because Index 10
does not exist in the List.
"""



# ---------------- Concept 15: Indexing User Input List ----------------

# Take values from the user
items = input("Enter items separated by spaces: ").split()

# Check whether the List has elements
if len(items) > 0:

    # Access the first element
    print("First Item:", items[0])

    # Access the last element
    print("Last Item:", items[-1])



# ---------------- Concept 16: Real-Life Example - Student Details ----------------

# Create a List containing student information
student = ["Aditya Gupta", 20, "Python", 90]

# Access information using Indexes
print("Name:", student[0])
print("Age:", student[1])
print("Course:", student[2])
print("Marks:", student[3])