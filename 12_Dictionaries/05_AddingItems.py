# ---------------- Python Dictionary - Adding Items ----------------
"""
Definition:
-----------
Adding Items means adding new key-value pairs to an existing Dictionary.
A new item can be added by assigning a value to a new key.

Syntax:
-------
dictionary[new_key] = value
dictionary.update({new_key: value})

Examples:
---------
student = {"name": "Rahul", "age": 20}
student["course"] = "Python"
student.update({"city": "Delhi"})

Logic:
------
Step 1: Create a Dictionary.
Step 2: Choose a new key.
Step 3: Assign a value to the new key.
Step 4: Python adds the new key-value pair to the Dictionary.
Step 5: The update() method can also be used to add one or more items.

Important Points:
-----------------
1. Use dictionary[key] = value to add a new item.
2. If the key does not exist, a new key-value pair is added.
3. If the key already exists, its value is updated instead.
4. update() can add one or multiple key-value pairs.
5. Dictionary keys must be unique.
6. Adding an item changes the original Dictionary.
7. Dictionary items are stored as key-value pairs.
"""


# ---------------- Concept 1: Adding an Item Using [] ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Add a new key-value pair
student["course"] = "Python"

# Display the Dictionary
print(student)



# ---------------- Concept 2: Adding Multiple Items ----------------

# Create a Dictionary
student = {
    "name": "Rahul"
}

# Add multiple items
student["age"] = 20
student["course"] = "Python"
student["city"] = "Delhi"

# Display the Dictionary
print(student)



# ---------------- Concept 3: Adding an Item Using update() ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Add a new key-value pair
student.update({"course": "Python"})

# Display the Dictionary
print(student)



# ---------------- Concept 4: Adding Multiple Items Using update() ----------------

# Create a Dictionary
student = {
    "name": "Rahul"
}

# Add multiple key-value pairs
student.update({
    "age": 20,
    "course": "Python",
    "city": "Delhi"
})

# Display the Dictionary
print(student)



# ---------------- Concept 5: Adding an Item Using a Variable ----------------

# Create a Dictionary
student = {
    "name": "Rahul"
}

# Store key and value in variables
key = "age"
value = 20

# Add the item
student[key] = value

# Display the Dictionary
print(student)



# ---------------- Concept 6: Adding a List as a Value ----------------

# Create a Dictionary
student = {
    "name": "Rahul"
}

# Add a list as a value
student["subjects"] = ["Python", "Java", "SQL"]

# Display the Dictionary
print(student)



# ---------------- Concept 7: Adding a Dictionary as a Value ----------------

# Create a Dictionary
student = {
    "name": "Rahul"
}

# Add a Dictionary as a value
student["details"] = {
    "age": 20,
    "city": "Delhi"
}

# Display the Dictionary
print(student)



# ---------------- Concept 8: Adding an Item to an Empty Dictionary ----------------

# Create an empty Dictionary
student = {}

# Add items
student["name"] = "Rahul"
student["age"] = 20
student["course"] = "Python"

# Display the Dictionary
print(student)



# ---------------- Concept 9: Adding an Item When the Key Already Exists ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Add using an existing key
student["age"] = 21

# The existing value is updated
print(student)



# ---------------- Concept 10: Adding Items Using User Input ----------------

# Create an empty Dictionary
student = {}

# Take key and value from the user
key = input("Enter key: ")
value = input("Enter value: ")

# Add the key-value pair
student[key] = value

# Display the Dictionary
print(student)



# ---------------- Concept 11: Adding Multiple User-Input Items ----------------

# Create an empty Dictionary
student = {}

# Take the number of items
n = int(input("Enter number of items: "))

# Add items using a loop
for i in range(n):
    key = input("Enter key: ")
    value = input("Enter value: ")
    student[key] = value

# Display the Dictionary
print(student)