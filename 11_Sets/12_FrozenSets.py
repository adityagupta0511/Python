# ---------------- Python Frozen Sets (frozenset) ----------------
"""
Definition:
-----------
A Frozen Set is an immutable version of a normal Set.

A frozenset has the same properties as a Set, but its elements cannot be added, removed, or changed after creation.

Frozen Sets are useful when you need a collection of unique elements that should remain unchanged.

Syntax:
-------
frozenset_name = frozenset(iterable)

Examples:
---------
numbers = frozenset([10, 20, 30, 40])

fruits = frozenset({"Apple", "Banana", "Mango"})

empty_frozenset = frozenset()

Logic:
------
Step 1: Create a collection of elements.
Step 2: Pass the collection to the frozenset() function.
Step 3: Python creates a collection containing only unique elements.
Step 4: The elements cannot be added or removed.
Step 5: Frozen Sets can perform Set operations such as Union, Intersection, Difference, and Symmetric Difference.
Step 6: A Frozen Set can be used as an element of another Set because it is immutable.

Important Points:
-----------------
1. frozenset() is used to create a Frozen Set.
2. A Frozen Set is immutable.
3. Frozen Sets do not allow duplicate elements.
4. Frozen Sets are unordered.
5. Frozen Sets are unindexed.
6. Elements cannot be added to a Frozen Set.
7. Elements cannot be removed from a Frozen Set.
8. Frozen Sets support Set operations.
9. Frozen Sets can be used as elements of another Set.
10. Frozen Sets can be used as dictionary keys because they are hashable.
11. A Frozen Set does not have add(), remove(), discard(), pop(), or clear() methods.
12. A normal Set is mutable, while a Frozen Set is immutable.
"""


# ---------------- Concept 1: Creating a Frozen Set ----------------

# Create a Frozen Set
numbers = frozenset([10, 20, 30, 40, 50])

# Display the Frozen Set
print(numbers)



# ---------------- Concept 2: Creating a Frozen Set with Strings ----------------

# Create a Frozen Set
fruits = frozenset(["Apple", "Banana", "Mango"])

# Display the Frozen Set
print(fruits)



# ---------------- Concept 3: Creating an Empty Frozen Set ----------------

# Create an Empty Frozen Set
empty_frozenset = frozenset()

# Display the Frozen Set
print(empty_frozenset)

# Check the data type
print(type(empty_frozenset))



# ---------------- Concept 4: Creating a Frozen Set with Duplicate Values ----------------

# Create a Frozen Set with duplicate values
numbers = frozenset([10, 20, 20, 30, 30, 40])

# Display the Frozen Set
print(numbers)

# Duplicate values are automatically removed.



# ---------------- Concept 5: Creating a Frozen Set from a List ----------------

# Create a List
numbers_list = [10, 20, 30, 20, 40, 10]

# Convert List into Frozen Set
numbers = frozenset(numbers_list)

# Display the Frozen Set
print(numbers)



# ---------------- Concept 6: Creating a Frozen Set from a Tuple ----------------

# Create a Tuple
numbers_tuple = (10, 20, 30, 20, 40, 10)

# Convert Tuple into Frozen Set
numbers = frozenset(numbers_tuple)

# Display the Frozen Set
print(numbers)



# ---------------- Concept 7: Creating a Frozen Set from a String ----------------

# Create a String
text = "Python"

# Convert String into Frozen Set
characters = frozenset(text)

# Display the Frozen Set
print(characters)

# Each unique character becomes an element.



# ---------------- Concept 8: Frozen Set is Immutable ----------------

# Create a Frozen Set
numbers = frozenset([10, 20, 30])

# Display the Frozen Set
print(numbers)

# The following operation is not allowed.
# numbers.add(40)

# It raises:
# AttributeError: 'frozenset' object has no attribute 'add'



# ---------------- Concept 9: Cannot Remove Elements from a Frozen Set ----------------

# Create a Frozen Set
numbers = frozenset([10, 20, 30])

# The following operation is not allowed.
# numbers.remove(20)

# It raises:
# AttributeError: 'frozenset' object has no attribute 'remove'



# ---------------- Concept 10: Frozen Set Supports Union ----------------

# Create two Frozen Sets
set_a = frozenset([10, 20, 30])
set_b = frozenset([30, 40, 50])

# Find the Union
result = set_a.union(set_b)

# Display the result
print(result)



# ---------------- Concept 11: Frozen Set Supports Intersection ----------------

# Create two Frozen Sets
set_a = frozenset([10, 20, 30])
set_b = frozenset([20, 30, 40])

# Find the Intersection
result = set_a.intersection(set_b)

# Display the result
print(result)



# ---------------- Concept 12: Frozen Set Supports Difference ----------------

# Create two Frozen Sets
set_a = frozenset([10, 20, 30])
set_b = frozenset([20, 30, 40])

# Find the Difference
result = set_a.difference(set_b)

# Display the result
print(result)



# ---------------- Concept 13: Frozen Set Supports Symmetric Difference ----------------

# Create two Frozen Sets
set_a = frozenset([10, 20, 30])
set_b = frozenset([20, 30, 40])

# Find the Symmetric Difference
result = set_a.symmetric_difference(set_b)

# Display the result
print(result)



# ---------------- Concept 14: Frozen Set Supports Set Operators ----------------

# Create two Frozen Sets
set_a = frozenset([10, 20, 30])
set_b = frozenset([20, 30, 40])

# Union
print(set_a | set_b)

# Intersection
print(set_a & set_b)

# Difference
print(set_a - set_b)

# Symmetric Difference
print(set_a ^ set_b)



# ---------------- Concept 15: Frozen Set Supports Subset ----------------

# Create two Frozen Sets
set_a = frozenset([10, 20])
set_b = frozenset([10, 20, 30, 40])

# Check Subset
result = set_a.issubset(set_b)

# Display the result
print(result)



# ---------------- Concept 16: Frozen Set Supports Superset ----------------

# Create two Frozen Sets
set_a = frozenset([10, 20, 30, 40])
set_b = frozenset([10, 20])

# Check Superset
result = set_a.issuperset(set_b)

# Display the result
print(result)



# ---------------- Concept 17: Frozen Set Can Be Used Inside a Set ----------------

# Create two Frozen Sets
set_a = frozenset([10, 20])
set_b = frozenset([30, 40])

# Create a Set containing Frozen Sets
main_set = {set_a, set_b}

# Display the Set
print(main_set)



# ---------------- Concept 18: Frozen Set Can Be Used as a Dictionary Key ----------------

# Create a Frozen Set
subjects = frozenset(["Python", "Java", "SQL"])

# Create a Dictionary using Frozen Set as a key
student = {
    subjects: "Aditya"
}

# Access the value using the Frozen Set
print(student[subjects])



# ---------------- Concept 19: Checking the Data Type of a Frozen Set ----------------

# Create a Frozen Set
numbers = frozenset([10, 20, 30])

# Check the data type
print(type(numbers))

# Output:
# <class 'frozenset'>



# ---------------- Concept 20: Difference Between Set and Frozen Set ----------------

# Create a normal Set
normal_set = {10, 20, 30}

# Create a Frozen Set
frozen_set = frozenset([10, 20, 30])

# Display both
print(normal_set)
print(frozen_set)

# Check their data types
print(type(normal_set))
print(type(frozen_set))

# A normal Set is mutable.
# A Frozen Set is immutable.



# ---------------- Concept 21: Converting a Frozen Set into a Normal Set ----------------

# Create a Frozen Set
frozen_set = frozenset([10, 20, 30])

# Convert Frozen Set into normal Set
normal_set = set(frozen_set)

# Add an element
normal_set.add(40)

# Display the Set
print(normal_set)



# ---------------- Concept 22: Converting a Normal Set into a Frozen Set ----------------

# Create a normal Set
normal_set = {10, 20, 30}

# Convert Set into Frozen Set
frozen_set = frozenset(normal_set)

# Display the Frozen Set
print(frozen_set)



# ---------------- Concept 23: Checking Length of a Frozen Set ----------------

# Create a Frozen Set
numbers = frozenset([10, 20, 30, 40, 50])

# Find the number of elements
print(len(numbers))

# Output:
# 5



# ---------------- Concept 24: Checking Membership in a Frozen Set ----------------

# Create a Frozen Set
numbers = frozenset([10, 20, 30, 40])

# Check whether an element exists
print(20 in numbers)

# Check whether an element does not exist
print(50 not in numbers)



# ---------------- Concept 25: Frozen Set with User Input ----------------

# Take input from the user
values = input("Enter values separated by spaces: ")

# Convert input into a Frozen Set
numbers = frozenset(values.split())

# Display the Frozen Set
print(numbers)