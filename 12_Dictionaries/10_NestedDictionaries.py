# ---------------- Python - Nested Dictionaries ----------------
"""
Definition:
-----------
A Nested Dictionary is a Dictionary that contains another Dictionary as a value.
It is used to store complex or hierarchical data.

Syntax:
-------
dictionary = {
    "key1": {
        "key2": "value"
    }
}

Examples:
---------
student = {
    "name": "Rahul",
    "details": {
        "age": 20,
        "city": "Delhi"
    }
}

print(student["details"]["age"])

Logic:
------
Step 1: Create an outer Dictionary.
Step 2: Create an inner Dictionary as a value.
Step 3: Use multiple keys to access nested values.
Step 4: Update or add values using the required keys.
Step 5: Use nested loops when processing multiple nested Dictionaries.

Important Points:
-----------------
1. A Dictionary can contain another Dictionary as a value.
2. Nested Dictionaries are useful for representing hierarchical data.
3. Use multiple keys to access deeply nested values.
4. Nested Dictionary values can be added, updated, or removed.
5. Nested Dictionaries can contain multiple levels.
6. Nested Dictionaries are commonly used when working with structured data.
"""


# ---------------- Concept 1: Creating a Nested Dictionary ----------------

# Create a Nested Dictionary
student = {
    "name": "Rahul",
    "details": {
        "age": 20,
        "city": "Delhi"
    }
}

# Display the Nested Dictionary
print(student)



# ---------------- Concept 2: Accessing a Nested Dictionary ----------------

# Create a Nested Dictionary
student = {
    "name": "Rahul",
    "details": {
        "age": 20,
        "city": "Delhi"
    }
}

# Access the inner Dictionary
print(student["details"])



# ---------------- Concept 3: Accessing Nested Values ----------------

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



# ---------------- Concept 4: Updating Nested Values ----------------

# Create a Nested Dictionary
student = {
    "name": "Rahul",
    "details": {
        "age": 20,
        "city": "Delhi"
    }
}

# Update a nested value
student["details"]["age"] = 21

# Display the Dictionary
print(student)



# ---------------- Concept 5: Adding Items to a Nested Dictionary ----------------

# Create a Nested Dictionary
student = {
    "name": "Rahul",
    "details": {
        "age": 20,
        "city": "Delhi"
    }
}

# Add a new item to the inner Dictionary
student["details"]["course"] = "Python"

# Display the Dictionary
print(student)



# ---------------- Concept 6: Removing Items from a Nested Dictionary ----------------

# Create a Nested Dictionary
student = {
    "name": "Rahul",
    "details": {
        "age": 20,
        "city": "Delhi",
        "course": "Python"
    }
}

# Remove an item from the inner Dictionary
del student["details"]["course"]

# Display the Dictionary
print(student)



# ---------------- Concept 7: Multiple Nested Dictionaries ----------------

# Create a Dictionary containing multiple student Dictionaries
students = {
    "student1": {
        "name": "Rahul",
        "age": 20
    },
    "student2": {
        "name": "Amit",
        "age": 21
    },
    "student3": {
        "name": "Priya",
        "age": 19
    }
}

# Display the Dictionary
print(students)



# ---------------- Concept 8: Accessing Values from Multiple Nested Dictionaries ----------------

# Create a Dictionary containing multiple students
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

# Access values from nested Dictionaries
print(students["student1"]["name"])
print(students["student1"]["age"])

print(students["student2"]["name"])
print(students["student2"]["age"])



# ---------------- Concept 9: Looping Through Nested Dictionaries ----------------

# Create a Dictionary containing multiple students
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



# ---------------- Concept 10: Multiple Levels of Nested Dictionaries ----------------

# Create a deeply nested Dictionary
company = {
    "employee": {
        "personal": {
            "name": "Rahul",
            "age": 25
        },
        "work": {
            "department": "IT",
            "salary": 50000
        }
    }
}

# Access deeply nested values
print(company["employee"]["personal"]["name"])
print(company["employee"]["personal"]["age"])
print(company["employee"]["work"]["department"])
print(company["employee"]["work"]["salary"])