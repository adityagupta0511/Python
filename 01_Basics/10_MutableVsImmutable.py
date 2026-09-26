# ---------------- Mutable vs Immutable Objects in Python ----------------

"""
Definition:
-----------
In Python, objects are divided into two main categories:

1. Mutable Objects
2. Immutable Objects


Mutable Objects:
----------------
Mutable objects can be changed after they are created.

This means we can modify, add, or remove their values without creating
a completely new object.

Examples of Mutable Data Types:
- list
- dict
- set
- bytearray


Example:
numbers = [10, 20, 30]
numbers[0] = 100
The original List is modified.


Immutable Objects:
------------------
Immutable objects cannot be changed after they are created.

If we try to change their value, Python creates a new object instead
of modifying the original object.

Examples of Immutable Data Types:
- int
- float
- str
- tuple
- bool
- complex
- frozenset
- bytes

Example:
name = "Aditya"
name = "Python"

The original String object is not modified.
The variable name now refers to a new String object.


Logic:
------
Mutable Object:
Step 1: Create an object.
Step 2: Modify the object.
Step 3: The original object is changed.
Step 4: The object usually keeps the same memory identity.

Immutable Object:
Step 1: Create an object.
Step 2: Try to modify or change the value.
Step 3: Python creates a new object.
Step 4: The variable refers to the new object.


Syntax:
-------

# Mutable Object Example
list_name = [10, 20, 30]
list_name[0] = 100

# Immutable Object Example
name = "Aditya"
name = "Python"


Checking Object Identity:
-------------------------
id(variable_name)


Important Points:
-----------------
1. Mutable objects can be modified after creation.
2. Immutable objects cannot be modified after creation.
3. Lists, Dictionaries, and Sets are Mutable.
4. Strings, Integers, Floats, and Tuples are Immutable.
5. id() returns the identity of an object.
6. Mutable objects can cause unexpected changes when shared between variables.
7. Understanding Mutable and Immutable objects is important for
   Python, Interviews, Data Science, AI, and Machine Learning.

"""


# ---------------- Concept 1: Mutable Object - List ----------------

numbers = [10, 20, 30]

print("Before Modification:")
print("Numbers:", numbers)
print("ID:", id(numbers))

# Modify the List
numbers[0] = 100

print("\nAfter Modification:")
print("Numbers:", numbers)
print("ID:", id(numbers))



# ---------------- Concept 2: Mutable Object - Dictionary ----------------

student = {
    "name": "Aditya",
    "age": 20
}

print("\nBefore Modification:")
print("Student:", student)
print("ID:", id(student))

# Modify the Dictionary
student["age"] = 21

print("\nAfter Modification:")
print("Student:", student)
print("ID:", id(student))



# ---------------- Concept 3: Mutable Object - Set ----------------

numbers_set = {10, 20, 30}

print("\nBefore Modification:")
print("Set:", numbers_set)
print("ID:", id(numbers_set))

# Add a new value
numbers_set.add(40)

print("\nAfter Modification:")
print("Set:", numbers_set)
print("ID:", id(numbers_set))



# ---------------- Concept 4: Immutable Object - Integer ----------------

number = 10

print("\nBefore Change:")
print("Number:", number)
print("ID:", id(number))

# Assign a new value
number = 20

print("\nAfter Change:")
print("Number:", number)
print("ID:", id(number))



# ---------------- Concept 5: Immutable Object - String ----------------

name = "Aditya"

print("\nBefore Change:")
print("Name:", name)
print("ID:", id(name))

# Assign a new String
name = "Python"

print("\nAfter Change:")
print("Name:", name)
print("ID:", id(name))



# ---------------- Concept 6: Immutable Object - Tuple ----------------

numbers_tuple = (10, 20, 30)

print("\nTuple:", numbers_tuple)
print("ID:", id(numbers_tuple))

# Tuples cannot be modified directly
# numbers_tuple[0] = 100
# This will produce a TypeError



# ---------------- Concept 7: Mutable Object Sharing ----------------

list1 = [10, 20, 30]

# list2 refers to the same List object
list2 = list1

print("\nBefore Modification:")
print("List 1:", list1)
print("List 2:", list2)

# Modify List 2
list2.append(40)

print("\nAfter Modifying List 2:")
print("List 1:", list1)
print("List 2:", list2)



# ---------------- Concept 8: Immutable Object Sharing ----------------

number1 = 10

# Both variables initially refer to the same Integer object
number2 = number1

print("\nBefore Change:")
print("Number 1:", number1)
print("Number 2:", number2)

# Change number2
number2 = 20

print("\nAfter Changing Number 2:")
print("Number 1:", number1)
print("Number 2:", number2)



# ---------------- Concept 9: Checking Object Identity ----------------

numbers = [10, 20, 30]
print("\nList ID Before Modification:", id(numbers))

# Modify the existing List
numbers.append(40)
print("List ID After Modification:", id(numbers))



# ---------------- Concept 10: Common Mutable and Immutable Data Types ----------------

print("\nMutable Data Types:")
print("List:", type([]))
print("Dictionary:", type({}))
print("Set:", type(set()))
print("Bytearray:", type(bytearray()))


print("\nImmutable Data Types:")
print("Integer:", type(10))
print("Float:", type(10.5))
print("String:", type("Python"))
print("Tuple:", type((10, 20)))
print("Boolean:", type(True))
print("Complex:", type(5 + 2j))
print("Frozenset:", type(frozenset({1, 2})))
print("Bytes:", type(b"Python"))

