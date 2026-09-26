# ---------------- Python Dictionary Methods ----------------
"""
Definition:
-----------
Dictionary Methods are built-in methods used to access, add, update, remove,
and manage key-value pairs in a Python Dictionary.

Syntax:
-------
dictionary.keys()
dictionary.values()
dictionary.items()
dictionary.get(key)
dictionary.update(dictionary2)
dictionary.pop(key)
dictionary.popitem()
dictionary.clear()
dictionary.setdefault(key, value)
dictionary.copy()

Examples:
---------
student.keys()
student.values()
student.items()
student.get("name")
student.update({"age": 21})
student.pop("age")
student.popitem()
student.clear()
student.setdefault("city", "Delhi")
new_student = student.copy()

Logic:
------
Step 1: Create a Dictionary.
Step 2: Use access methods such as keys(), values(), items(), and get().
Step 3: Use update() and setdefault() to add or update items.
Step 4: Use pop(), popitem(), and clear() to remove items.
Step 5: Use copy() to create a separate copy of the Dictionary.

Important Points:
-----------------
1. keys() returns all keys.
2. values() returns all values.
3. items() returns all key-value pairs.
4. get() safely accesses a value using a key.
5. update() adds or updates key-value pairs.
6. pop() removes a specific item and returns its value.
7. popitem() removes and returns the last inserted key-value pair.
8. clear() removes all items from the Dictionary.
9. setdefault() returns the value of a key and adds it if the key does not exist.
10. copy() creates a shallow copy of the Dictionary.
11. Methods such as keys(), values(), and items() return view objects.
"""


# ---------------- Concept 1: keys() Method ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Get all keys
print(student.keys())

# Convert keys into a list
print(list(student.keys()))



# ---------------- Concept 2: values() Method ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Get all values
print(student.values())

# Convert values into a list
print(list(student.values()))



# ---------------- Concept 3: items() Method ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Get all key-value pairs
print(student.items())

# Convert items into a list
print(list(student.items()))



# ---------------- Concept 4: get() Method ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Access an existing value
print(student.get("name"))

# Access a missing key
print(student.get("city"))

# Provide a default value
print(student.get("city", "Not Found"))



# ---------------- Concept 5: update() Method ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Add a new item
student.update({"course": "Python"})

# Update an existing item
student.update({"age": 21})

# Display the Dictionary
print(student)



# ---------------- Concept 6: pop() Method ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Remove an item
removed_value = student.pop("age")

# Display the removed value
print(removed_value)

# Display the Dictionary
print(student)



# ---------------- Concept 7: popitem() Method ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Remove the last inserted item
removed_item = student.popitem()

# Display the removed item
print(removed_item)

# Display the Dictionary
print(student)



# ---------------- Concept 8: clear() Method ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Remove all items
student.clear()

# Display the Dictionary
print(student)



# ---------------- Concept 9: setdefault() Method ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Access an existing key
print(student.setdefault("name", "Amit"))

# Add a new key because it does not exist
print(student.setdefault("city", "Delhi"))

# Display the Dictionary
print(student)



# ---------------- Concept 10: copy() Method ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Create a copy of the Dictionary
new_student = student.copy()

# Display both Dictionaries
print(student)
print(new_student)



# ---------------- Concept 11: Dictionary Methods with for Loop ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Loop through keys and values
for key, value in student.items():
    print(key, ":", value)