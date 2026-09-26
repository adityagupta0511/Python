# ---------------- Python Creating Lists ----------------

"""
Definition:
-----------
Creating Lists means storing multiple values inside a single variable
using square brackets [] or the list() constructor.

A List is:
- Ordered
- Mutable
- Allows Duplicate Values
- Can Store Different Data Types

Syntax:
-------
list_name = [value1, value2, value3]
            or
list_name = list(iterable)

Important Points:
-----------------
1. Lists are created using square brackets [].
2. list() can create a List from an iterable.
3. Lists can contain different data types.
4. Lists can be Empty.
5. Lists can contain duplicate values.
6. Lists can contain other Lists.

"""


# ---------------- Concept 1: Create a Basic List ----------------

# Create a List using square brackets
fruits = ["Apple", "Banana", "Mango"]

# Display the List
print(fruits)



# ---------------- Concept 2: Create a List of Numbers ----------------

# Create a List containing Integers
numbers = [10, 20, 30, 40, 50]

# Display the List
print(numbers)



# ---------------- Concept 3: Create a List of Strings ----------------

# Create a List containing Strings
languages = ["Python", "Java", "C++"]

# Display the List
print(languages)



# ---------------- Concept 4: Create a List of Floats ----------------

# Create a List containing Float values
prices = [99.5, 150.75, 200.0]

# Display the List
print(prices)



# ---------------- Concept 5: Create a List of Boolean Values ----------------

# Create a List containing Boolean values
values = [True, False, True]

# Display the List
print(values)



# ---------------- Concept 6: Create a Mixed Data Type List ----------------

# Create a List containing different data types
student = ["Aditya", 20, 90.5, True]

# Display the List
print(student)



# ---------------- Concept 7: Create an Empty List ----------------

# Create an Empty List
items = []

# Display the Empty List
print(items)



# ---------------- Concept 8: Create List Using list() ----------------

# Convert a String into a List of characters
characters = list("Python")

# Display the List
print(characters)



# ---------------- Concept 9: Create List from Tuple ----------------

# Create a Tuple
data = ("Python", "Java", "C++")

# Convert Tuple into a List
languages = list(data)

# Display the List
print(languages)



# ---------------- Concept 10: Create List Using range() ----------------

# Convert range into a List
numbers = list(range(1, 11))

# Display the List
print(numbers)



# ---------------- Concept 11: Create List with Duplicate Values ----------------

# Create a List containing duplicates
numbers = [10, 20, 10, 30, 20]

# Display the List
print(numbers)



# ---------------- Concept 12: Create a Nested List ----------------

# Create a List containing other Lists
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

# Display the Nested List
print(matrix)



# ---------------- Concept 13: Create List from User Input ----------------

# Take values separated by spaces
values = input("Enter values separated by spaces: ").split()

# Store values directly in a List
print(values)



# ---------------- Concept 14: Create Integer List from User Input ----------------

# Take values separated by spaces
values = input("Enter numbers separated by spaces: ").split()

# Convert every value to Integer
numbers = list(map(int, values))

# Display the Integer List
print(numbers)



# ---------------- Concept 15: Create List Using a Loop ----------------

# Create an Empty List
numbers = []

# Add numbers from 1 to 5
for number in range(1, 6):
    numbers.append(number)

# Display the List
print(numbers)



# ---------------- Concept 16: Create List Using List Comprehension ----------------

# Create numbers from 1 to 5
numbers = [number for number in range(1, 6)]

# Display the List
print(numbers)



# ---------------- Concept 17: Create List of Even Numbers ----------------

# Create Even Numbers from 1 to 10
even_numbers = [number for number in range(1, 11) if number % 2 == 0]

# Display the List
print(even_numbers)



# ---------------- Concept 18: Create List by Repeating Values ----------------

# Repeat the value 0 five times
numbers = [0] * 5

# Display the List
print(numbers)



# ---------------- Concept 19: Create List of Characters ----------------

# Store a String
text = "Python"

# Convert String into characters
characters = []

# Add each character to the List
for character in text:
    characters.append(character)

# Display the List
print(characters)



# ---------------- Concept 20: Create List from Another List ----------------

# Create the original List
numbers = [10, 20, 30]

# Create a copy using list()
new_numbers = list(numbers)

# Display the new List
print(new_numbers)



# ---------------- Concept 21: Check List Type ----------------

# Create a List
data = ["Python", 10, True]

# Check the data type
print(type(data))



# ---------------- Concept 22: Real-Life Example - Shopping List ----------------

# Create a Shopping List
shopping_list = [
    "Milk",
    "Bread",
    "Eggs",
    "Fruits"
]

# Display the Shopping List
print("Shopping List:", shopping_list)