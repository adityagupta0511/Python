# ---------------- Python Dictionary - Updating Items ----------------
"""
Definition:
-----------
Updating Items means changing the value of an existing key in a Dictionary.
Python provides direct assignment and the update() method to update Dictionary items.

Syntax:
-------
dictionary[key] = new_value
dictionary.update({key: new_value})
dictionary.update({key1: value1, key2: value2})

Examples:
---------
student = {"name": "Rahul", "age": 20}
student["age"] = 21
student.update({"name": "Amit"})
student.update({"age": 22, "city": "Delhi"})

Logic:
------
Step 1: Create a Dictionary with key-value pairs.
Step 2: Select the key whose value you want to change.
Step 3: Assign a new value to the existing key.
Step 4: The old value is replaced by the new value.
Step 5: Use update() when you want to update one or multiple items.

Important Points:
-----------------
1. Use dictionary[key] = new_value to update an existing item.
2. Use update() to update one or multiple items.
3. Updating an existing key replaces its old value.
4. If the key does not exist, dictionary[key] = value adds a new item.
5. update() also adds a new key if the key does not already exist.
6. Updating a Dictionary changes the original Dictionary.
7. Dictionary keys must be unique.
"""


# ---------------- Concept 1: Updating an Item Using [] ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Update the age
student["age"] = 21

# Display the Dictionary
print(student)



# ---------------- Concept 2: Updating Multiple Items ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Update multiple values
student["name"] = "Amit"
student["age"] = 21
student["course"] = "Java"

# Display the Dictionary
print(student)



# ---------------- Concept 3: Updating an Item Using update() ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Update the name
student.update({"name": "Amit"})

# Display the Dictionary
print(student)



# ---------------- Concept 4: Updating Multiple Items Using update() ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Update multiple items
student.update({
    "name": "Amit",
    "age": 21,
    "course": "Java"
})

# Display the Dictionary
print(student)



# ---------------- Concept 5: Updating a Value Using a Variable ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Store the new value in a variable
new_age = 21

# Update the age
student["age"] = new_age

# Display the Dictionary
print(student)



# ---------------- Concept 6: Updating an Item Using User Input ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Take the new age from the user
new_age = int(input("Enter new age: "))

# Update the age
student["age"] = new_age

# Display the Dictionary
print(student)



# ---------------- Concept 7: Adding vs Updating an Item ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20
}

# Existing key → updates the value
student["age"] = 21

# New key → adds a new item
student["city"] = "Delhi"

# Display the Dictionary
print(student)