# ---------------- Python Tuples ----------------

"""
Definition:
-----------
A Tuple is an ordered collection of elements in Python.

Tuples are similar to Lists, but there is one major difference:

List  -> Mutable (can be changed)
Tuple -> Immutable (cannot be changed after creation)

Example:
--------
numbers = (10, 20, 30)

Important Points:
-----------------
1. Tuples are Ordered.
2. Tuples can contain Duplicate values.
3. Tuples are Immutable.
4. Tuples can store different data types.
5. Tuple elements are accessed using Indexing.
6. Tuples are usually created using Parentheses ().

"""



# ---------------- Concept 1: Basic Tuple ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Display the Tuple
print(numbers)



# ---------------- Concept 2: Tuple with Strings ----------------

# Create a Tuple containing Strings
fruits = ("Apple", "Banana", "Mango")

# Display the Tuple
print(fruits)



# ---------------- Concept 3: Tuple with Different Data Types ----------------

# Create a Tuple with different data types
data = ("Aditya", 21, 95.5, True)

# Display the Tuple
print(data)



# ---------------- Concept 4: Ordered ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Elements maintain their order
print(numbers[0])
print(numbers[1])
print(numbers[2])



# ---------------- Concept 5: Allows Duplicate Values ----------------

# Create a Tuple with duplicate values
numbers = (10, 20, 10, 30, 10)

# Display the Tuple
print(numbers)



# ---------------- Concept 6: Immutable ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Tuples cannot be modified
# numbers[0] = 100

# The above code would cause an error

print(numbers)



# ---------------- Concept 7: Positive Indexing ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango")

# Access the first element
print(fruits[0])

# Access the second element
print(fruits[1])

# Access the third element
print(fruits[2])



# ---------------- Concept 8: Negative Indexing ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango")

# Access the last element
print(fruits[-1])

# Access the second-last element
print(fruits[-2])



# ---------------- Concept 9: Correct Single Element Tuple ----------------

# A comma is required for a single-element Tuple
number = (10,)

# Display the value
print(number)

# Check the data type
print(type(number))



# ---------------- Concept 10: Incorrect Single Element Tuple ----------------

# Without a comma, this is an Integer
number = (10)

# Display the data type
print(type(number))



# ---------------- Concept 11: Creating an Empty Tuple ----------------

# Create an Empty Tuple
empty_tuple = ()

# Display the Tuple
print(empty_tuple)

# Check the data type
print(type(empty_tuple))



# ---------------- Concept 12: Tuple Packing ----------------

# Parentheses are optional in Tuple Packing
numbers = 10, 20, 30

# Display the Tuple
print(numbers)

# Check the data type
print(type(numbers))



# ---------------- Concept 13: Basic Tuple Unpacking ----------------

# Create a Tuple
student = ("Aditya", 21, "Python")

# Unpack Tuple values
name, age, course = student

# Display values
print(name)
print(age)
print(course)



# ---------------- Concept 14: Swap Variables Using Tuple Unpacking ----------------

# Create variables
a = 10
b = 20

# Swap values
a, b = b, a

# Display swapped values
print("a =", a)
print("b =", b)



# ---------------- Concept 15: Finding Tuple Length ----------------

# Create a Tuple
numbers = (10, 20, 30, 40, 50)

# Find the total number of elements
length = len(numbers)

# Display the length
print("Length:", length)



# ---------------- Concept 16: Check Element Using in ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango")

# Check whether Banana exists
print("Banana" in fruits)

# Check whether Orange exists
print("Orange" in fruits)



# ---------------- Concept 17: Check Element Using not in ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango")

# Check whether Orange does not exist
print("Orange" not in fruits)



# ---------------- Concept 18: Using for Loop ----------------

# Create a Tuple
numbers = (10, 20, 30, 40)

# Loop through each element
for number in numbers:
    print(number)



# ---------------- Concept 19: Using while Loop ----------------

# Create a Tuple
numbers = (10, 20, 30, 40)

# Start Index
index = 0

# Loop through the Tuple
while index < len(numbers):

    # Display current element
    print(numbers[index])

    # Update Index
    index += 1



# ---------------- Concept 20: Tuple Inside a Tuple ----------------

# Create a Nested Tuple
data = (
    (1, 2, 3),
    (4, 5, 6)
)

# Display the Nested Tuple
print(data)



# ---------------- Concept 21: Access Nested Tuple Elements ----------------

# Create a Nested Tuple
data = (
    (10, 20),
    (30, 40)
)

# Access the value 20
print(data[0][1])

# Access the value 40
print(data[1][1])



# ---------------- Concept 22: Tuple Containing a List ----------------

# Create a Tuple containing a List
data = (10, [20, 30], 40)

# The Tuple itself cannot be changed
# But the List inside it can be modified

# Add an element to the inner List
data[1].append(50)

# Display the Tuple
print(data)



# ---------------- Concept 23: Student Information ----------------

# Store fixed student information
student = ("Aditya", 21, "Computer Science")

# Display student details
print("Name:", student[0])
print("Age:", student[1])
print("Course:", student[2])



# ---------------- Concept 24: RGB Color ----------------

# Store RGB values
red_color = (255, 0, 0)

# Display the color values
print("Red RGB:", red_color)



# ---------------- Concept 25: Coordinates ----------------

# Store location coordinates
point = (10, 20)

# Unpack coordinates
x, y = point

# Display coordinates
print("X:", x)
print("Y:", y)



# ---------------- Concept 26: List vs Tuple ----------------

# Create a List
my_list = [10, 20, 30]

# Lists can be modified
my_list[0] = 100

# Display List
print("List:", my_list)


# Create a Tuple
my_tuple = (10, 20, 30)

# Tuples cannot be modified
# my_tuple[0] = 100

# Display Tuple
print("Tuple:", my_tuple)