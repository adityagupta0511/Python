# ---------------- Python Dictionary - Keys and Values ----------------
"""
Definition:
-----------
A Dictionary stores data in the form of key-value pairs.
A key is used to identify and access its corresponding value.

Syntax:
-------
dictionary = {key1: value1, key2: value2}
dictionary.keys()
dictionary.values()
dictionary.items()

Examples:
---------
student = {"name": "Rahul", "age": 20, "course": "Python"}
print(student["name"])
print(student.keys())
print(student.values())

Logic:
------
Step 1: Create a Dictionary using key-value pairs.
Step 2: Use a key to access its corresponding value.
Step 3: Use keys() to get all keys.
Step 4: Use values() to get all values.
Step 5: Use items() to get both keys and values.

Important Points:
-----------------
1. A Dictionary stores data as key-value pairs.
2. Keys must be unique.
3. Keys must be immutable, such as strings, numbers, or tuples.
4. Values can be of any data type.
5. Use dictionary[key] to access a value.
6. keys() returns all keys.
7. values() returns all values.
8. items() returns all key-value pairs.
9. Dictionary keys are case-sensitive.
"""


# ---------------- Concept 1: Understanding Keys and Values ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# "name", "age", and "course" are keys
# "Rahul", 20, and "Python" are values

# Display the Dictionary
print(student)



# ---------------- Concept 2: Accessing a Value Using a Key ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Access values using keys
print(student["name"])
print(student["age"])
print(student["course"])



# ---------------- Concept 3: Getting All Keys Using keys() ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Get all keys
print(student.keys())



# ---------------- Concept 4: Getting All Values Using values() ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Get all values
print(student.values())



# ---------------- Concept 5: Getting Keys and Values Using items() ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Get all key-value pairs
print(student.items())



# ---------------- Concept 6: Looping Through Keys and Values ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Loop through key-value pairs
for key, value in student.items():
    print(key, ":", value)



# ---------------- Concept 7: Checking Whether a Key Exists ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Check whether a key exists
print("name" in student)
print("city" in student)



# ---------------- Concept 8: Accessing a Value Using get() ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Access an existing value
print(student.get("name"))

# Access a missing key safely
print(student.get("city"))

# Provide a default value
print(student.get("city", "Not Found"))