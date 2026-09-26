# ---------------- Introduction of Memory Management ----------------

"""
Definition:
-----------
Memory Management is the process of allocating, using, and releasing memory
for objects created during the execution of a Python program.

Python automatically manages memory using its private memory manager,
reference counting, and a garbage collector. This means programmers usually
do not need to manually allocate and free memory.

Syntax:
-------
variable = value
del variable

Examples:
---------
name = "Aditya"
numbers = [10, 20, 30]

del name

Logic:
------
Step 1: Python creates an object when a value is created.
Step 2: Memory is allocated for that object.
Step 3: A variable can reference the object.
Step 4: Python tracks references to objects.
Step 5: When an object is no longer needed, Python can reclaim its memory.
Step 6: Garbage collection helps clean up certain objects that cannot be
        reclaimed through reference counting alone.

Important Points:
-----------------
1. Python manages memory automatically.
2. Every Python object occupies memory.
3. Variables hold references to objects rather than directly containing the objects.
4. Python uses reference counting as an important part of memory management.
5. Garbage collection handles reference cycles.
6. del removes a name/reference; it does not directly guarantee immediate memory release.
7. The garbage collector is provided by the gc module.
8. Programmers normally do not manually allocate and free memory in Python.
"""


# ---------------- Concept 1: Objects and Memory ----------------

# Python creates an integer object
age = 20

# Python creates a string object
name = "Aditya"

# Python creates a list object
numbers = [10, 20, 30]

print(age)
print(name)
print(numbers)



# ---------------- Concept 2: Variables Store References ----------------

# Create an integer object
number = 100

# Create another reference to the same object
another_number = number

print(number)
print(another_number)

# Both variables refer to the same object
print(number is another_number)



# ---------------- Concept 3: id() and Object Identity ----------------

number = 100

# Get the memory identity of the object
print(id(number))

another_number = number

# Both references point to the same object
print(id(another_number))

print(number is another_number)



# ---------------- Concept 4: Multiple References to an Object ----------------

numbers = [10, 20, 30]

# Create another reference to the same list
another_numbers = numbers

# Modify the shared object
another_numbers.append(40)

print(numbers)
print(another_numbers)

# Both variables refer to the same list
print(numbers is another_numbers)



# ---------------- Concept 5: del Statement ----------------

name = "Aditya"

print(name)

# Remove the variable reference
del name

# name can no longer be accessed here
# print(name)  # NameError



# ---------------- Concept 6: Reference Counting ----------------

import sys

numbers = [10, 20, 30]

# Check the reference count
print(sys.getrefcount(numbers))

another_numbers = numbers

# Another reference now exists
print(sys.getrefcount(numbers))

del another_numbers

# The additional reference is removed
print(sys.getrefcount(numbers))



# ---------------- Concept 7: Garbage Collection ----------------

import gc

# Check whether automatic garbage collection is enabled
print(gc.isenabled())

# Manually request garbage collection
collected = gc.collect()

print("Objects collected:", collected)



# ---------------- Concept 8: Reference Cycle ----------------

import gc

class Node:
    pass


first = Node()
second = Node()

# Create references between the objects
first.other = second
second.other = first

# Remove the external references
del first
del second

# Garbage collector can detect cyclic objects
collected = gc.collect()

print("Objects collected:", collected)



# ---------------- Concept 9: Memory Management Overview ----------------

"""
Python Memory Management:

Program
   ↓
Create Object
   ↓
Memory Allocation
   ↓
Variable References Object
   ↓
Object Is Used
   ↓
References Are Removed
   ↓
Object Becomes Unreachable
   ↓
Memory Can Be Reclaimed

Important Components:

1. Python Memory Manager
   -> Manages memory used by Python objects.

2. Reference Counting
   -> Tracks references to objects.

3. Garbage Collector
   -> Detects and cleans certain unreachable reference cycles.

4. del
   -> Removes a variable/reference from the current namespace.
"""


# ---------------- Concept 10: Important Memory Management Functions ----------------

"""
id(object)
    Returns the identity of an object.

sys.getrefcount(object)
    Returns the reference count reported by CPython.

gc.collect()
    Requests garbage collection.

gc.isenabled()
    Checks whether automatic garbage collection is enabled.

del variable
    Removes a variable/reference.
"""