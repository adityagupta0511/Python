# ---------------- Python - Looping Through Dictionaries ----------------
"""
Definition:
-----------
Looping Through a Dictionary means visiting and processing its keys,
values, or key-value pairs one by one using a loop.

Syntax:
-------
for key in dictionary:
    statement

for key in dictionary.keys():
    statement

for value in dictionary.values():
    statement

for key, value in dictionary.items():
    statement

Examples:
---------
student = {"name": "Rahul", "age": 20, "course": "Python"}

for key in student:
    print(key)

for value in student.values():
    print(value)

for key, value in student.items():
    print(key, value)

Logic:
------
Step 1: Create a Dictionary.
Step 2: Use a for loop to iterate through the Dictionary.
Step 3: Access keys, values, or both key and value.
Step 4: Perform the required operation for each item.

Important Points:
-----------------
1. A for loop directly iterates over Dictionary keys.
2. Use values() to loop through only values.
3. Use items() to loop through both keys and values.
4. Use keys() when you want to explicitly loop through keys.
5. items() is commonly used when both key and value are needed.
6. Dictionary order follows insertion order in modern Python.
"""


# ---------------- Concept 1: Looping Through Dictionary Keys ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Loop through the Dictionary
for key in student:
    print(key)



# ---------------- Concept 2: Looping Through Keys Using keys() ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Loop through all keys
for key in student.keys():
    print(key)



# ---------------- Concept 3: Looping Through Dictionary Values ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Loop through all values
for value in student.values():
    print(value)



# ---------------- Concept 4: Looping Through Key-Value Pairs ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Loop through keys and values
for key, value in student.items():
    print(key, value)



# ---------------- Concept 5: Printing Key and Value Together ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Loop through key-value pairs
for key, value in student.items():
    print(f"{key}: {value}")



# ---------------- Concept 6: Looping Through Dictionary with Conditions ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "marks": 85
}

# Check the value of marks
for key, value in student.items():
    if key == "marks":
        print("Marks:", value)



# ---------------- Concept 7: Looping Through Nested Dictionary ----------------

# Create a nested Dictionary
students = {
    "student1": {
        "name": "Rahul",
        "age": 20
    },
    "student2": {
        "name": "Amit",
        "age": 21
    }
}

# Loop through the outer Dictionary
for student_id, details in students.items():
    print(student_id)

    # Loop through the inner Dictionary
    for key, value in details.items():
        print(key, ":", value)



# ---------------- Concept 8: Looping Through Dictionary to Calculate a Result ----------------

# Create a Dictionary
marks = {
    "Math": 80,
    "English": 75,
    "Science": 90
}

# Calculate total marks
total = 0

for mark in marks.values():
    total += mark

# Display the total
print("Total Marks:", total)