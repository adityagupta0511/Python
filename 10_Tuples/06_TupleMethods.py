# ---------------- Python Tuple Methods ----------------

"""
Tuple Methods:
--------------
Python Tuples have only two built-in methods:

1. count()
2. index()

Why only two methods?
---------------------
Tuples are Immutable, so methods that modify data such as
append(), remove(), sort(), and reverse() are not available.

Important Points:
-----------------
1. count() counts how many times a value appears.
2. index() returns the Index of the first occurrence of a value.
3. index() raises ValueError if the value is not found.

"""


# ---------------- Concept 1: Basic count() ----------------

# Create a Tuple
numbers = (10, 20, 10, 30, 10, 40)

# Count how many times 10 appears
result = numbers.count(10)

# Display the result
print("Count of 10:", result)



# ---------------- Concept 2: Count a Value That Appears Once ----------------

# Create a Tuple
numbers = (10, 20, 30, 40)

# Count 20
result = numbers.count(20)

# Display result
print("Count of 20:", result)



# ---------------- Concept 3: Count a Value That Does Not Exist ----------------

# Create a Tuple
numbers = (10, 20, 30, 40)

# Count a value that does not exist
result = numbers.count(100)

# Display result
print("Count of 100:", result)



# ---------------- Concept 4: Count Strings ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Apple", "Mango", "Apple")

# Count Apple
result = fruits.count("Apple")

# Display result
print("Count of Apple:", result)



# ---------------- Concept 5: Count Boolean Values ----------------

# Create a Tuple
values = (True, False, True, True, False)

# Count True
print("Count of True:", values.count(True))

# Count False
print("Count of False:", values.count(False))



# ---------------- Concept 6: Basic index() ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango", "Orange")

# Find the Index of Mango
result = fruits.index("Mango")

# Display result
print("Index of Mango:", result)



# ---------------- Concept 7: index() with Numbers ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Find Index of 30
result = numbers.index(30)

# Display result
print("Index of 30:", result)



# ---------------- Concept 8: index() with Duplicate Values ----------------

# Create a Tuple
numbers = (10, 20, 30, 20, 40, 20)

# index() returns the first occurrence
result = numbers.index(20)

# Display result
print("First Index of 20:", result)



# ---------------- Concept 9: Search from a Specific Index ----------------

# Create a Tuple
numbers = (10, 20, 30, 20, 40, 20)

# Find 20 starting from Index 2
result = numbers.index(20, 2)

# Display result
print("Index of 20 after Index 2:", result)



# ---------------- Concept 10: Search Between Start and Stop ----------------

# Create a Tuple
numbers = (10, 20, 30, 20, 40, 20)

# Search for 20 from Index 2 to before Index 5
result = numbers.index(20, 2, 5)

# Display result
print("Index of 20:", result)



# ---------------- Concept 11: index() Raises ValueError ----------------

# Create a Tuple
numbers = (10, 20, 30)

# The following code would cause an error
# numbers.index(100)

# Error:
# ValueError: tuple.index(x): x not in tuple



# ---------------- Concept 12: Safe index() Using try-except ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Value to search
value = 100

# Try to find the Index
try:
    position = numbers.index(value)
    print("Index:", position)

# Handle the error if value does not exist
except ValueError:
    print("Value not found")



# ---------------- Concept 13: Check and Find Value ----------------

# Create a Tuple
numbers = (10, 20, 30, 20, 40)

# Value to search
value = 20

# Count occurrences
count = numbers.count(value)

# Find the first Index
position = numbers.index(value)

# Display results
print("Value:", value)
print("Count:", count)
print("First Index:", position)



# ---------------- Concept 14: Count User Value ----------------

# Create a Tuple
numbers = (10, 20, 30, 20, 40, 20)

# Take a value from the user
value = int(input("Enter a number to count: "))

# Count the value
result = numbers.count(value)

# Display result
print("Count:", result)



# ---------------- Concept 15: Find User Value Index ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Take value from the user
value = int(input("Enter a number to find: "))

# Check whether the value exists
if value in numbers:

    # Find and display the Index
    print("Index:", numbers.index(value))

else:
    print("Value not found")



# ---------------- Concept 16: Compare count() and index() ----------------

# Create a Tuple
numbers = (10, 20, 30, 20, 40, 20)

# Count occurrences of 20
print("Count:", numbers.count(20))

# Find the first occurrence of 20
print("First Index:", numbers.index(20))



# ---------------- Concept 17: Count Student Attendance ----------------

# Create attendance records
attendance = (
    "Present",
    "Absent",
    "Present",
    "Present",
    "Absent",
    "Present"
)

# Count Present students
present_count = attendance.count("Present")

# Count Absent students
absent_count = attendance.count("Absent")

# Display attendance
print("Present:", present_count)
print("Absent:", absent_count)



# ---------------- Concept 18: Find Product Position ----------------

# Create a Tuple of products
products = (
    "Laptop",
    "Mouse",
    "Keyboard",
    "Monitor"
)

# Find the position of Keyboard
position = products.index("Keyboard")

# Display result
print("Keyboard Position:", position)



# ---------------- Concept 19: Count Votes ----------------

# Create voting results
votes = (
    "A",
    "B",
    "A",
    "C",
    "A",
    "B",
    "C",
    "A"
)

# Count votes for each candidate
print("Votes for A:", votes.count("A"))
print("Votes for B:", votes.count("B"))
print("Votes for C:", votes.count("C"))