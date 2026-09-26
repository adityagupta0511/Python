# ---------------- Python Tuple Indexing ----------------

"""
Definition:
-----------
Indexing is used to access individual elements from a Tuple.

Syntax:
-------
tuple_name[index]

Types of Indexing:
------------------
1. Positive Indexing
2. Negative Indexing

Important Points:
-----------------
1. Indexing starts from 0.
2. The first element has Index 0.
3. The last element can be accessed using Index -1.
4. Tuples support both Positive and Negative Indexing.
5. Accessing an invalid Index causes an IndexError.

"""


# ---------------- Concept 1: Access First Element ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango", "Orange")

# Access the first element
print(fruits[0])



# ---------------- Concept 2: Access Different Elements ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango", "Orange")

# Access elements using Positive Indexes
print(fruits[0])
print(fruits[1])
print(fruits[2])
print(fruits[3])



# ---------------- Concept 3: Index Positions ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Display elements using their Indexes
print("Index 0:", numbers[0])
print("Index 1:", numbers[1])
print("Index 2:", numbers[2])
print("Index 3:", numbers[3])
print("Index 4:", numbers[4])



# ---------------- Concept 4: Access Last Element ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango", "Orange")

# Access the last element
print(fruits[-1])



# ---------------- Concept 5: Access Elements Using Negative Indexes ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango", "Orange")

# Access elements from the end
print(fruits[-1])
print(fruits[-2])
print(fruits[-3])
print(fruits[-4])



# ---------------- Concept 6: Negative Index Positions ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Display elements using Negative Indexes
print("Index -1:", numbers[-1])
print("Index -2:", numbers[-2])
print("Index -3:", numbers[-3])
print("Index -4:", numbers[-4])
print("Index -5:", numbers[-5])



# ---------------- Concept 7: Use Variable as Index ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Store an Index
index = 2

# Access element using the variable
print(numbers[index])



# ---------------- Concept 8: User-Provided Index ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango", "Orange")

# Take Index from the user
index = int(input("Enter an Index: "))

# Access and display the element
print(fruits[index])



# ---------------- Concept 9: Invalid Positive Index ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Index 3 does not exist
# print(numbers[3])

# This would cause:
# IndexError: tuple index out of range



# ---------------- Concept 10: Invalid Negative Index ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Index -4 does not exist
# print(numbers[-4])

# This would cause:
# IndexError: tuple index out of range



# ---------------- Concept 11: Check Index Before Accessing ----------------

# Create a Tuple
numbers = (10, 20, 30, 40)

# Choose an Index
index = 2

# Check whether the Index is valid
if 0 <= index < len(numbers):
    print(numbers[index])
else:
    print("Invalid Index")



# ---------------- Concept 12: Safe Negative Index ----------------

# Create a Tuple
numbers = (10, 20, 30, 40)

# Choose an Index
index = -2

# Check whether the Index is valid
if -len(numbers) <= index < len(numbers):
    print(numbers[index])
else:
    print("Invalid Index")



# ---------------- Concept 13: Access Inner Tuple ----------------

# Create a Nested Tuple
data = (
    (10, 20, 30),
    (40, 50, 60)
)

# Access the first Inner Tuple
print(data[0])

# Access the second Inner Tuple
print(data[1])



# ---------------- Concept 14: Access Individual Nested Element ----------------

# Create a Nested Tuple
data = (
    (10, 20, 30),
    (40, 50, 60)
)

# Access individual elements
print(data[0][0])
print(data[0][2])
print(data[1][1])



# ---------------- Concept 15: Access Nested Element Using Negative Index ----------------

# Create a Nested Tuple
data = (
    (10, 20, 30),
    (40, 50, 60)
)

# Access the last element of the last Tuple
print(data[-1][-1])



# ---------------- Concept 16: Mixed Data Type Tuple ----------------

# Create a Tuple
data = ("Aditya", 21, 95.5, True)

# Access each element
print(data[0])
print(data[1])
print(data[2])
print(data[3])



# ---------------- Concept 17: Find Index of an Element ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango", "Orange")

# Find the Index of Mango
position = fruits.index("Mango")

# Display the Index
print("Index of Mango:", position)



# ---------------- Concept 18: index() with Duplicate Values ----------------

# Create a Tuple with duplicate values
numbers = (10, 20, 30, 20, 40)

# index() returns the first occurrence
position = numbers.index(20)

# Display the Index
print("First Index of 20:", position)



# ---------------- Concept 19: Using range() and len() ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango")

# Loop through Indexes
for index in range(len(fruits)):

    # Display Index and Value
    print("Index:", index, "| Value:", fruits[index])



# ---------------- Concept 20: Using enumerate() ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango")

# Loop through Index and Value
for index, fruit in enumerate(fruits):

    # Display Index and Value
    print("Index:", index, "| Value:", fruit)



# ---------------- Concept 21: Student Information ----------------

# Create a Tuple
student = ("Aditya", 21, "Python")

# Access student information using Indexing
print("Name:", student[0])
print("Age:", student[1])
print("Course:", student[2])



# ---------------- Concept 22: RGB Colors ----------------

# Create RGB Tuple
color = (255, 128, 0)

# Access Red, Green, and Blue values
red = color[0]
green = color[1]
blue = color[2]

# Display RGB values
print("Red:", red)
print("Green:", green)
print("Blue:", blue)



# ---------------- Concept 23: Coordinates ----------------

# Create coordinate Tuple
point = (10, 20)

# Access coordinates
x = point[0]
y = point[1]

# Display coordinates
print("X Coordinate:", x)
print("Y Coordinate:", y)