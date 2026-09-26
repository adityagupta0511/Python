# ---------------- copy Module ----------------

"""
Definition:
-----------
The copy module is a Python Standard Library module used to create copies
of objects. It provides functions for shallow copying and deep copying.

Syntax:
-------
import copy

copy.copy(object)
copy.deepcopy(object)

Examples:
---------
import copy

original = [10, 20, 30]

shallow = copy.copy(original)
deep = copy.deepcopy(original)

Logic:
------
Step 1: Import the copy module.
Step 2: Create the original object.
Step 3: Use copy.copy() to create a shallow copy.
Step 4: Use copy.deepcopy() to create a deep copy.
Step 5: Modify the copies and observe whether the original object changes.

Important Points:
-----------------
1. copy is a Python Standard Library module.
2. copy.copy() creates a shallow copy.
3. copy.deepcopy() creates a deep copy.
4. Shallow copy copies the outer object but shares nested objects.
5. Deep copy recursively copies nested objects.
6. Assignment (=) creates a reference, not a copy.
7. copy.copy() and copy.deepcopy() are especially useful with mutable objects.
8. Deep copy can require more memory and processing than shallow copy.
"""


# ---------------- Concept 1: Importing the copy Module ----------------

import copy

numbers = [10, 20, 30]

# Create a shallow copy
new_numbers = copy.copy(numbers)

print("Original:", numbers)
print("Copy:", new_numbers)



# ---------------- Concept 2: copy.copy() ----------------

import copy

numbers = [10, 20, 30]

# Create a shallow copy
new_numbers = copy.copy(numbers)

# Modify the copied list
new_numbers.append(40)

print("Original:", numbers)
print("Copy:", new_numbers)

# The outer objects are different
print("Same object:", numbers is new_numbers)



# ---------------- Concept 3: copy.deepcopy() ----------------

import copy

numbers = [[10, 20], [30, 40]]

# Create a deep copy
new_numbers = copy.deepcopy(numbers)

# Modify a nested list
new_numbers[0].append(50)

print("Original:", numbers)
print("Deep Copy:", new_numbers)

# Nested objects are also different
print("Same nested object:", numbers[0] is new_numbers[0])



# ---------------- Concept 4: copy.copy() with Nested Objects ----------------

import copy

original = [[10, 20], [30, 40]]

# Create a shallow copy
shallow = copy.copy(original)

# Modify the nested list
shallow[0].append(50)

print("Original:", original)
print("Shallow Copy:", shallow)

# Nested object is shared
print("Same nested object:", original[0] is shallow[0])



# ---------------- Concept 5: copy.deepcopy() with Nested Objects ----------------

import copy

original = [[10, 20], [30, 40]]

# Create a deep copy
deep = copy.deepcopy(original)

# Modify the nested list
deep[0].append(50)

print("Original:", original)
print("Deep Copy:", deep)

# Nested object is independent
print("Same nested object:", original[0] is deep[0])



# ---------------- Concept 6: Copying a Dictionary ----------------

import copy

student = {
    "name": "Aditya",
    "marks": [80, 90, 95]
}

# Create a shallow copy
shallow = copy.copy(student)

# Modify the nested list
shallow["marks"].append(100)

print("Original:", student)
print("Shallow Copy:", shallow)



# ---------------- Concept 7: Deep Copying a Dictionary ----------------

import copy

student = {
    "name": "Aditya",
    "marks": [80, 90, 95]
}

# Create a deep copy
deep = copy.deepcopy(student)

# Modify the nested list
deep["marks"].append(100)

print("Original:", student)
print("Deep Copy:", deep)



# ---------------- Concept 8: Assignment vs copy.copy() ----------------

import copy

original = [10, 20, 30]

# Assignment creates another reference
reference = original

# copy.copy() creates a new outer object
shallow = copy.copy(original)

print("original is reference:", original is reference)
print("original is shallow:", original is shallow)

# Modify the reference
reference.append(40)

print("Original:", original)
print("Reference:", reference)
print("Shallow:", shallow)



# ---------------- Concept 9: Shallow Copy vs Deep Copy ----------------

import copy

original = [[10, 20], [30, 40]]

shallow = copy.copy(original)
deep = copy.deepcopy(original)

# Modify the nested object of shallow copy
shallow[0].append(50)

# Modify the nested object of deep copy
deep[1].append(60)

print("Original:", original)
print("Shallow:", shallow)
print("Deep:", deep)



# ---------------- Concept 10: Important Functions of copy Module ----------------

"""
copy.copy(object)
    Creates a shallow copy.

copy.deepcopy(object)
    Creates a deep copy.

copy.replace(object, **changes)
    Creates a new object with specified fields replaced.
    This is available for supported immutable record-like objects
    such as named tuples, dataclasses, and objects implementing __replace__().
"""


# ---------------- Concept 11: copy Module Summary ----------------

"""
Assignment:
-----------
new_object = original

Creates another reference to the same object.


Shallow Copy:
-------------
new_object = copy.copy(original)

Outer object -> New
Nested mutable objects -> Shared


Deep Copy:
----------
new_object = copy.deepcopy(original)

Outer object -> New
Nested mutable objects -> New


Main Module:
------------
import copy
"""