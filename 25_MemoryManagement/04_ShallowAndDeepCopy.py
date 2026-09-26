# ---------------- Shallow Copy and Deep Copy ----------------

"""
Definition:
-----------
Shallow Copy and Deep Copy are techniques used to create copies of objects.
They are especially important when working with mutable objects such as lists,
dictionaries, and nested data structures.

A Shallow Copy creates a new outer object but keeps references to the same
nested objects.

A Deep Copy creates a new outer object and recursively creates copies of
the nested objects as well.

Syntax:
-------
import copy

shallow_copy = copy.copy(original)
deep_copy = copy.deepcopy(original)

Examples:
---------
import copy

original = [[10, 20], [30, 40]]

shallow = copy.copy(original)
deep = copy.deepcopy(original)

Logic:
------
Step 1: Create an original mutable object.
Step 2: Create a shallow copy using copy.copy().
Step 3: The outer object is copied, but nested objects are shared.
Step 4: Create a deep copy using copy.deepcopy().
Step 5: Both the outer and nested objects are copied.
Step 6: Changes to nested mutable objects affect a shallow copy but not a deep copy.

Important Points:
-----------------
1. Shallow copy creates a new outer object.
2. Shallow copy shares nested mutable objects with the original.
3. Deep copy creates independent copies of nested objects.
4. copy.copy() is used for shallow copying.
5. copy.deepcopy() is used for deep copying.
6. Simple one-level lists often appear to work similarly with both copies.
7. The difference becomes important with nested mutable objects.
8. Assignment (=) is not a copy; it creates another reference to the same object.
"""


# ---------------- Concept 1: Assignment vs Copy ----------------

numbers = [10, 20, 30]

# Create another reference to the same list
another_numbers = numbers

# Modify the shared object
another_numbers.append(40)

print("Original:", numbers)
print("Reference:", another_numbers)

# Both variables refer to the same object
print("Same object:", numbers is another_numbers)



# ---------------- Concept 2: Shallow Copy of a Simple List ----------------

import copy

numbers = [10, 20, 30]

# Create a shallow copy
shallow = copy.copy(numbers)

print("Original:", numbers)
print("Shallow:", shallow)

# Check object identity
print("Same object:", numbers is shallow)



# ---------------- Concept 3: Modifying a Simple Shallow Copy ----------------

import copy

numbers = [10, 20, 30]

# Create a shallow copy
shallow = copy.copy(numbers)

# Modify the copied list
shallow.append(40)

print("Original:", numbers)
print("Shallow:", shallow)

# The outer lists are independent
print("Same object:", numbers is shallow)



# ---------------- Concept 4: Shallow Copy with Nested List ----------------

import copy

original = [[10, 20], [30, 40]]

# Create a shallow copy
shallow = copy.copy(original)

# Modify a nested list
shallow[0].append(50)

print("Original:", original)
print("Shallow:", shallow)

# Nested lists are shared
print("Same outer object:", original is shallow)
print("Same nested object:", original[0] is shallow[0])



# ---------------- Concept 5: Deep Copy with Nested List ----------------

import copy

original = [[10, 20], [30, 40]]

# Create a deep copy
deep = copy.deepcopy(original)

# Modify a nested list
deep[0].append(50)

print("Original:", original)
print("Deep:", deep)

# Both outer and nested objects are independent
print("Same outer object:", original is deep)
print("Same nested object:", original[0] is deep[0])



# ---------------- Concept 6: Shallow Copy vs Deep Copy ----------------

import copy

original = [[10, 20], [30, 40]]

# Create both types of copies
shallow = copy.copy(original)
deep = copy.deepcopy(original)

# Modify a nested object through shallow copy
shallow[0].append(50)

# Modify a nested object through deep copy
deep[1].append(60)

print("Original:", original)
print("Shallow:", shallow)
print("Deep:", deep)



# ---------------- Concept 7: Shallow Copy of Dictionary ----------------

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
print("Shallow:", shallow)

# The nested list is shared
print(student["marks"] is shallow["marks"])



# ---------------- Concept 8: Deep Copy of Dictionary ----------------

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
print("Deep:", deep)

# The nested list is independent
print(student["marks"] is deep["marks"])



# ---------------- Concept 9: copy() Method for Lists ----------------

numbers = [10, 20, 30]

# Create a shallow copy using list.copy()
shallow = numbers.copy()

shallow.append(40)

print("Original:", numbers)
print("Copy:", shallow)



# ---------------- Concept 10: Shallow Copy vs Deep Copy Summary ----------------

"""
Assignment:
-----------
original = [[10, 20], [30, 40]]
copy_object = original

Both variables refer to the same object.


Shallow Copy:
-------------
import copy

shallow = copy.copy(original)

Outer object -> New
Nested objects -> Shared


Deep Copy:
----------
import copy

deep = copy.deepcopy(original)

Outer object -> New
Nested objects -> New


Example:

original = [[10, 20], [30, 40]]

shallow = copy.copy(original)
deep = copy.deepcopy(original)

shallow[0].append(50)

Result:
original -> [[10, 20, 50], [30, 40]]
shallow  -> [[10, 20, 50], [30, 40]]
deep     -> [[10, 20], [30, 40]]

The shallow copy shares the nested list,
while the deep copy has its own nested list.
"""