# ---------------- Python Creating Tuples ----------------

"""
Definition:
-----------
Creating Tuples means creating an ordered collection of elements
using parentheses () or Tuple Packing.

Important Points:
-----------------
1. Tuples are usually created using parentheses ().
2. Parentheses are optional in Tuple Packing.
3. A single-element Tuple requires a comma.
4. Tuples can contain different data types.
5. Tuples can contain duplicate values.
6. Tuples can contain other collections such as Lists and Tuples.

"""


# ---------------- Concept 1: Tuple with Numbers ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Display the Tuple
print(numbers)



# ---------------- Concept 2: Tuple with Strings ----------------

# Create a Tuple containing Strings
fruits = ("Apple", "Banana", "Mango")

# Display the Tuple
print(fruits)



# ---------------- Concept 3: Creating an Empty Tuple ----------------

# Create an Empty Tuple
empty_tuple = ()

# Display the Tuple
print(empty_tuple)

# Check the data type
print(type(empty_tuple))



# ---------------- Concept 4: Correct Single Element Tuple ----------------

# A comma is necessary for a single-element Tuple
number = (10,)

# Display the Tuple
print(number)

# Check the data type
print(type(number))



# ---------------- Concept 5: Single String Tuple ----------------

# Create a single-element Tuple
fruit = ("Apple",)

# Display the Tuple
print(fruit)



# ---------------- Concept 6: Incorrect Single Element Tuple ----------------

# Without a comma, this is NOT a Tuple
number = (10)

# Display the value
print(number)

# Check the data type
print(type(number))



# ---------------- Concept 7: Mixed Data Type Tuple ----------------

# Create a Tuple with different data types
data = ("Aditya", 21, 95.5, True)

# Display the Tuple
print(data)



# ---------------- Concept 8: Tuple with Integer, String, and Boolean ----------------

# Create a Tuple
information = (100, "Python", False)

# Display the Tuple
print(information)



# ---------------- Concept 9: Duplicate Values ----------------

# Create a Tuple with duplicate values
numbers = (10, 20, 10, 30, 10)

# Display the Tuple
print(numbers)



# ---------------- Concept 10: Tuple Packing ----------------

# Create a Tuple without parentheses
numbers = 10, 20, 30

# Display the Tuple
print(numbers)

# Check the data type
print(type(numbers))



# ---------------- Concept 11: Tuple Packing with Strings ----------------

# Create a Tuple
fruits = "Apple", "Banana", "Mango"

# Display the Tuple
print(fruits)



# ---------------- Concept 12: Create Tuple from a List ----------------

# Create a List
numbers_list = [10, 20, 30]

# Convert List into a Tuple
numbers_tuple = tuple(numbers_list)

# Display the Tuple
print(numbers_tuple)



# ---------------- Concept 13: Create Tuple from a String ----------------

# Create a String
text = "Python"

# Convert String into a Tuple
characters = tuple(text)

# Display the Tuple
print(characters)



# ---------------- Concept 14: Create Tuple from range() ----------------

# Create a Tuple using range()
numbers = tuple(range(1, 6))

# Display the Tuple
print(numbers)



# ---------------- Concept 15: Basic Nested Tuple ----------------

# Create a Nested Tuple
data = (
    (1, 2, 3),
    (4, 5, 6)
)

# Display the Nested Tuple
print(data)



# ---------------- Concept 16: Tuple Inside a Tuple ----------------

# Create student records
students = (
    ("Aditya", 90),
    ("Rahul", 85),
    ("Aman", 95)
)

# Display student records
print(students)



# ---------------- Concept 17: Tuple with a List ----------------

# Create a Tuple containing a List
data = (10, [20, 30], 40)

# Display the Tuple
print(data)



# ---------------- Concept 18: Modify List Inside a Tuple ----------------

# Create a Tuple containing a List
data = (10, [20, 30], 40)

# Modify the inner List
data[1].append(50)

# Display the Tuple
print(data)



# ---------------- Concept 19: Create Tuple from User Input ----------------

# Take values from the user
values = input("Enter values separated by spaces: ").split()

# Convert List into Tuple
data = tuple(values)

# Display the Tuple
print("Tuple:", data)



# ---------------- Concept 20: Create Integer Tuple from User Input ----------------

# Take numbers from the user
values = input("Enter numbers separated by spaces: ").split()

# Convert String values into Integers
numbers = tuple(map(int, values))

# Display the Tuple
print("Tuple:", numbers)



# ---------------- Concept 21: Student Information ----------------

# Create a Tuple for fixed student information
student = ("Aditya", 21, "Computer Science")

# Display student information
print("Name:", student[0])
print("Age:", student[1])
print("Course:", student[2])



# ---------------- Concept 22: RGB Color ----------------

# Create a Tuple for RGB values
red = (255, 0, 0)

# Display RGB values
print("Red Color:", red)



# ---------------- Concept 23: Coordinate Point ----------------

# Create a Tuple for coordinates
point = (10, 20)

# Display coordinates
print("Point:", point)



# ---------------- Concept 24: Days of the Week ----------------

# Create a Tuple of fixed values
days = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
)

# Display days
print(days)