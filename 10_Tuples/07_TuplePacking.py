# ---------------- Python Tuple Packing ----------------

"""
Definition:
-----------
Tuple Packing means storing multiple values into a single Tuple.

Syntax:
-------
tuple_name = value1, value2, value3

Important:
----------
The comma (,) creates the Tuple.
Parentheses () are optional.

Example:
--------
data = 10, 20, 30

Important Points:
-----------------
1. Tuple Packing combines multiple values into one Tuple.
2. Parentheses are optional.
3. The comma is what creates the Tuple.
4. Tuple Packing can store different data types.
5. Tuple Packing is often used with Tuple Unpacking.

"""


# ---------------- Concept 1: Pack Multiple Values ----------------

# Pack multiple values into a Tuple
numbers = 10, 20, 30

# Display the Tuple
print(numbers)

# Check the data type
print(type(numbers))



# ---------------- Concept 2: Packing with Parentheses ----------------

# Pack values using parentheses
numbers = (10, 20, 30)

# Display the Tuple
print(numbers)



# ---------------- Concept 3: Mixed Data Type Packing ----------------

# Pack different types of values
data = "Aditya", 21, 95.5, True

# Display the Tuple
print(data)



# ---------------- Concept 4: Student Information ----------------

# Pack student information
student = "Aditya", 21, "Python"

# Display the Tuple
print(student)



# ---------------- Concept 5: Single Value Tuple ----------------

# A comma is required
number = 10,

# Display the Tuple
print(number)

# Check the data type
print(type(number))



# ---------------- Concept 6: Single Value Without Comma ----------------

# Without a comma, this is an Integer
number = 10

# Display the data type
print(type(number))



# ---------------- Concept 7: Empty Tuple ----------------

# Create an Empty Tuple
empty_tuple = ()

# Display the Tuple
print(empty_tuple)



# ---------------- Concept 8: Pack Variable Values ----------------

# Create variables
name = "Aditya"
age = 21
course = "Python"

# Pack variables into a Tuple
student = name, age, course

# Display the Tuple
print(student)



# ---------------- Concept 9: Function Returning Multiple Values ----------------

# Create a Function
def get_student():
    name = "Aditya"
    age = 21

    # Python automatically packs these values into a Tuple
    return name, age


# Store returned values
result = get_student()

# Display the result
print(result)

# Check the data type
print(type(result))



# ---------------- Concept 10: Pack Remaining Values ----------------

# Create values
a = 10
b = 20
c = 30
d = 40

# Pack all values
numbers = a, b, c, d

# Display the Tuple
print(numbers)



# ---------------- Concept 11: Pack Values During Iteration ----------------

# Create two Lists
names = ["Aditya", "Rahul", "Aman"]
marks = [90, 85, 95]

# zip() creates pairs
for item in zip(names, marks):

    # Each item is a packed Tuple
    print(item)



# ---------------- Concept 12: Dictionary items() ----------------

# Create a Dictionary
student = {
    "name": "Aditya",
    "age": 21
}

# items() provides key-value Tuples
for item in student.items():

    # Display the Tuple
    print(item)



# ---------------- Concept 13: Coordinate Packing ----------------

# Pack X and Y coordinates
x = 10
y = 20

# Create a coordinate Tuple
point = x, y

# Display the Tuple
print("Point:", point)



# ---------------- Concept 14: RGB Color Packing ----------------

# Create color values
red = 255
green = 128
blue = 0

# Pack RGB values
color = red, green, blue

# Display color
print("RGB Color:", color)



# ---------------- Concept 15: Product Information ----------------

# Create product information
product_name = "Laptop"
price = 50000
quantity = 2

# Pack product data
product = product_name, price, quantity

# Display product information
print("Product:", product)