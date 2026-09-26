# ---------------- Variables and References ----------------

"""
Definition:
-----------
In Python, a variable is a name that refers to an object stored in memory.
The variable itself does not directly contain the value; it holds a reference
to the object.

References are connections between variable names and objects.
Multiple variables can refer to the same object.

Syntax:
-------
variable = value
another_variable = variable

Examples:
---------
number = 100
name = "Aditya"
numbers = [10, 20, 30]

a = [10, 20, 30]
b = a

Logic:
------
Step 1: Python creates an object in memory.
Step 2: A variable name is created as a reference to that object.
Step 3: Another variable can refer to the same object.
Step 4: Changes to a mutable shared object can be visible through all references.
Step 5: When an object no longer has useful references, Python can reclaim its memory.

Important Points:
-----------------
1. Variables in Python are names that refer to objects.
2. Assignment creates a reference to an object.
3. Multiple variables can reference the same object.
4. is checks whether two variables refer to the same object.
5. id() returns an object's identity.
6. Mutable objects can be changed through any reference to them.
7. Immutable objects cannot be changed in place.
8. Assigning a new value changes what a variable refers to.
"""


# ---------------- Concept 1: Variable Refers to an Object ----------------

# Create an integer object
number = 100

# number refers to the integer object
print(number)

# Show the identity of the object
print(id(number))



# ---------------- Concept 2: Two Variables Refer to the Same Object ----------------

numbers = [10, 20, 30]

# Create another reference to the same list
another_numbers = numbers

print(numbers)
print(another_numbers)

# Check whether both references point to the same object
print(numbers is another_numbers)



# ---------------- Concept 3: Changing a Mutable Object Through a Reference ----------------

numbers = [10, 20, 30]

# Create another reference to the same list
another_numbers = numbers

# Modify the shared list
another_numbers.append(40)

print(numbers)
print(another_numbers)

# Both variables still refer to the same list
print(numbers is another_numbers)



# ---------------- Concept 4: Assignment Creates a New Reference ----------------

a = [10, 20, 30]

# b refers to the same list
b = a

print(a is b)

# Create a completely different list for b
b = [10, 20, 30]

print(a is b)



# ---------------- Concept 5: id() and Object Identity ----------------

number = 100

# Get the object's identity
print(id(number))

another_number = number

# Both references have the same identity
print(id(another_number))

print(number is another_number)



# ---------------- Concept 6: Immutable Objects and References ----------------

a = 10
b = a

print(a is b)

# Assignment makes a refer to another integer object
a = 20

print("a:", a)
print("b:", b)

# b still refers to the original object
print("b:", b)



# ---------------- Concept 7: Mutable vs Immutable References ----------------

# Lists are mutable
list_a = [1, 2, 3]
list_b = list_a

# Modify the shared list
list_b.append(4)

print(list_a)
print(list_b)


# Integers are immutable
number_a = 10
number_b = number_a

# Create a new integer object for number_b
number_b = 20

print(number_a)
print(number_b)



# ---------------- Concept 8: is vs == ----------------

a = [10, 20, 30]
b = [10, 20, 30]
c = a

# == checks whether values are equal
print(a == b)

# is checks whether objects are the same
print(a is b)

# c refers to the same object as a
print(a is c)



# ---------------- Concept 9: del Removes a Reference ----------------

numbers = [10, 20, 30]

# Create another reference
another_numbers = numbers

# Remove one reference
del numbers

# The object is still accessible through another_numbers
print(another_numbers)



# ---------------- Concept 10: Variables and References Summary ----------------

"""
Example:

a = [10, 20, 30]
b = a

Memory concept:

        ┌─────────────────┐
a ────→ │                 │
        │ [10, 20, 30]    │
b ────→ │                 │
        └─────────────────┘

a and b are two names referring to the same list object.

If we execute:

b.append(40)

Both references see the changed object:

a -> [10, 20, 30, 40]
b -> [10, 20, 30, 40]
"""