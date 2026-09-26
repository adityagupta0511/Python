# ---------------- Aliasing ----------------

"""
Definition:
-----------
Aliasing means giving another name (alias) to a module, function, class, or
other imported object.
Aliasing is commonly used with import statements to make names shorter,
clearer, or easier to use.

Syntax:
-------
import module_name as alias
from module_name import member_name as alias

Examples:
---------
import math as m
print(m.sqrt(25))

from math import factorial as fact
print(fact(5))

Logic:
------
Step 1: Import the required module or member.
Step 2: Use the as keyword to create an alias.
Step 3: Use the alias instead of the original name.
Step 4: Python treats the alias as another reference to the imported object.

Important Points:
-----------------
1. Aliasing gives a shorter or alternative name to an imported object.
2. The as keyword is used to create an alias.
3. Module aliases are commonly used to shorten long module names.
4. Functions and classes can also be given aliases.
5. Aliasing does not create a new copy of the object.
6. Aliases are useful when module or function names are long.
7. Common libraries often use standard aliases, such as numpy as np and pandas as pd.
8. Choose clear and meaningful aliases to keep code readable.
"""


# ---------------- Concept 1: Module Aliasing ----------------

import math as m


# Use the alias instead of math
print("Square Root:", m.sqrt(25))
print("Pi:", m.pi)



# ---------------- Concept 2: Function Aliasing ----------------

from math import factorial as fact


# Use the alias instead of factorial
print("Factorial:", fact(5))
print("Factorial:", fact(6))



# ---------------- Concept 3: Multiple Aliases ----------------

import math as m
import random as r


# Use math alias
print("Square Root:", m.sqrt(36))

# Use random alias
print("Random Number:", r.randint(1, 10))



# ---------------- Concept 4: Aliasing Multiple Imported Functions ----------------

from math import sqrt as square_root, factorial as fact


# Use the aliases
print("Square Root:", square_root(49))
print("Factorial:", fact(5))



# ---------------- Concept 5: Aliasing a Class ----------------

from datetime import datetime as dt


# Use the class alias
current_time = dt.now()

print("Current Date and Time:", current_time)



# ---------------- Concept 6: Common Library Aliases ----------------

"""
Commonly used aliases:
----------------------
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

These aliases are widely used conventions in Python projects.
"""


# ---------------- Concept 7: Alias Does Not Create a New Object ----------------

import math as m


# m refers to the same imported module
print(m.sqrt(100))

# The original module name still works
print(math.sqrt(100))