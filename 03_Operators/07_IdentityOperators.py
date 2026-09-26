# ---------------- Python Identity Operators ----------------

"""
Definition:
-----------
Identity Operators are used to check whether two variables refer to
the same object in memory.

Python provides two Identity Operators:

is      -> Returns True if both variables refer to the same object.
is not  -> Returns True if both variables refer to different objects.

Syntax:
-------
variable1 is variable2
variable1 is not variable2

Example:
a = [10, 20]
b = a

print(a is b)

Logic:
------
Step 1: Create two variables.
Step 2: Check the objects referred to by both variables.
Step 3: Use is or is not.
Step 4: Python returns True or False.

Important Points:
-----------------
1. is checks object identity.
2. is not checks whether objects are different.
3. == compares values.
4. is compares object identity.
5. id() can be used to check the identity of an object.
6. is is commonly used to check None.

"""


# ---------------- Concept 1: Using is Operator ----------------

# Store a value
number1 = 10

# Assign the same object reference
number2 = number1

# Check whether both variables refer to the same object
print("number1 is number2:", number1 is number2)



# ---------------- Concept 2: Using is not Operator ----------------

# Create two Lists
list1 = [10, 20, 30]
list2 = [10, 20, 30]

# Check whether both Lists are different objects
print("list1 is not list2:", list1 is not list2)



# ---------------- Concept 3: Difference Between == and is ----------------

# Create two Lists with the same values
list1 = [10, 20, 30]
list2 = [10, 20, 30]

# == compares values
print("list1 == list2:", list1 == list2)

# is compares object identity
print("list1 is list2:", list1 is list2)



# ---------------- Concept 4: Same Object Reference ----------------

# Create a List
list1 = [10, 20, 30]

# Both variables refer to the same List object
list2 = list1

# Compare values
print("list1 == list2:", list1 == list2)

# Compare object identity
print("list1 is list2:", list1 is list2)



# ---------------- Concept 5: Checking Object ID ----------------

# Create a List
list1 = [10, 20, 30]

# Assign the same object
list2 = list1

# Display the identity of both objects
print("List 1 ID:", id(list1))
print("List 2 ID:", id(list2))

# Check object identity
print("Same Object:", list1 is list2)



# ---------------- Concept 6: Different Objects with Same Values ----------------

# Create two different Lists
list1 = [10, 20]
list2 = [10, 20]

# Check values
print("Same Values:", list1 == list2)

# Check objects
print("Same Object:", list1 is list2)



# ---------------- Concept 7: Using is with None ----------------

# Assign None to a variable
value = None

# Check whether value is None
print("Value is None:", value is None)



# ---------------- Concept 8: Using is not with None ----------------

# Store a value
value = 100

# Check whether value is not None
print("Value is not None:", value is not None)



# ---------------- Concept 9: Identity Operator with Mutable Objects ----------------

# Create a List
numbers = [10, 20, 30]

# Create another reference to the same List
numbers_copy = numbers

# Modify the List
numbers_copy.append(40)

# Both variables show the modified List
print("Numbers:", numbers)
print("Numbers Copy:", numbers_copy)

# Both refer to the same object
print("Same Object:", numbers is numbers_copy)



# ---------------- Concept 10: Identity Operator with Immutable Objects ----------------

# Store an Integer
number1 = 10

# Assign the value to another variable
number2 = number1

# Compare object identity
print("Same Object:", number1 is number2)



# ---------------- Concept 11: Using id() to Understand Identity ----------------

# Create a String
name1 = "Python"

# Assign the same String reference
name2 = name1

# Display object IDs
print("Name 1 ID:", id(name1))
print("Name 2 ID:", id(name2))

# Check whether both refer to the same object
print("Same Object:", name1 is name2)