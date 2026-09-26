# ---------------- import ----------------

"""
Definition:
-----------
import is a Python keyword used to bring a module into the current program.
A module is a Python file containing reusable code such as functions, classes,
variables, and constants.

Using import allows us to reuse existing code instead of writing the same code
again.

Syntax:
-------
import module_name
import module_name as alias

Examples:
---------
import math
print(math.sqrt(25))

import random
print(random.randint(1, 10))

import math as m
print(m.pi)

Logic:
------
Step 1: Choose the module you want to use.
Step 2: Write import followed by the module name.
Step 3: Python loads the module.
Step 4: Access the module's functions, classes, or variables using the module name.
Step 5: Use as to give the module a shorter alias when required.

Important Points:
-----------------
1. import is used to import a module.
2. After importing, access module members using the dot (.) operator.
3. You can import multiple modules in the same program.
4. as can be used to create a shorter alias.
5. Python has many built-in modules such as math, random, os, json, and re.
6. You can also import modules created by yourself.
7. import module_name keeps the module's names inside its namespace.
8. import is different from from ... import because import normally imports the module itself.
"""


# ---------------- Concept 1: Basic import ----------------

import math


# Access sqrt() through the math module
print("Square Root:", math.sqrt(25))

# Access pi through the math module
print("Pi:", math.pi)



# ---------------- Concept 2: import with Functions ----------------

import random


# Generate a random number
number = random.randint(1, 10)

print("Random Number:", number)



# ---------------- Concept 3: import with Variables ----------------

import math


# Access a variable from the module
print("Pi:", math.pi)

# Access another constant
print("Euler's Number:", math.e)



# ---------------- Concept 4: Import Multiple Modules ----------------

import math
import random


# Use math module
print("Square:", math.pow(5, 2))

# Use random module
print("Random Number:", random.randint(1, 100))



# ---------------- Concept 5: import with Alias ----------------

import math as m


# Use alias instead of module name
print("Square Root:", m.sqrt(36))

print("Pi:", m.pi)



# ---------------- Concept 6: Importing Your Own Module ----------------

"""
Suppose you have two Python files:

calculator.py
-------------
def add(a, b):
    return a + b

main.py
--------
import calculator

print(calculator.add(10, 20))

Here, calculator.py is imported into main.py.
"""


# ---------------- Concept 7: import Module and Access Different Members ----------------

import math


# Access multiple functions using the module name
print("Square Root:", math.sqrt(100))
print("Factorial:", math.factorial(5))
print("Power:", math.pow(2, 3))



# ---------------- Concept 8: import vs from ... import ----------------

"""
Using import:
--------------
import math

math.sqrt(25)

The module name is used to access its members.

Using from ... import:
----------------------
from math import sqrt

sqrt(25)

Main Difference:
----------------
import math
-> Imports the module.
-> Use math.sqrt()

from math import sqrt
-> Imports a specific member.
-> Use sqrt()

The import statement is generally preferred when you want to keep the
module namespace clear.
"""