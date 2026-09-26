# ---------------- Python - Creating Dictionaries ----------------
"""
Definition:
-----------
Creating a Dictionary means creating a collection of key-value pairs.
A Dictionary is created using curly braces {}.
Each key is connected to a value using a colon (:).

Syntax:
-------
dictionary = {key1: value1, key2: value2, key3: value3}
dictionary = dict()

Examples:
---------
student = {"name": "Rahul", "age": 20, "course": "Python"}
numbers = {1: "One", 2: "Two", 3: "Three"}
student = dict(name="Rahul", age=20, course="Python")

Logic:
------
Step 1: Use curly braces {} to create a Dictionary.
Step 2: Write a key followed by a colon (:).
Step 3: Write the value after the colon.
Step 4: Separate multiple key-value pairs using commas.
Step 5: Use dict() when creating a Dictionary with keyword arguments or another mapping/iterable.

Important Points:
-----------------
1. A Dictionary stores data as key-value pairs.
2. Keys must be unique.
3. Keys must be immutable, such as strings, numbers, or tuples.
4. Values can be of any data type.
5. An empty Dictionary is created using {}.
6. dict() can also be used to create a Dictionary.
7. If the same key is repeated, the last value is kept.
8. Dictionaries are mutable, so items can be added, updated, and removed.
"""


# ---------------- Concept 1: Creating a Dictionary Using {} ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Display the Dictionary
print(student)



# ---------------- Concept 2: Creating an Empty Dictionary ----------------

# Create an empty Dictionary
student = {}

# Display the Dictionary
print(student)



# ---------------- Concept 3: Creating a Dictionary Using dict() ----------------

# Create a Dictionary using dict()
student = dict()

# Display the Dictionary
print(student)



# ---------------- Concept 4: Creating a Dictionary Using Keyword Arguments ----------------

# Create a Dictionary using dict()
student = dict(
    name="Rahul",
    age=20,
    course="Python"
)

# Display the Dictionary
print(student)



# ---------------- Concept 5: Creating a Dictionary with Different Data Types ----------------

# Create a Dictionary with different types of values
student = {
    "name": "Rahul",
    "age": 20,
    "marks": 85.5,
    "passed": True
}

# Display the Dictionary
print(student)



# ---------------- Concept 6: Creating a Dictionary from Two Lists ----------------

# Create two lists
keys = ["name", "age", "course"]
values = ["Rahul", 20, "Python"]

# Create a Dictionary using zip()
student = dict(zip(keys, values))

# Display the Dictionary
print(student)



# ---------------- Concept 7: Creating a Dictionary from a List of Tuples ----------------

# Create a list of key-value tuples
data = [
    ("name", "Rahul"),
    ("age", 20),
    ("course", "Python")
]

# Create a Dictionary
student = dict(data)

# Display the Dictionary
print(student)



# ---------------- Concept 8: Creating a Dictionary with an Existing Dictionary ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Create another Dictionary from the existing Dictionary
new_student = dict(student)

# Display the new Dictionary
print(new_student)



# ---------------- Concept 9: Creating a Dictionary with Duplicate Keys ----------------

# Create a Dictionary with duplicate keys
student = {
    "name": "Rahul",
    "age": 20,
    "name": "Amit"
}

# The last value of the duplicate key is kept
print(student)



# ---------------- Concept 10: Creating a Dictionary with a Nested Dictionary ----------------

# Create a Dictionary containing another Dictionary
student = {
    "name": "Rahul",
    "details": {
        "age": 20,
        "city": "Delhi"
    }
}

# Display the Dictionary
print(student)