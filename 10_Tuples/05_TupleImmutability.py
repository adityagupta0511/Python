# ---------------- Python Tuple Immutability ----------------

"""
Definition:
-----------
Tuple Immutability means that Tuple elements cannot be changed,
added, or removed after the Tuple is created.

Example:
--------
numbers = (10, 20, 30)

numbers[0] = 100
# TypeError: 'tuple' object does not support item assignment

Important Points:
-----------------
1. Tuple elements cannot be modified directly.
2. New elements cannot be added using append().
3. Elements cannot be removed using remove() or pop().
4. You can create a new Tuple with modified values.
5. A Tuple can contain mutable objects such as Lists.
6. Mutable objects inside a Tuple can still be modified.

"""


# ---------------- Concept 1: Attempt to Modify a Tuple ----------------

# Create a Tuple
numbers = (10, 20, 30)

# The following code causes an error
# numbers[0] = 100

# Tuples do not support item assignment
print(numbers)



# ---------------- Concept 2: TypeError Example ----------------

# Create a Tuple
fruits = ("Apple", "Banana", "Mango")

# Uncommenting this line will cause an error
# fruits[1] = "Orange"

print(fruits)



# ---------------- Concept 3: append() Does Not Work ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Tuples do not have append()
# numbers.append(40)

print(numbers)



# ---------------- Concept 4: insert() Does Not Work ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Tuples do not have insert()
# numbers.insert(1, 15)

print(numbers)



# ---------------- Concept 5: remove() Does Not Work ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Tuples do not have remove()
# numbers.remove(20)

print(numbers)



# ---------------- Concept 6: pop() Does Not Work ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Tuples do not have pop()
# numbers.pop()

print(numbers)



# ---------------- Concept 7: Add an Element Using Concatenation ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Create a new Tuple with an additional element
numbers = numbers + (40,)

# Display the new Tuple
print(numbers)



# ---------------- Concept 8: Add Multiple Elements ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Create a new Tuple with additional values
numbers = numbers + (40, 50)

# Display the new Tuple
print(numbers)



# ---------------- Concept 9: Remove an Element by Creating New Tuple ----------------

# Create a Tuple
numbers = (10, 20, 30, 40)

# Create a new Tuple without 20
numbers = numbers[:1] + numbers[2:]

# Display the new Tuple
print(numbers)



# ---------------- Concept 10: Replace an Element ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Convert Tuple into a List
numbers_list = list(numbers)

# Modify the List
numbers_list[1] = 200

# Convert List back into a Tuple
numbers = tuple(numbers_list)

# Display updated Tuple
print(numbers)



# ---------------- Concept 11: Tuple Containing a List ----------------

# Create a Tuple containing a List
data = (10, [20, 30], 40)

# Display the Tuple
print(data)



# ---------------- Concept 12: Modify List Inside a Tuple ----------------

# Create a Tuple containing a List
data = (10, [20, 30], 40)

# Modify the List inside the Tuple
data[1].append(50)

# This is allowed because the inner object is a List
print(data)



# ---------------- Concept 13: Cannot Replace the Inner List ----------------

# Create a Tuple containing a List
data = (10, [20, 30], 40)

# The following operation is NOT allowed
# data[1] = [100, 200]

print(data)



# ---------------- Concept 14: Nested Tuples Cannot Be Modified ----------------

# Create a Nested Tuple
data = (
    (10, 20),
    (30, 40)
)

# The following operation causes an error
# data[0][0] = 100

print(data)



# ---------------- Concept 15: += Creates a New Tuple ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Create a new Tuple and assign it back
numbers += (40,)

# Display the new Tuple
print(numbers)



# ---------------- Concept 16: ID Before and After Modification ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Store the original memory ID
old_id = id(numbers)

# Create a new Tuple with an additional element
numbers = numbers + (40,)

# Store the new memory ID
new_id = id(numbers)

# Display both IDs
print("Old ID:", old_id)
print("New ID:", new_id)

# Usually, the IDs are different
print("Different Object:", old_id != new_id)



# ---------------- Concept 17: List Can Be Modified ----------------

# Create a List
numbers_list = [10, 20, 30]

# Modify an element
numbers_list[0] = 100

# Display List
print("List:", numbers_list)



# ---------------- Concept 18: Tuple Cannot Be Modified ----------------

# Create a Tuple
numbers_tuple = (10, 20, 30)

# This is NOT allowed
# numbers_tuple[0] = 100

# Display Tuple
print("Tuple:", numbers_tuple)



# ---------------- Concept 19: Delete the Entire Tuple ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Delete the Tuple variable
del numbers

# The Tuple object is no longer accessible
# print(numbers)



# ---------------- Concept 20: Fixed Days of the Week ----------------

# Create a Tuple of fixed values
days = (
    "Monday",
    "Tuesday",
    "Wednesday",
    "Thursday",
    "Friday",
    "Saturday",
    "Sunday"
)

# Days cannot be changed accidentally
print(days)



# ---------------- Concept 21: RGB Color Values ----------------

# Create a Tuple for an RGB color
color = (255, 0, 0)

# Create a new Tuple for a different color
color = (0, 255, 0)

# Display the new color
print("New Color:", color)



# ---------------- Concept 22: Database Record Example ----------------

# Create a Tuple representing fixed data
student = ("Aditya", 21, "Python")

# Convert to List if modification is required
student_list = list(student)

# Update the age
student_list[1] = 22

# Convert back to Tuple
student = tuple(student_list)

# Display updated record
print(student)