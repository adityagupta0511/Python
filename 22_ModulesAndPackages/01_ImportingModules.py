# ---------------- Importing Modules ----------------

"""
Definition:
-----------
Importing Modules means bringing code from another Python module into the
current Python program.
A module is a Python file containing functions, classes, variables, or other
reusable code.

Python provides many built-in modules such as math, random, datetime, os,
json, and re.
We can also create and import our own modules.

Syntax:
-------
import module_name
import module_name as alias
from module_name import name
from module_name import name as alias
from module_name import *

Examples:
---------
import math
print(math.sqrt(25))

from math import sqrt
print(sqrt(25))

import math as m
print(m.pi)

Logic:
------
Step 1: Identify the module whose code you want to use.
Step 2: Import the module using import or from ... import.
Step 3: Access its functions, classes, or variables.
Step 4: Use an alias when a shorter name is useful.
Step 5: Reuse the imported code instead of writing it again.

Important Points:
-----------------
1. A module is a Python file containing reusable code.
2. import module_name imports the complete module.
3. from module_name import name imports a specific item.
4. as is used to create an alias for a module or imported item.
5. Python has many built-in modules.
6. You can create and import your own modules.
7. import module_name keeps the module namespace separate.
8. Avoid from module_name import * because it can make code harder to understand.
"""


# ---------------- Concept 1: Importing a Complete Module ----------------

import math


# Access the function using the module name
result = math.sqrt(25)

print("Square Root:", result)



# ---------------- Concept 2: Importing Multiple Modules ----------------

import math
import random


# Use functions from different modules
print("Square Root:", math.sqrt(16))
print("Random Number:", random.randint(1, 10))



# ---------------- Concept 3: Importing a Specific Function ----------------

from math import sqrt


# Use sqrt() directly without math.
print("Square Root:", sqrt(36))



# ---------------- Concept 4: Importing Multiple Items ----------------

from math import sqrt, pi


# Use imported items directly
print("Square Root:", sqrt(49))
print("Pi:", pi)



# ---------------- Concept 5: Importing a Module with an Alias ----------------

import math as m


# Use the alias instead of the module name
print("Square Root:", m.sqrt(64))
print("Pi:", m.pi)



# ---------------- Concept 6: Importing a Function with an Alias ----------------

from math import factorial as fact

# Use the alias for the imported function
print("Factorial:", fact(5))



# ---------------- Concept 7: Importing Your Own Module ----------------

"""
Suppose you have two files in the same folder:

calculator.py
-------------
def add(a, b):
    return a + b

main.py
-------
import calculator

print(calculator.add(10, 20))

The Python file calculator.py becomes a module that can be imported into main.py.
"""


# ---------------- Concept 8: Using Common Built-in Modules ----------------

import json
import re
import datetime


# Use json module
data = json.dumps({"name": "Aditya"})

# Use re module
numbers = re.findall(r"\d+", "Age: 20")

# Use datetime module
current_date = datetime.date.today()

print("JSON:", data)
print("Numbers:", numbers)
print("Date:", current_date)



# ---------------- Concept 9: Module Namespace ----------------

import math

# Access items through the module namespace
print(math.sqrt(100))
print(math.pi)

# The math module's names do not become direct names in your program
# unless you explicitly import them.



# ---------------- Concept 10: import vs from ... import ----------------

"""
import module:
--------------
import math

math.sqrt(25)

The module name is used to access its functions.

from module import name:
------------------------
from math import sqrt

sqrt(25)

The imported function can be used directly.

Main Difference:
----------------
import math
-> Imports the module.
-> Use math.sqrt()

from math import sqrt
-> Imports only sqrt().
-> Use sqrt()
"""