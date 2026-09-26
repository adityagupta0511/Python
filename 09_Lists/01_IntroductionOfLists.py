# ---------------- Python Introduction to Lists ----------------

"""
Definition:
-----------
A List is an ordered and mutable collection used to store multiple
values in a single variable.

Lists can store:
- Strings
- Integers
- Floats
- Boolean values
- Other Lists
- Different data types together

Lists are created using square brackets [].

Syntax:
-------
list_name = [value1, value2, value3]

Example:
--------
fruits = ["Apple", "Banana", "Mango"]

Important Points:
-----------------
1. Lists are ordered collections.
2. Lists are mutable, meaning elements can be changed.
3. Lists allow duplicate values.
4. Lists can store different data types.
5. Lists use Indexing and Slicing.
6. Lists can contain other Lists (Nested Lists).

"""

# ---------------- Concept 1: Creating a Basic List ----------------

# Create a List of fruits
fruits = ["Apple", "Banana", "Mango"]

# Display the List
print(fruits)



# ---------------- Concept 2: List of Integers ----------------

# Create a List containing numbers
numbers = [10, 20, 30, 40, 50]

# Display the List
print(numbers)



# ---------------- Concept 3: List of Strings ----------------

# Create a List containing programming languages
languages = ["Python", "Java", "C++", "JavaScript"]

# Display the List
print(languages)



# ---------------- Concept 4: List with Different Data Types ----------------

# Create a List with multiple data types
data = ["Aditya", 20, 95.5, True]

# Display the List
print(data)



# ---------------- Concept 5: Empty List ----------------

# Create an Empty List
items = []

# Display the Empty List
print(items)



# ---------------- Concept 6: Check List Data Type ----------------

# Create a List
numbers = [1, 2, 3]

# Check the data type
print(type(numbers))



# ---------------- Concept 7: List Allows Duplicate Values ----------------

# Create a List with duplicate values
numbers = [10, 20, 10, 30, 20]

# Display the List
print(numbers)



# ---------------- Concept 8: Lists Are Ordered ----------------

# Create an ordered List
colors = ["Red", "Green", "Blue"]

# Display elements in their original order
print(colors)



# ---------------- Concept 9: List Length ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango", "Orange"]

# Find the total number of elements
length = len(fruits)

# Display the length
print("Total Fruits:", length)



# ---------------- Concept 10: List Indexing ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Access the first element
print(fruits[0])

# Access the second element
print(fruits[1])

# Access the last element
print(fruits[-1])



# ---------------- Concept 11: List Slicing ----------------

# Create a List
numbers = [10, 20, 30, 40, 50]

# Extract elements from index 1 to 3
print(numbers[1:4])



# ---------------- Concept 12: Lists Are Mutable ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Change the second element
fruits[1] = "Orange"

# Display the updated List
print(fruits)



# ---------------- Concept 13: Add an Element to List ----------------

# Create a List
fruits = ["Apple", "Banana"]

# Add a new element at the end
fruits.append("Mango")

# Display the updated List
print(fruits)



# ---------------- Concept 14: Remove an Element from List ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Remove Banana from the List
fruits.remove("Banana")

# Display the updated List
print(fruits)



# ---------------- Concept 15: Nested List ----------------

# Create a List containing other Lists
students = [
    ["Aditya", 90],
    ["Rahul", 85],
    ["Aman", 95]
]

# Display the Nested List
print(students)



# ---------------- Concept 16: Access Nested List Elements ----------------

# Create a Nested List
students = [
    ["Aditya", 90],
    ["Rahul", 85]
]

# Access the first student's name
print(students[0][0])

# Access the second student's marks
print(students[1][1])



# ---------------- Concept 17: Create List Using list() ----------------

# Convert a String into a List of characters
characters = list("Python")

# Display the List
print(characters)



# ---------------- Concept 18: Create List from range() ----------------

# Convert range into a List
numbers = list(range(1, 6))

# Display the List
print(numbers)



# ---------------- Concept 19: Iterate Through a List ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Loop through each element
for fruit in fruits:
    # Display the current element
    print(fruit)



# ---------------- Concept 20: Check Element in List ----------------

# Create a List
fruits = ["Apple", "Banana", "Mango"]

# Check whether Mango exists
if "Mango" in fruits:
    print("Mango Found")
else:
    print("Mango Not Found")



# ---------------- Concept 21: List with User Input ----------------

# Create an Empty List
names = []

# Take first name from the user
name1 = input("Enter first name: ")

# Take second name from the user
name2 = input("Enter second name: ")

# Add names to the List
names.append(name1)
names.append(name2)

# Display the List
print("Names:", names)



# ---------------- Concept 22: Real-Life Example - Student Information ----------------

# Create a List containing student details
student = ["Aditya Gupta", 20, "Python", 90]

# Display student information
print("Name:", student[0])
print("Age:", student[1])
print("Course:", student[2])
print("Marks:", student[3])