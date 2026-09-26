# ---------------- from ... import ----------------

"""
Definition:
-----------
from ... import is a Python import statement used to import specific functions,
classes, variables, or other members from a module.
It allows us to use the imported member directly without writing the module
name every time.

Syntax:
-------
from module_name import member_name
from module_name import member1, member2
from module_name import member_name as alias

Examples:
---------
from math import sqrt
print(sqrt(25))

from math import sqrt, pi
print(sqrt(25))
print(pi)

from math import factorial as fact
print(fact(5))

Logic:
------
Step 1: Choose the module from which you need something.
Step 2: Write from followed by the module name.
Step 3: Write import followed by the required member.
Step 4: Use the imported member directly in the program.
Step 5: Use as when you want to give the imported member an alias.

Important Points:
-----------------
1. from ... import is used to import specific members from a module.
2. The imported member can be used directly without the module name.
3. Multiple members can be imported in one statement.
4. as can be used to create an alias.
5. from ... import * imports all available names, but it is generally not recommended.
6. It can make code shorter, but importing too many names can cause naming conflicts.
7. from ... import is different from import because it imports selected members rather than normally using the module namespace.
"""


# ---------------- Concept 1: Importing One Function ----------------

from math import sqrt


# Use sqrt() directly
print("Square Root:", sqrt(25))



# ---------------- Concept 2: Importing Multiple Functions ----------------

from math import sqrt, factorial


# Use imported functions directly
print("Square Root:", sqrt(36))
print("Factorial:", factorial(5))



# ---------------- Concept 3: Importing a Variable ----------------

from math import pi


# Use pi directly
print("Pi:", pi)

print("Circle Area:", pi * 5 * 5)



# ---------------- Concept 4: Importing Function with Alias ----------------

from math import factorial as fact


# Use the alias
print("Factorial:", fact(5))



# ---------------- Concept 5: Importing Multiple Members with Alias ----------------

from math import sqrt as square_root, factorial as fact


# Use imported aliases
print("Square Root:", square_root(49))
print("Factorial:", fact(6))



# ---------------- Concept 6: from ... import with Different Modules ----------------

from math import sqrt
from random import randint


# Use sqrt() from math
print("Square Root:", sqrt(100))

# Use randint() from random
print("Random Number:", randint(1, 10))



# ---------------- Concept 7: from ... import * ----------------

"""
The * symbol means importing all public names from a module.

Example:
---------
from math import *

print(sqrt(25))
print(pi)

However, this style is generally not recommended because it can:
1. Make it difficult to know where a name came from.
2. Cause naming conflicts.
3. Make large programs harder to understand.
"""


# ---------------- Concept 8: import vs from ... import ----------------

"""
Using import:
--------------
import math

print(math.sqrt(25))
print(math.pi)

Using from ... import:
----------------------
from math import sqrt, pi

print(sqrt(25))
print(pi)

Main Difference:
----------------
import math
-> Imports the module.
-> Use math.sqrt()

from math import sqrt
-> Imports a specific member.
-> Use sqrt()

Easy Way to Remember:
---------------------
import module
-> module.member()

from module import member
-> member()
"""