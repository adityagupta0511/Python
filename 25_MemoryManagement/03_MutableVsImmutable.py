# ---------------- Mutable vs Immutable ----------------

"""
Definition:
-----------
Mutable objects are objects whose contents can be changed after they are
created. Immutable objects are objects whose contents cannot be changed
after they are created.

When an immutable value appears to change, Python creates a new object
instead of modifying the existing object.

Syntax:
-------
mutable_object.append(value)
mutable_object[index] = value

new_value = immutable_value

Examples:
---------
numbers = [10, 20, 30]
numbers[0] = 100

name = "Python"
# name[0] = "J"  # TypeError

x = 10
x = 20

Logic:
------
Step 1: Create an object.
Step 2: Store its reference in a variable.
Step 3: Try to modify the object.
Step 4: If the object is mutable, its contents can change.
Step 5: If the object is immutable, the existing object cannot be changed.
Step 6: Assigning a new value to an immutable variable makes the variable
        refer to a new object.

Important Points:
-----------------
1. Mutable objects can be changed after creation.
2. Immutable objects cannot be changed after creation.
3. Common mutable types are list, dict, set, and bytearray.
4. Common immutable types are int, float, bool, str, tuple, frozenset, and bytes.
5. Mutability is a property of the object, not the variable.
6. Assignment to a variable does not modify an immutable object; it changes the reference.
7. Two variables can refer to the same mutable object.
8. == compares values, while is checks object identity.
"""


# ---------------- Concept 1: Mutable Objects ----------------

# Create a mutable list
numbers = [10, 20, 30]

# Modify the existing list
numbers[0] = 100

print(numbers)



# ---------------- Concept 2: Immutable Objects ----------------

# Create an immutable string
name = "Python"

# Strings cannot be modified in place
# name[0] = "J"  # TypeError

print(name)



# ---------------- Concept 3: Mutable Object with Multiple References ----------------

numbers = [10, 20, 30]

# Create another reference to the same list
another_numbers = numbers

# Modify the shared object
another_numbers.append(40)

print(numbers)
print(another_numbers)

# Both variables refer to the same object
print(numbers is another_numbers)



# ---------------- Concept 4: Immutable Object with Multiple References ----------------

a = 10
b = a

print(a is b)

# Assign a new value to a
a = 20

print("a:", a)
print("b:", b)

# b still refers to the original integer object
print(a is b)



# ---------------- Concept 5: Mutable vs Immutable String ----------------

text = "Hello"

# Create a new string instead of changing the existing string
text = text + " Python"

print(text)



# ---------------- Concept 6: Mutable Tuple Contents ----------------

# A tuple itself is immutable
data = ([10, 20], [30, 40])

# The tuple cannot be changed
# data[0] = [100, 200]  # TypeError

# But the mutable list inside the tuple can be changed
data[0].append(30)

print(data)



# ---------------- Concept 7: Checking Object Identity with id() ----------------

numbers = [10, 20, 30]

# Store the object's identity
old_id = id(numbers)

# Modify the existing list
numbers.append(40)

# The same list object was modified
new_id = id(numbers)

print(numbers)
print("Same object:", old_id == new_id)



# ---------------- Concept 8: Immutable Object Gets a New Identity ----------------

number = 10

# Store the original object's identity
old_id = id(number)

# number now refers to another integer object
number = 20

# Get the new object's identity
new_id = id(number)

print(number)
print("Same object:", old_id == new_id)



# ---------------- Concept 9: Common Mutable and Immutable Types ----------------

"""
Mutable:
--------
list
dict
set
bytearray

Immutable:
----------
int
float
bool
str
tuple
frozenset
bytes
"""


# ---------------- Concept 10: Mutable vs Immutable Summary ----------------

"""
Mutable:

numbers = [10, 20, 30]
another_numbers = numbers

another_numbers.append(40)

Result:
numbers          -> [10, 20, 30, 40]
another_numbers  -> [10, 20, 30, 40]

The same object was modified.


Immutable:

a = 10
b = a

a = 20

Result:
a -> 20
b -> 10

The original integer was not modified.
a was simply made to refer to another object.
"""