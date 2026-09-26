# ---------------- JSON Introduction ----------------

"""
Definition:
-----------
JSON stands for JavaScript Object Notation.
It is a lightweight text-based format used to store and exchange structured
data between applications.
JSON is commonly used for APIs, configuration files, web applications,
databases, and data exchange.

JSON data is written using key-value pairs, arrays, strings, numbers,
booleans, and null values.

Syntax:
-------
{
    "key": "value",
    "number": 100,
    "active": true,
    "items": ["Python", "Java"],
    "data": null
}

Examples:
---------
{
    "name": "Aditya",
    "age": 20,
    "marks": 90,
    "is_student": true
}

Logic:
------
Step 1: Represent data in a structured JSON format.
Step 2: Use double quotes for JSON keys and string values.
Step 3: Use objects for key-value data.
Step 4: Use arrays for collections of values.
Step 5: Convert JSON data to Python objects when processing it in Python.
Step 6: Convert Python objects to JSON when sending or storing JSON data.

Important Points:
-----------------
1. JSON stands for JavaScript Object Notation.
2. JSON is commonly used for data exchange between applications.
3. JSON objects use key-value pairs.
4. JSON strings must use double quotes.
5. JSON supports objects, arrays, strings, numbers, booleans, and null.
6. Python provides the built-in json module for working with JSON.
7. JSON objects are commonly converted to Python dictionaries.
8. JSON arrays are commonly converted to Python lists.
"""


# ---------------- Concept 1: Basic JSON Structure ----------------

"""
Example JSON:
-------------
{
    "name": "Aditya",
    "age": 20,
    "marks": 90
}

Structure:
----------
"name"  -> Key
"Aditya" -> Value
"age"   -> Key
20      -> Value
"""


# ---------------- Concept 2: JSON Object ----------------

"""
A JSON object is represented using curly braces {}.

Example:
--------
{
    "name": "Aditya",
    "age": 20,
    "city": "Delhi"
}
"""


# ---------------- Concept 3: JSON Array ----------------

"""
A JSON array is represented using square brackets [].

Example:
--------
{
    "name": "Aditya",
    "skills": ["Python", "Java", "SQL"]
}
"""


# ---------------- Concept 4: JSON Data Types ----------------

"""
JSON supports the following main data types:

String:
--------
"Aditya"

Number:
-------
20
95.5

Boolean:
--------
true
false

Null:
-----
null

Object:
-------
{"name": "Aditya"}

Array:
------
["Python", "Java", "SQL"]
"""


# ---------------- Concept 5: JSON vs Python Data Types ----------------

"""
JSON              Python
-------------------------
object        ->  dict
array         ->  list
string        ->  str
number        ->  int / float
true          ->  True
false         ->  False
null          ->  None
"""


# ---------------- Concept 6: Python Dictionary and JSON Object ----------------

import json


# Create a Python dictionary
student = {
    "name": "Aditya",
    "age": 20,
    "marks": 90,
    "is_student": True
}

# Convert Python dictionary to JSON
json_data = json.dumps(student)

print(json_data)



# ---------------- Concept 7: JSON String to Python Object ----------------

import json


# JSON data stored as a string
json_data = '{"name": "Aditya", "age": 20, "marks": 90}'

# Convert JSON string to Python dictionary
student = json.loads(json_data)

print(student)
print("Name:", student["name"])
print("Age:", student["age"])
print("Marks:", student["marks"])



# ---------------- Concept 8: Nested JSON Data ----------------

import json


# Create nested Python data
student = {
    "name": "Aditya",
    "age": 20,
    "address": {
        "city": "Delhi",
        "country": "India"
    },
    "skills": ["Python", "Java", "SQL"]
}

# Convert Python data to JSON
json_data = json.dumps(student, indent=4)

print(json_data)