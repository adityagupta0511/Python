# ---------------- Python Dictionary - Removing Items ----------------
"""
Definition:
-----------
Removing Items means deleting key-value pairs from a Dictionary.
Python provides several methods and statements to remove items from a Dictionary.

Syntax:
-------
del dictionary[key]
dictionary.pop(key)
dictionary.pop(key, default_value)
dictionary.popitem()
dictionary.clear()

Examples:
---------
student = {"name": "Rahul", "age": 20, "course": "Python"}
del student["age"]
student.pop("course")
student.popitem()
student.clear()

Logic:
------
Step 1: Create a Dictionary with key-value pairs.
Step 2: Select the item you want to remove.
Step 3: Use del or pop() to remove a specific item.
Step 4: Use popitem() to remove the last inserted item.
Step 5: Use clear() to remove all items from the Dictionary.

Important Points:
-----------------
1. del removes an item using its key.
2. pop() removes an item using its key and returns its value.
3. pop(key) raises KeyError if the key does not exist.
4. pop(key, default) avoids KeyError when the key does not exist.
5. popitem() removes and returns the last inserted key-value pair.
6. clear() removes all items but keeps the Dictionary.
7. del can also be used to delete the entire Dictionary.
"""


# ---------------- Concept 1: Removing an Item Using del ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Remove the age item
del student["age"]

# Display the Dictionary
print(student)



# ---------------- Concept 2: Removing an Item Using pop() ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Remove the age item
removed_value = student.pop("age")

# Display the removed value
print(removed_value)

# Display the Dictionary
print(student)



# ---------------- Concept 3: pop() with a Default Value ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Remove an existing key
print(student.pop("age", "Key not found"))

# Try to remove a missing key
print(student.pop("city", "Key not found"))

# Display the Dictionary
print(student)



# ---------------- Concept 4: Removing the Last Item Using popitem() ----------------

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



# ---------------- Concept 5: Removing All Items Using clear() ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Remove all items
student.clear()

# Display the empty Dictionary
print(student)



# ---------------- Concept 6: Removing Multiple Specific Items ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python",
    "city": "Delhi"
}

# Remove multiple items
del student["age"]
student.pop("city")

# Display the Dictionary
print(student)



# ---------------- Concept 7: Removing an Item from a Nested Dictionary ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "details": {
        "age": 20,
        "city": "Delhi"
    }
}

# Remove city from the nested Dictionary
del student["details"]["city"]

# Display the Dictionary
print(student)