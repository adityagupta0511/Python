# ---------------- json.load(), json.dump(), json.loads(), json.dumps() ----------------

"""
Definition:
-----------
Python's json module provides four important functions for working with JSON data.

json.load()   -> Reads JSON data from a file and converts it to a Python object.
json.dump()   -> Writes a Python object to a JSON file.
json.loads()  -> Reads JSON data from a string and converts it to a Python object.
json.dumps()  -> Converts a Python object into a JSON string.

The main difference is:
File  -> load() / dump()
String -> loads() / dumps()

Syntax:
-------
json.load(file)
json.dump(python_object, file)

json.loads(json_string)
json.dumps(python_object)

Examples:
---------
json.load()   -> JSON file to Python object
json.dump()   -> Python object to JSON file
json.loads()  -> JSON string to Python object
json.dumps()  -> Python object to JSON string

Logic:
------
Step 1: Import the json module.
Step 2: Use load() or dump() when working with a JSON file.
Step 3: Use loads() or dumps() when working with a JSON string.
Step 4: JSON data is converted into appropriate Python data types.
Step 5: Process or modify the Python data as required.

Important Points:
-----------------
1. load() reads JSON from a file.
2. dump() writes JSON to a file.
3. loads() reads JSON from a string.
4. dumps() converts Python data into a JSON string.
5. load() and loads() convert JSON into Python objects.
6. dump() and dumps() convert Python objects into JSON format.
7. "s" in loads() and dumps() refers to "string".
8. indent=4 can be used with dump() and dumps() for readable JSON formatting.
"""


# ---------------- Concept 1: json.loads() ----------------

import json


# JSON data stored as a string
json_string = '{"name": "Aditya", "age": 20, "marks": 90}'

# Convert JSON string into a Python dictionary
student = json.loads(json_string)

print(student)

print("Name:", student["name"])
print("Age:", student["age"])
print("Marks:", student["marks"])



# ---------------- Concept 2: json.dumps() ----------------

import json


# Create a Python dictionary
student = {
    "name": "Aditya",
    "age": 20,
    "marks": 90
}

# Convert Python dictionary into a JSON string
json_string = json.dumps(student)

print(json_string)



# ---------------- Concept 3: json.dumps() with indent ----------------

import json


student = {
    "name": "Aditya",
    "age": 20,
    "marks": 90,
    "skills": ["Python", "Java", "SQL"]
}

# Format JSON for better readability
json_string = json.dumps(student, indent=4)

print(json_string)



# ---------------- Concept 4: json.load() ----------------

import json


# Create a JSON file first
student = {
    "name": "Aditya",
    "age": 20,
    "marks": 90
}

with open("student.json", "w") as file:
    json.dump(student, file)


# Read JSON data from the file
with open("student.json", "r") as file:
    data = json.load(file)

print(data)

print("Name:", data["name"])
print("Age:", data["age"])
print("Marks:", data["marks"])



# ---------------- Concept 5: json.dump() ----------------

import json


student = {
    "name": "Aditya",
    "age": 20,
    "marks": 90,
    "skills": ["Python", "Java", "SQL"]
}


# Write Python dictionary into a JSON file
with open("student.json", "w") as file:
    json.dump(student, file, indent=4)


print("JSON file created successfully")



# ---------------- Concept 6: json.dump() and json.load() Together ----------------

import json


students = [
    {
        "name": "Aditya",
        "age": 20,
        "marks": 90
    },
    {
        "name": "Rahul",
        "age": 21,
        "marks": 85
    }
]


# Write Python data to JSON file
with open("students.json", "w") as file:
    json.dump(students, file, indent=4)


# Read JSON data from the file
with open("students.json", "r") as file:
    data = json.load(file)


for student in data:
    print("Name:", student["name"])
    print("Marks:", student["marks"])



# ---------------- Concept 7: json.loads() and json.dumps() Together ----------------

import json


student = {
    "name": "Aditya",
    "age": 20,
    "marks": 90
}

# Convert Python object to JSON string
json_string = json.dumps(student)

print("JSON String:", json_string)

# Convert JSON string back to Python object
python_data = json.loads(json_string)

print("Python Object:", python_data)



# ---------------- Concept 8: Difference Between All Four Functions ----------------

"""
Function      Input                  Output
------------------------------------------------
json.load()   JSON file              Python object
json.dump()   Python object + file   JSON file
json.loads()  JSON string            Python object
json.dumps()  Python object          JSON string


Easy Way to Remember:
---------------------
load()   -> File  -> Python
dump()   -> Python -> File

loads()  -> String -> Python
dumps()  -> Python -> String

"s" means String.
"""

import json


student = {
    "name": "Aditya",
    "age": 20
}

# Python -> JSON String
json_string = json.dumps(student)

# JSON String -> Python
python_data = json.loads(json_string)

print("JSON String:", json_string)
print("Python Data:", python_data)