# ---------------- Garbage Collection ----------------

"""
Definition:
-----------
Garbage Collection is the automatic process of identifying and reclaiming
memory occupied by objects that are no longer reachable or needed by a
Python program.

Python primarily uses reference counting to manage objects and also has a
garbage collector to detect and clean up reference cycles.

Syntax:
-------
import gc

gc.collect()
gc.isenabled()
gc.disable()
gc.enable()

Examples:
---------
import gc

print(gc.isenabled())
collected = gc.collect()
print(collected)

Logic:
------
Step 1: Python creates objects and allocates memory for them.
Step 2: Python keeps track of references to objects.
Step 3: When an object is no longer reachable, its memory can be reclaimed.
Step 4: Reference counting handles many unused objects automatically.
Step 5: The garbage collector detects unreachable reference cycles.
Step 6: gc.collect() can be used to request garbage collection manually.

Important Points:
-----------------
1. Python automatically manages memory.
2. Reference counting is an important part of Python memory management.
3. Garbage collection mainly helps detect reference cycles.
4. The gc module provides functions for controlling and inspecting garbage collection.
5. gc.collect() requests garbage collection.
6. gc.isenabled() checks whether automatic garbage collection is enabled.
7. gc.disable() disables automatic cyclic garbage collection.
8. gc.enable() enables automatic cyclic garbage collection.
9. del removes a name/reference; it does not directly mean that memory is immediately released.
10. Programmers normally do not need to manually free memory in Python.
"""


# ---------------- Concept 1: Importing the gc Module ----------------

import gc

# Check whether automatic garbage collection is enabled
print("Garbage Collection Enabled:", gc.isenabled())



# ---------------- Concept 2: Creating Objects ----------------

numbers = [10, 20, 30]
name = "Aditya"

# Objects are created and stored in memory
print(numbers)
print(name)



# ---------------- Concept 3: Removing a Reference with del ----------------

numbers = [10, 20, 30]

print(numbers)

# Remove the variable reference
del numbers

# numbers can no longer be accessed
# print(numbers)  # NameError



# ---------------- Concept 4: Reference Counting ----------------

import sys

numbers = [10, 20, 30]

# Check the reference count reported by CPython
print("Reference Count:", sys.getrefcount(numbers))

# Create another reference
another_numbers = numbers

print("Reference Count:", sys.getrefcount(numbers))

# Remove the additional reference
del another_numbers

print("Reference Count:", sys.getrefcount(numbers))



# ---------------- Concept 5: Reference Cycle ----------------

class Node:
    pass


first = Node()
second = Node()

# Create a reference cycle
first.other = second
second.other = first

# Remove the external references
del first
del second

# The cycle can be detected by the garbage collector
collected = gc.collect()

print("Objects Collected:", collected)



# ---------------- Concept 6: gc.collect() ----------------

import gc

# Request garbage collection manually
collected = gc.collect()

print("Objects Collected:", collected)



# ---------------- Concept 7: gc.isenabled() ----------------

import gc

# Check whether automatic garbage collection is enabled
if gc.isenabled():
    print("Garbage collection is enabled")
else:
    print("Garbage collection is disabled")



# ---------------- Concept 8: gc.disable() and gc.enable() ----------------

import gc

# Disable automatic cyclic garbage collection
gc.disable()

print("Enabled:", gc.isenabled())

# Enable automatic cyclic garbage collection
gc.enable()

print("Enabled:", gc.isenabled())



# ---------------- Concept 9: Garbage Collection with a Reference Cycle ----------------

import gc

class Student:
    pass


student1 = Student()
student2 = Student()

# Create a circular reference
student1.friend = student2
student2.friend = student1

# Remove the external references
del student1
del student2

# Request garbage collection
collected = gc.collect()

print("Objects Collected:", collected)



# ---------------- Concept 10: Reference Counting vs Garbage Collection ----------------

"""
Reference Counting:
-------------------
Python keeps track of how many references point to an object.

Example:

a = [10, 20]
b = a

The list has references from a and b.

When references are removed and the object becomes unreachable,
CPython can reclaim the object through reference counting.

Garbage Collection:
--------------------
Reference cycles can keep objects referencing each other even when
there are no useful external references.

Example:

a -> b
b -> a

The garbage collector can detect such unreachable cycles and reclaim them.
"""


# ---------------- Concept 11: Garbage Collection Summary ----------------

"""
Python Memory Management:

Object Created
      ↓
Memory Allocated
      ↓
References Track the Object
      ↓
Object Becomes Unreachable
      ↓
Reference Counting / Garbage Collection
      ↓
Memory Can Be Reclaimed


Important gc Functions:

gc.collect()
    Request garbage collection.

gc.isenabled()
    Check whether automatic cyclic garbage collection is enabled.

gc.enable()
    Enable automatic cyclic garbage collection.

gc.disable()
    Disable automatic cyclic garbage collection.
"""