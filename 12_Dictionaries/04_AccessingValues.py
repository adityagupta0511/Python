# ---------------- Python Dictionary - Accessing Values ----------------
"""
Definition:
-----------
Accessing Values means retrieving the value associated with a specific key
from a Dictionary.

Syntax:
-------
dictionary[key]
dictionary.get(key)
dictionary.get(key, default_value)

Examples:
---------
student = {"name": "Rahul", "age": 20, "course": "Python"}
print(student["name"])
print(student.get("age"))
print(student.get("city", "Not Found"))

Logic:
------
Step 1: Create a Dictionary with key-value pairs.
Step 2: Choose the key whose value you want to access.
Step 3: Use [] for direct access.
Step 4: Use get() for safe access.
Step 5: Use a default value with get() when the key may not exist.

Important Points:
-----------------
1. Use dictionary[key] to directly access a value.
2. If the key does not exist, [] raises a KeyError.
3. get() returns the value if the key exists.
4. get() returns None if the key does not exist.
5. get() can return a custom default value.
6. Dictionary keys are case-sensitive.
7. Nested values can be accessed using multiple keys.
"""


# ---------------- Concept 1: Accessing a Value Using [] ----------------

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



# ---------------- Concept 2: Accessing a Value Using get() ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Access values using get()
print(student.get("name"))
print(student.get("age"))
print(student.get("course"))



# ---------------- Concept 3: Using get() with a Default Value ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Access an existing key
print(student.get("name", "Not Found"))

# Access a missing key
print(student.get("city", "Not Found"))



# ---------------- Concept 4: Difference Between [] and get() ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Direct access
print(student["name"])

# Safe access
print(student.get("name"))

# Missing key with get()
print(student.get("city"))



# ---------------- Concept 5: Accessing Nested Dictionary Values ----------------

# Create a Nested Dictionary
student = {
    "name": "Rahul",
    "details": {
        "age": 20,
        "city": "Delhi"
    }
}

# Access nested values
print(student["details"]["age"])
print(student["details"]["city"])



# ---------------- Concept 6: Accessing Values Using a Variable as Key ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Store the key in a variable
key = "name"

# Access the value using the variable
print(student[key])



# ---------------- Concept 7: Accessing Values Using a Loop ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Loop through key-value pairs
for key, value in student.items():
    print(key, ":", value)