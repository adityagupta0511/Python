# ---------------- Adding Elements to Python Sets ----------------
"""
Definition:
-----------
Adding elements to a Set means inserting new elements into an existing Set.

Python provides the following methods for adding elements to a Set:
1. add()
2. update()

The add() method is used to add a single element.

The update() method is used to add multiple elements.

Syntax:
-------
set_name.add(element)

set_name.update(iterable)

Examples:
---------
numbers = {10, 20, 30}

numbers.add(40)

numbers.update([50, 60, 70])

Logic:
------
Step 1: Create a Set.
Step 2: Use add() to insert a single element.
Step 3: Use update() to insert multiple elements.
Step 4: Python checks whether the element already exists.
Step 5: If the element already exists, it is not added again.
Step 6: The original Set is modified because Sets are mutable.

Important Points:
-----------------
1. The add() method adds a single element to a Set.
2. The update() method adds multiple elements to a Set.
3. Sets do not allow duplicate elements.
4. If an element already exists, add() does not create a duplicate.
5. update() accepts an iterable such as a List, Tuple, String, or another Set.
6. add() returns None.
7. update() returns None.
8. Sets are mutable, so adding elements changes the original Set.
9. Elements added to a Set must be immutable (hashable).
10. The order of elements in a Set should not be relied upon.
"""


# ---------------- Concept 1: Adding a Single Element Using add() ----------------

# Create a Set
numbers = {10, 20, 30}

# Add an element
numbers.add(40)

# Display the Set
print(numbers)



# ---------------- Concept 2: Adding Multiple Elements Using add() ----------------

# Create a Set
numbers = {10, 20, 30}

# Add one element at a time
numbers.add(40)
numbers.add(50)
numbers.add(60)

# Display the Set
print(numbers)



# ---------------- Concept 3: Adding a Duplicate Element ----------------

# Create a Set
numbers = {10, 20, 30}

# Add an existing element
numbers.add(20)

# Display the Set
print(numbers)

# The duplicate element is not added.



# ---------------- Concept 4: Adding a String Element ----------------

# Create a Set
fruits = {"Apple", "Banana", "Mango"}

# Add a new String
fruits.add("Orange")

# Display the Set
print(fruits)



# ---------------- Concept 5: Adding a Number Element ----------------

# Create a Set
numbers = {10, 20, 30}

# Add an Integer
numbers.add(40)

# Display the Set
print(numbers)



# ---------------- Concept 6: Adding a Float Element ----------------

# Create a Set
numbers = {10, 20, 30}

# Add a Float
numbers.add(40.5)

# Display the Set
print(numbers)



# ---------------- Concept 7: Adding a Tuple as an Element ----------------

# Create a Set
data = {10, 20, 30}

# Create a Tuple
coordinates = (40, 50)

# Add the Tuple as one element
data.add(coordinates)

# Display the Set
print(data)

# A Tuple can be added because it is immutable.



# ---------------- Concept 8: Adding Multiple Elements Using update() ----------------

# Create a Set
numbers = {10, 20, 30}

# Add multiple elements
numbers.update([40, 50, 60])

# Display the Set
print(numbers)



# ---------------- Concept 9: Adding Multiple Elements from a Tuple ----------------

# Create a Set
numbers = {10, 20, 30}

# Create a Tuple
new_numbers = (40, 50, 60)

# Add all Tuple elements to the Set
numbers.update(new_numbers)

# Display the Set
print(numbers)



# ---------------- Concept 10: Adding Multiple Elements from Another Set ----------------

# Create two Sets
numbers = {10, 20, 30}
new_numbers = {40, 50, 60}

# Add all elements from the second Set
numbers.update(new_numbers)

# Display the Set
print(numbers)



# ---------------- Concept 11: Adding Characters Using update() ----------------

# Create a Set
characters = {"A", "B"}

# Add characters from a String
characters.update("CDE")

# Display the Set
print(characters)

# Each character is added as a separate element.



# ---------------- Concept 12: Difference Between add() and update() ----------------

# Create a Set
numbers = {10, 20, 30}

# add() adds the entire object as one element
numbers.add((40, 50))

# Display the Set
print(numbers)

# Create another Set
numbers = {10, 20, 30}

# update() adds each element separately
numbers.update((40, 50))

# Display the Set
print(numbers)



# ---------------- Concept 13: Adding Duplicate Elements Using update() ----------------

# Create a Set
numbers = {10, 20, 30}

# Add multiple elements containing duplicates
numbers.update([20, 30, 40, 40, 50])

# Display the Set
print(numbers)

# Duplicate elements are automatically ignored.



# ---------------- Concept 14: Adding Elements from User Input ----------------

# Create a Set
numbers = {10, 20, 30}

# Take input from the user
value = int(input("Enter a number: "))

# Add the input value
numbers.add(value)

# Display the Set
print(numbers)



# ---------------- Concept 15: Adding Multiple User Input Values ----------------

# Create a Set
numbers = {10, 20, 30}

# Take multiple values from the user
values = input("Enter numbers separated by spaces: ")

# Convert input into a List
values = values.split()

# Convert each value into an Integer
values = [int(value) for value in values]

# Add multiple elements
numbers.update(values)

# Display the Set
print(numbers)



# ---------------- Concept 16: Checking the Return Value of add() ----------------

# Create a Set
numbers = {10, 20, 30}

# Store the return value of add()
result = numbers.add(40)

# Display the Set
print(numbers)

# Display the return value
print(result)

# add() returns None.



# ---------------- Concept 17: Checking the Return Value of update() ----------------

# Create a Set
numbers = {10, 20, 30}

# Store the return value of update()
result = numbers.update([40, 50])

# Display the Set
print(numbers)

# Display the return value
print(result)

# update() returns None.