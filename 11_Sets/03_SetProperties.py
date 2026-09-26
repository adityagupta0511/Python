# ---------------- Set Properties ----------------
"""
Definition:
-----------
Set properties are the characteristics and rules that define how a Set behaves in Python.

The important properties of Sets are:
1. Sets are unordered.
2. Sets contain unique elements.
3. Sets are mutable.
4. Sets are unindexed.
5. Sets can contain different data types.
6. Set elements must be immutable (hashable).
7. Sets support mathematical set operations.

Syntax:
-------
set_name = {element1, element2, element3, ...}

Examples:
---------
numbers = {10, 20, 30, 40}

fruits = {"Apple", "Banana", "Mango"}

mixed = {10, "Python", 3.14, True}

Logic:
------
Step 1: Create a Set using curly braces {} or set().
Step 2: Add unique elements to the Set.
Step 3: Python does not maintain a fixed order for Set elements.
Step 4: Duplicate elements are automatically removed.
Step 5: Elements can be added or removed because Sets are mutable.
Step 6: Elements cannot be accessed using indexes because Sets are unindexed.
Step 7: Set elements must be immutable (hashable).

Important Points:
-----------------
1. Sets are unordered.
2. Sets do not allow duplicate values.
3. Sets are mutable.
4. Sets are unindexed.
5. Sets can contain different data types.
6. Set elements must be immutable (hashable).
7. Lists, dictionaries, and other Sets cannot be Set elements.
8. Sets can grow or shrink after creation.
9. Sets support mathematical operations such as Union, Intersection, Difference, and Symmetric Difference.
10. The order in which Set elements are displayed should not be relied upon.
"""


# ---------------- Concept 1: Set is Unordered ----------------

# Create a Set
numbers = {10, 20, 30, 40, 50}

# Display the Set
print(numbers)

# Set elements do not have a fixed order.



# ---------------- Concept 2: Set Contains Unique Elements ----------------

# Create a Set with duplicate values
numbers = {10, 20, 20, 30, 30, 40}

# Display the Set
print(numbers)

# Duplicate values are automatically removed.



# ---------------- Concept 3: Set is Mutable ----------------

# Create a Set
numbers = {10, 20, 30}

# Add a new element
numbers.add(40)

# Display the Set
print(numbers)

# Remove an element
numbers.remove(20)

# Display the Set
print(numbers)

# Set elements can be added and removed after creation.



# ---------------- Concept 4: Set is Unindexed ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# Display the Set
print(numbers)

# Sets do not support indexing.
# numbers[0]  # TypeError



# ---------------- Concept 5: Set Can Contain Different Data Types ----------------

# Create a Set with different data types
data = {10, "Python", 3.14, True}

# Display the Set
print(data)



# ---------------- Concept 6: Set Elements Must Be Immutable ----------------

# Create a Set with immutable elements
numbers = {10, 20, 30}

# Display the Set
print(numbers)

# Integers are immutable, so they can be Set elements.



# ---------------- Concept 7: List Cannot Be a Set Element ----------------

# Create a List
numbers_list = [10, 20, 30]

# The following code is not allowed because a List is mutable.
# numbers = {numbers_list}

# It raises:
# TypeError: unhashable type: 'list'



# ---------------- Concept 8: Set Can Be Changed After Creation ----------------

# Create a Set
fruits = {"Apple", "Banana", "Mango"}

# Add an element
fruits.add("Orange")

# Display the Set
print(fruits)

# Remove an element
fruits.remove("Banana")

# Display the Set
print(fruits)



# ---------------- Concept 9: Set Does Not Support Indexing ----------------

# Create a Set
numbers = {10, 20, 30, 40}

# The following code will produce an error.
# print(numbers[0])

# Use a loop to access Set elements
for number in numbers:
    print(number)



# ---------------- Concept 10: Set Supports Membership Testing ----------------

# Create a Set
fruits = {"Apple", "Banana", "Mango"}

# Check whether an element exists
print("Apple" in fruits)

# Check whether an element does not exist
print("Orange" not in fruits)



# ---------------- Concept 11: Set Can Store Unique Values from Different Data ----------------

# Create a Set
data = {10, 10, 20, "Python", "Python", 3.14, 3.14}

# Display the Set
print(data)

# Duplicate values are removed automatically.



# ---------------- Concept 12: Set Supports Mathematical Operations ----------------

# Create two Sets
set_a = {10, 20, 30, 40}
set_b = {30, 40, 50, 60}

# Union
print(set_a | set_b)

# Intersection
print(set_a & set_b)

# Difference
print(set_a - set_b)

# Symmetric Difference
print(set_a ^ set_b)