# ---------------- Python Nested Tuples ----------------

"""
Definition:
-----------
A Nested Tuple is a Tuple that contains one or more Tuples
as its elements.

Example:
--------
data = (
    (10, 20, 30),
    (40, 50, 60)
)

Important Points:
-----------------
1. A Tuple can contain other Tuples.
2. Nested Tuples are accessed using multiple indexes.
3. Outer Tuple indexing selects an inner Tuple.
4. Inner Tuple indexing selects an individual element.
5. Nested Tuples are immutable.

"""


# ---------------- Concept 1: Basic Nested Tuple ----------------

# Create a Nested Tuple
data = (
    (10, 20, 30),
    (40, 50, 60)
)

# Display the Nested Tuple
print(data)



# ---------------- Concept 2: Nested Tuple with Strings ----------------

# Create a Nested Tuple
students = (
    ("Aditya", "Python"),
    ("Rahul", "Java"),
    ("Aman", "C++")
)

# Display the Nested Tuple
print(students)



# ---------------- Concept 3: Access First Inner Tuple ----------------

# Create a Nested Tuple
data = (
    (10, 20, 30),
    (40, 50, 60)
)

# Access the first Inner Tuple
print(data[0])



# ---------------- Concept 4: Access Second Inner Tuple ----------------

# Access the second Inner Tuple
print(data[1])



# ---------------- Concept 5: Access Nested Elements ----------------

# Create a Nested Tuple
data = (
    (10, 20, 30),
    (40, 50, 60)
)

# Access individual elements
print(data[0][0])  # 10
print(data[0][1])  # 20
print(data[0][2])  # 30

print(data[1][0])  # 40
print(data[1][1])  # 50
print(data[1][2])  # 60



# ---------------- Concept 6: Access Using Negative Indexes ----------------

# Create a Nested Tuple
data = (
    (10, 20, 30),
    (40, 50, 60)
)

# Access the last Inner Tuple
print(data[-1])

# Access the last element
print(data[-1][-1])



# ---------------- Concept 7: Mixed Data Types ----------------

# Create a Nested Tuple
data = (
    ("Aditya", 21),
    ("Rahul", 22),
    ("Aman", 20)
)

# Display the Nested Tuple
print(data)



# ---------------- Concept 8: Using Nested for Loop ----------------

# Create a Nested Tuple
data = (
    (10, 20, 30),
    (40, 50, 60)
)

# Loop through each Inner Tuple
for row in data:

    # Loop through each element
    for value in row:
        print(value)



# ---------------- Concept 9: Print Each Row ----------------

# Create a Nested Tuple
data = (
    (10, 20, 30),
    (40, 50, 60)
)

# Loop through rows
for row in data:
    print(row)



# ---------------- Concept 10: Unpack Each Inner Tuple ----------------

# Create a Nested Tuple
students = (
    ("Aditya", 90),
    ("Rahul", 85),
    ("Aman", 95)
)

# Unpack values
for name, marks in students:
    print(name, ":", marks)



# ---------------- Concept 11: Nested Tuple Unpacking ----------------

# Create a Nested Tuple
student = ("Aditya", (21, "Python"))

# Unpack nested values
name, (age, course) = student

# Display values
print("Name:", name)
print("Age:", age)
print("Course:", course)



# ---------------- Concept 12: Slice Outer Tuple ----------------

# Create a Nested Tuple
data = (
    (10, 20),
    (30, 40),
    (50, 60)
)

# Get the first two Inner Tuples
result = data[:2]

# Display result
print(result)



# ---------------- Concept 13: Slice Inner Tuple ----------------

# Create a Nested Tuple
data = (
    (10, 20, 30),
    (40, 50, 60)
)

# Slice the first Inner Tuple
result = data[0][1:]

# Display result
print(result)



# ---------------- Concept 14: Cannot Modify Nested Tuple ----------------

# Create a Nested Tuple
data = (
    (10, 20),
    (30, 40)
)

# The following is NOT allowed
# data[0][0] = 100

print(data)



# ---------------- Concept 15: Tuple Containing a List ----------------

# Create a Tuple containing a List
data = (
    (10, 20),
    [30, 40]
)

# Display the data
print(data)



# ---------------- Concept 16: Modify List Inside Nested Tuple ----------------

# Create a Tuple containing a List
data = (
    (10, 20),
    [30, 40]
)

# Modify the List
data[1].append(50)

# Display updated data
print(data)



# ---------------- Concept 17: Tuple Inside Tuple Inside Tuple ----------------

# Create a Three-Level Nested Tuple
data = (
    (
        (10, 20),
        (30, 40)
    ),
    (
        (50, 60),
        (70, 80)
    )
)

# Display the complete data
print(data)



# ---------------- Concept 18: Access Three-Level Nested Element ----------------

# Access the value 60
print(data[1][0][1])



# ---------------- Concept 19: Outer Tuple Length ----------------

# Create a Nested Tuple
data = (
    (10, 20, 30),
    (40, 50, 60)
)

# Find the number of Inner Tuples
print("Outer Length:", len(data))



# ---------------- Concept 20: Inner Tuple Length ----------------

# Find the length of the first Inner Tuple
print("Inner Length:", len(data[0]))



# ---------------- Concept 21: Student Records ----------------

# Create student records
students = (
    ("Aditya", 90),
    ("Rahul", 85),
    ("Aman", 95)
)

# Display student information
for name, marks in students:
    print(name, "-", marks)



# ---------------- Concept 22: Matrix ----------------

# Create a Matrix using Nested Tuples
matrix = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)

# Access the center value
print("Center Value:", matrix[1][1])



# ---------------- Concept 23: Coordinates ----------------

# Store multiple coordinates
points = (
    (10, 20),
    (30, 40),
    (50, 60)
)

# Display each coordinate
for x, y in points:
    print("X:", x, "Y:", y)