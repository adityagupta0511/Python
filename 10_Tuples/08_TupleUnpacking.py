# ---------------- Python Tuple Unpacking ----------------

"""
Definition:
-----------
Tuple Unpacking means assigning Tuple elements to multiple variables.

Syntax:
-------
variable1, variable2, variable3 = tuple_name

Example:
--------
student = ("Aditya", 21, "Python")

name, age, course = student

Important Points:
-----------------
1. The number of variables should usually match the number of Tuple elements.
2. Values are assigned from left to right.
3. * can be used to collect multiple remaining values.
4. _ is commonly used to ignore unwanted values.
5. Tuple Unpacking is useful for swapping variables.

"""


# ---------------- Concept 1: Unpack Three Values ----------------

# Create a Tuple
student = ("Aditya", 21, "Python")

# Unpack Tuple values into variables
name, age, course = student

# Display values
print("Name:", name)
print("Age:", age)
print("Course:", course)



# ---------------- Concept 2: Unpack Numbers ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Unpack values
a, b, c = numbers

# Display values
print(a)
print(b)
print(c)



# ---------------- Concept 3: Mixed Data Types ----------------

# Create a Tuple
data = ("Aditya", 21, 95.5, True)

# Unpack values
name, age, marks, is_student = data

# Display values
print(name)
print(age)
print(marks)
print(is_student)



# ---------------- Concept 4: Correct Number of Variables ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Three variables for three values
a, b, c = numbers

print(a, b, c)



# ---------------- Concept 5: Too Few Variables ----------------

# Create a Tuple
numbers = (10, 20, 30)

# This causes an error
# a, b = numbers

# Error:
# ValueError: too many values to unpack



# ---------------- Concept 6: Too Many Variables ----------------

# Create a Tuple
numbers = (10, 20)

# This causes an error
# a, b, c = numbers

# Error:
# ValueError: not enough values to unpack



# ---------------- Concept 7: Collect Remaining Values ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# First value goes to a
# Remaining values go to remaining
a, *remaining = numbers

# Display values
print("First:", a)
print("Remaining:", remaining)



# ---------------- Concept 8: Collect Middle Values ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# First value -> first
# Last value -> last
# Middle values -> middle
first, *middle, last = numbers

# Display values
print("First:", first)
print("Middle:", middle)
print("Last:", last)



# ---------------- Concept 9: Collect First Values ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# First four values -> beginning
# Last value -> last
*beginning, last = numbers

# Display values
print("Beginning:", beginning)
print("Last:", last)



# ---------------- Concept 10: Starred Values Become a List ----------------

# Create a Tuple
numbers = (10, 20, 30, 40)

# Unpack values
first, *remaining = numbers

# Display the values
print(first)
print(remaining)

# Check data type
print(type(remaining))



# ---------------- Concept 11: Ignore One Value ----------------

# Create a Tuple
student = ("Aditya", 21, "Python")

# Ignore age
name, _, course = student

# Display required values
print("Name:", name)
print("Course:", course)



# ---------------- Concept 12: Ignore Multiple Values ----------------

# Create a Tuple
data = ("Aditya", 21, "Python", 95)

# Ignore unwanted values
name, _, course, _ = data

# Display required values
print("Name:", name)
print("Course:", course)



# ---------------- Concept 13: Swap Two Variables ----------------

# Create variables
a = 10
b = 20

# Swap values using Tuple Packing and Unpacking
a, b = b, a

# Display swapped values
print("a =", a)
print("b =", b)



# ---------------- Concept 14: Swap Three Variables ----------------

# Create variables
a = 10
b = 20
c = 30

# Rotate values
a, b, c = c, a, b

# Display values
print("a =", a)
print("b =", b)
print("c =", c)



# ---------------- Concept 15: Function Returning Multiple Values ----------------

# Create a Function
def get_student():
    return "Aditya", 21


# Unpack returned Tuple
name, age = get_student()

# Display values
print("Name:", name)
print("Age:", age)



# ---------------- Concept 16: Return Multiple Calculations ----------------

# Create a Function
def calculate(a, b):

    # Return multiple values
    return a + b, a - b, a * b


# Unpack returned values
addition, subtraction, multiplication = calculate(10, 5)

# Display results
print("Addition:", addition)
print("Subtraction:", subtraction)
print("Multiplication:", multiplication)



# ---------------- Concept 17: Unpack Tuples in a Loop ----------------

# Create a Tuple containing student records
students = (
    ("Aditya", 90),
    ("Rahul", 85),
    ("Aman", 95)
)

# Unpack each student Tuple
for name, marks in students:

    # Display student information
    print(name, "-", marks)



# ---------------- Concept 18: Index and Value ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango")

# enumerate() returns Index and Value
for index, fruit in enumerate(fruits):

    # Display values
    print(index, fruit)



# ---------------- Concept 19: Unpack Two Lists ----------------

# Create Lists
names = ["Aditya", "Rahul", "Aman"]
marks = [90, 85, 95]

# zip() combines values into Tuples
for name, mark in zip(names, marks):

    # Display values
    print(name, ":", mark)



# ---------------- Concept 20: Basic Nested Unpacking ----------------

# Create a Nested Tuple
student = ("Aditya", (21, "Python"))

# Unpack nested values
name, (age, course) = student

# Display values
print("Name:", name)
print("Age:", age)
print("Course:", course)



# ---------------- Concept 21: Coordinates ----------------

# Create coordinate Tuple
point = (10, 20)

# Unpack coordinates
x, y = point

# Display coordinates
print("X:", x)
print("Y:", y)



# ---------------- Concept 22: RGB Color ----------------

# Create RGB Tuple
color = (255, 128, 0)

# Unpack RGB values
red, green, blue = color

# Display values
print("Red:", red)
print("Green:", green)
print("Blue:", blue)



# ---------------- Concept 23: Student Result ----------------

# Create student result Tuple
result = ("Aditya", 95, "A")

# Unpack result
name, marks, grade = result

# Display result
print("Name:", name)
print("Marks:", marks)
print("Grade:", grade)