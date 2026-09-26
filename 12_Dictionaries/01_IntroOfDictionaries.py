# ---------------- Python Dictionaries - Introduction ----------------
"""
Definition:
-----------
A Dictionary is a built-in Python data structure used to store data in
key-value pairs.
Each key is used to identify and access its corresponding value.
Dictionaries are written using curly braces {}.

Syntax:
-------
dictionary = {
    key1: value1,
    key2: value2
}

Examples:
---------
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

Logic:
------
Step 1: Create a Dictionary using curly braces {}.
Step 2: Store data as key-value pairs.
Step 3: Use a key to access its corresponding value.
Step 4: Add, update, or remove items using Dictionary operations.
Step 5: Use Dictionary methods to work with keys, values, and items.

Important Points:
-----------------
1. A Dictionary stores data in key-value pairs.
2. Each key must be unique.
3. Keys must be immutable data types such as strings, numbers, or tuples.
4. Values can be of any data type.
5. Dictionaries are mutable, so their contents can be changed.
6. Dictionaries are accessed using keys, not numerical indexes.
7. Modern Python Dictionaries preserve insertion order.
8. Dictionaries can contain lists, sets, tuples, and other Dictionaries as values.
9. An empty Dictionary is created using {}.
10. Dictionaries are useful for storing structured and related data.
"""


# ---------------- Concept 1: Creating a Dictionary ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Display the Dictionary
print(student)



# ---------------- Concept 2: Understanding Key-Value Pairs ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# "name" and "age" are keys
# "Rahul" and 20 are values

# Display the values using their keys
print(student["name"])
print(student["age"])



# ---------------- Concept 3: Accessing Dictionary Values Using Keys ----------------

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



# ---------------- Concept 4: Dictionary with Different Data Types ----------------

# Create a Dictionary containing different types of values
student = {
    "name": "Rahul",
    "age": 20,
    "marks": 85.5,
    "is_passed": True
}

# Display the Dictionary
print(student)



# ---------------- Concept 5: Dictionary with a List as a Value ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "subjects": ["Python", "Java", "SQL"]
}

# Display the Dictionary
print(student)

# Access the list
print(student["subjects"])



# ---------------- Concept 6: Dictionary with Another Dictionary as a Value ----------------

# Create a Nested Dictionary
student = {
    "name": "Rahul",
    "details": {
        "age": 20,
        "city": "Delhi"
    }
}

# Display the Dictionary
print(student)

# Access nested data
print(student["details"]["age"])



# ---------------- Concept 7: Creating an Empty Dictionary ----------------

# Create an empty Dictionary
student = {}

# Display the Dictionary
print(student)



# ---------------- Concept 8: Adding an Item to a Dictionary ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Add a new key-value pair
student["course"] = "Python"

# Display the Dictionary
print(student)



# ---------------- Concept 9: Updating an Item in a Dictionary ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Update the existing value
student["age"] = 21

# Display the Dictionary
print(student)



# ---------------- Concept 10: Removing an Item from a Dictionary ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Remove an item
del student["age"]

# Display the Dictionary
print(student)



# ---------------- Concept 11: Checking Whether a Key Exists ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Check whether a key exists
print("name" in student)
print("city" in student)



# ---------------- Concept 12: Finding the Number of Items ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Find the number of key-value pairs
print(len(student))



# ---------------- Concept 13: Looping Through a Dictionary ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Loop through the Dictionary
for key, value in student.items():
    print(key, ":", value)