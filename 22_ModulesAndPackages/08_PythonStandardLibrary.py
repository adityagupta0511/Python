# ---------------- Python Standard Library ----------------

"""
Definition:
-----------
The Python Standard Library is a collection of built-in modules and packages
that come with Python. It provides ready-made functionality for common tasks
without requiring separate installation.

Syntax:
-------
import module_name
from module_name import function_name
import module_name as alias

Examples:
---------
import math
print(math.sqrt(25))

import random
print(random.randint(1, 10))

from datetime import datetime
print(datetime.now())

Logic:
------
Step 1: Identify the task you need to perform.
Step 2: Check whether Python's Standard Library provides a module for it.
Step 3: Import the required module or function.
Step 4: Use its functions, classes, or constants.
Step 5: Avoid installing an external package when the Standard Library already provides the required functionality.

Important Points:
-----------------
1. The Standard Library comes with Python.
2. Most Standard Library modules require no separate installation.
3. It contains modules for mathematics, dates, files, JSON, regular expressions, operating-system tasks, and more.
4. Common modules include math, random, datetime, os, pathlib, sys, json, re, collections, itertools, functools, and statistics.
5. You should learn the most commonly used modules instead of memorizing the entire Standard Library.
6. The Standard Library is different from third-party libraries such as NumPy, Pandas, and Requests.
"""


# ---------------- Concept 1: math Module ----------------

import math

# Calculate the square root
print(math.sqrt(25))

# Calculate the ceiling value
print(math.ceil(4.2))

# Calculate the floor value
print(math.floor(4.8))



# ---------------- Concept 2: random Module ----------------

import random

# Generate a random integer
print(random.randint(1, 10))

# Select a random item
fruits = ["Apple", "Banana", "Mango"]
print(random.choice(fruits))



# ---------------- Concept 3: datetime Module ----------------

from datetime import datetime

# Get the current date and time
now = datetime.now()

print(now)

# Get only the date
print(now.date())

# Get only the time
print(now.time())



# ---------------- Concept 4: os and pathlib Modules ----------------

import os
from pathlib import Path

# Get the current working directory
print(os.getcwd())

# Create a Path object
file_path = Path("example.txt")

# Check whether the file exists
print(file_path.exists())



# ---------------- Concept 5: sys Module ----------------

import sys

# Get the Python version
print(sys.version)

# Get command-line arguments
print(sys.argv)



# ---------------- Concept 6: json Module ----------------

import json

student = {
    "name": "Aditya",
    "age": 20,
    "marks": 95
}

# Convert Python object into JSON string
json_data = json.dumps(student)

print(json_data)

# Convert JSON string back into Python object
python_data = json.loads(json_data)

print(python_data)



# ---------------- Concept 7: re Module ----------------

import re

text = "My phone number is 9876543210"

# Find digits from the text
numbers = re.findall(r"\d+", text)

print(numbers)



# ---------------- Concept 8: collections Module ----------------

from collections import Counter

numbers = [1, 2, 2, 3, 3, 3]

# Count the frequency of each element
count = Counter(numbers)

print(count)



# ---------------- Concept 9: itertools Module ----------------

import itertools

numbers = [1, 2, 3]

# Create combinations of two elements
combinations = itertools.combinations(numbers, 2)

print(list(combinations))



# ---------------- Concept 10: functools Module ----------------

from functools import reduce

numbers = [1, 2, 3, 4]

# Reduce all values to one result
result = reduce(lambda a, b: a + b, numbers)

print(result)



# ---------------- Concept 11: statistics Module ----------------

import statistics

marks = [80, 85, 90, 95, 100]

# Calculate the average
print(statistics.mean(marks))

# Calculate the median
print(statistics.median(marks))



# ---------------- Concept 12: Important Standard Library Modules ----------------

"""
math          -> Mathematical operations
random        -> Random numbers and selections
datetime      -> Date and time
os            -> Operating-system operations
pathlib       -> File and directory paths
sys           -> Python interpreter/system information
json          -> JSON data handling
re            -> Regular expressions
collections   -> Specialized data structures
itertools     -> Iterator-based tools
functools     -> Higher-order functions and utilities
statistics    -> Statistical calculations
csv           -> CSV file handling
sqlite3       -> SQLite databases
typing        -> Type hints
time          -> Time-related operations
subprocess    -> Run external programs
shutil        -> File and directory operations
"""