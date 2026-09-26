# ---------------- Python List Copying ----------------

"""
Definition:
-----------
Copying a List means creating another List with the same elements.

Important:
----------
In Python, simply assigning one List to another variable does NOT
create a real copy. Both variables refer to the same List.

Common Ways to Copy a List:
---------------------------
1. copy()
2. Slicing [:]
3. list()
4. copy module (for deep copying)

Important Points:
-----------------
1. list2 = list1 creates a reference, not a copy.
2. list.copy() creates a shallow copy.
3. list[:] creates a shallow copy.
4. list(list1) creates a shallow copy.
5. Nested Lists require special attention.
6. deepcopy() creates a completely independent copy.

"""


# ---------------- Concept 1: List Assignment ----------------

# Create the original List
list1 = [10, 20, 30]

# Create another reference to the same List
list2 = list1

# Modify list2
list2.append(40)

# Both Lists are affected
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 2: Check Memory Identity ----------------

# Create a List
list1 = [10, 20, 30]

# Assign the same List to another variable
list2 = list1

# Check whether both variables refer to the same object
print(list1 is list2)



# ---------------- Concept 3: Basic copy() ----------------

# Create the original List
list1 = [10, 20, 30]

# Create a shallow copy
list2 = list1.copy()

# Display both Lists
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 4: Modify Copied List ----------------

# Create the original List
list1 = [10, 20, 30]

# Create an independent shallow copy
list2 = list1.copy()

# Modify the copied List
list2.append(40)

# Original List remains unchanged
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 5: Check Identity After copy() ----------------

# Create the original List
list1 = [10, 20, 30]

# Create a copy
list2 = list1.copy()

# Both variables refer to different List objects
print(list1 is list2)



# ---------------- Concept 6: Copy Using Slicing ----------------

# Create the original List
list1 = [10, 20, 30]

# Copy the entire List
list2 = list1[:]

# Display the copied List
print(list2)



# ---------------- Concept 7: Modify Sliced Copy ----------------

# Create the original List
list1 = [10, 20, 30]

# Create a copy using slicing
list2 = list1[:]

# Modify the copied List
list2.append(40)

# Original List remains unchanged
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 8: Copy Using list() ----------------

# Create the original List
list1 = [10, 20, 30]

# Create a copy using list()
list2 = list(list1)

# Display the copied List
print(list2)



# ---------------- Concept 9: Modify list() Copy ----------------

# Create the original List
list1 = [10, 20, 30]

# Create a new List
list2 = list(list1)

# Modify the copied List
list2.append(40)

# Original List remains unchanged
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 10: Copy Using List Comprehension ----------------

# Create the original List
list1 = [10, 20, 30]

# Create a copy using List Comprehension
list2 = [item for item in list1]

# Display the copied List
print(list2)



# ---------------- Concept 11: Understanding Shallow Copy ----------------

# Create a Nested List
list1 = [[1, 2], [3, 4]]

# Create a shallow copy
list2 = list1.copy()

# Modify a Nested List inside list2
list2[0][0] = 100

# Both Lists are affected because nested objects are shared
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 12: Shallow Copy Creates New Outer List ----------------

# Create a Nested List
list1 = [[1, 2], [3, 4]]

# Create a shallow copy
list2 = list1.copy()

# Add a new List to list2
list2.append([5, 6])

# Original outer List remains unchanged
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 13: Basic deepcopy() ----------------

# Import the copy module
import copy

# Create a Nested List
list1 = [[1, 2], [3, 4]]

# Create a Deep Copy
list2 = copy.deepcopy(list1)

# Modify nested data in the copied List
list2[0][0] = 100

# Original List remains unchanged
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 14: Shallow Copy vs Deep Copy ----------------

# Import the copy module
import copy

# Create a Nested List
original = [[10, 20], [30, 40]]

# Create a shallow copy
shallow_copy = original.copy()

# Create a deep copy
deep_copy = copy.deepcopy(original)

# Modify nested List in shallow copy
shallow_copy[0][0] = 100

# Original changes because of shallow copy
print("Original after shallow copy:", original)

# Modify nested List in deep copy
deep_copy[1][1] = 400

# Deep copy remains independent
print("Deep Copy:", deep_copy)



# ---------------- Concept 15: copy.copy() ----------------

# Import the copy module
import copy

# Create a List
list1 = [10, 20, 30]

# Create a shallow copy
list2 = copy.copy(list1)

# Modify copied List
list2.append(40)

# Display both Lists
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 16: Compare Values Using == ----------------

# Create two Lists
list1 = [10, 20, 30]
list2 = list1.copy()

# Check whether values are equal
print(list1 == list2)



# ---------------- Concept 17: Compare Objects Using is ----------------

# Create two Lists
list1 = [10, 20, 30]
list2 = list1.copy()

# Check whether both are the same object
print(list1 is list2)



# ---------------- Concept 18: Copy User Input List ----------------

# Take values from the user
list1 = input("Enter values separated by spaces: ").split()

# Create a copy
list2 = list1.copy()

# Display both Lists
print("Original List:", list1)
print("Copied List:", list2)



# ---------------- Concept 19: Backup a To-Do List ----------------

# Create the original To-Do List
tasks = ["Study Python", "Exercise", "Read Book"]

# Create a backup copy
backup_tasks = tasks.copy()

# Add a new task to the original List
tasks.append("Practice Coding")

# Display both Lists
print("Current Tasks:", tasks)
print("Backup Tasks:", backup_tasks)



# ---------------- Concept 20: Shopping Cart Copy ----------------

# Create a Shopping Cart
cart = ["Laptop", "Mouse", "Keyboard"]

# Create a copy before making changes
backup_cart = cart[:]

# Remove an item from the current cart
cart.remove("Mouse")

# Display both Lists
print("Current Cart:", cart)
print("Backup Cart:", backup_cart)



# ---------------- Concept 21: Student Data Deep Copy ----------------

# Import the copy module
import copy

# Create Nested Student Data
students = [
    ["Aditya", [90, 85]],
    ["Rahul", [80, 75]]
]

# Create a Deep Copy
students_backup = copy.deepcopy(students)

# Modify marks in the copied data
students_backup[0][1][0] = 100

# Original data remains unchanged
print("Original:", students)
print("Backup:", students_backup)