"""
Definition:
-----------
__init__.py is a special Python file used inside a package.
It can initialize the package and control what happens when the package is imported.

Syntax:
-------
package/
    __init__.py
    module1.py
    module2.py

Examples:
---------
# package/__init__.py
print("Package initialized")

# Import the package
import package

Logic:
------
Step 1: Create a package directory.
Step 2: Add an __init__.py file inside the package.
Step 3: Add Python modules inside the package.
Step 4: Import the package in another Python file.
Step 5: Python can execute the package initialization code when the package is imported.

Important Points:
-----------------
1. __init__.py is commonly used to initialize a package.
2. It can contain variables, functions, classes, or import statements.
3. It can control which package-level names are available.
4. In modern Python, regular packages can sometimes work without __init__.py because of namespace packages.
5. __init__.py is still commonly used for explicit and traditional package structure.
"""


# ---------------- Concept 1: Basic __init__.py ----------------

# package/__init__.py
print("My package is initialized")

# main.py
import package



# ---------------- Concept 2: Using __init__.py to Import Functions ----------------

# package/calculator.py

# Define a function inside the module
def add(a, b):
    return a + b


# package/__init__.py

# Import the function at package level
from .calculator import add


# main.py

# Use the function directly from the package
import package

print(package.add(10, 20))



# ---------------- Concept 3: Variables in __init__.py ----------------

# package/__init__.py

# Store package information
VERSION = "1.0.0"


# main.py

import package

# Access the package variable
print(package.VERSION)



# ---------------- Concept 4: __all__ in __init__.py ----------------

# package/__init__.py

# Define names intended for wildcard imports
__all__ = ["calculator", "student"]


# This controls names used by:
# from package import *



# ---------------- Concept 5: Relative Imports in __init__.py ----------------

# package/
#     __init__.py
#     calculator.py
#     student.py

# package/__init__.py

# Import modules from the same package
from . import calculator
from . import student


# main.py

import package

# Access the imported modules
print(package.calculator)
print(package.student)



# ---------------- Concept 6: Recommended Package Structure ----------------

# project/
#     main.py
#     mypackage/
#         __init__.py
#         calculator.py
#         student.py

# main.py

# Import the package
import mypackage

# Package-level functionality can be accessed here