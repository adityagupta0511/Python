# ---------------- Creating Modules ----------------

"""
Definition:
-----------
A Module is a Python file (.py) that contains reusable code such as functions,
classes, variables, and constants.
Creating Modules means writing reusable Python code in a separate .py file
and importing it into another Python program.

Modules help organize large programs into smaller and reusable files.

Syntax:
-------
# calculator.py

def add(a, b):
    return a + b

# main.py

import calculator

print(calculator.add(10, 20))

Examples:
---------
calculator.py
-------------
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

main.py
-------
import calculator

print(calculator.add(10, 20))
print(calculator.subtract(20, 5))

Logic:
------
Step 1: Create a Python file with a .py extension.
Step 2: Define functions, classes, or variables inside the file.
Step 3: Save the file in the required location.
Step 4: Import the module into another Python file.
Step 5: Access its functions, classes, or variables using the module name.
Step 6: Reuse the module wherever it is needed.

Important Points:
-----------------
1. A Python file with a .py extension can be used as a module.
2. Modules are used to organize and reuse code.
3. Functions, classes, and variables can be defined inside modules.
4. A module can be imported using import or from ... import.
5. The module file should normally be in the same directory or available on Python's module search path.
6. Use module_name.member_name when importing the complete module.
7. __name__ == "__main__" is commonly used to separate reusable code from code that runs when the file is executed directly.
8. Creating modules is an important step toward organizing larger Python projects.
"""


# ---------------- Concept 1: Creating a Simple Module ----------------

"""
File 1: calculator.py
---------------------
def add(a, b):
    return a + b

def subtract(a, b):
    return a - b


File 2: main.py
---------------
import calculator

print(calculator.add(10, 20))
print(calculator.subtract(20, 5))

calculator.py is the module.
main.py imports and uses that module.
"""


# ---------------- Concept 2: Module with Functions ----------------

"""
calculator.py
-------------

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b

def divide(a, b):
    return a / b
"""


# ---------------- Concept 3: Importing a Created Module ----------------

"""
Suppose calculator.py contains:

def add(a, b):
    return a + b


Another file can use it:

import calculator

result = calculator.add(10, 20)

print(result)
"""


# ---------------- Concept 4: Module with Variables ----------------

"""
student.py
----------

name = "Aditya"
age = 20
course = "Python"


main.py
-------

import student

print(student.name)
print(student.age)
print(student.course)
"""


# ---------------- Concept 5: Module with Functions and Variables ----------------

"""
student.py
----------

school = "ABC School"

def display_student(name, age):
    print("Name:", name)
    print("Age:", age)


main.py
-------

import student

print("School:", student.school)

student.display_student("Aditya", 20)
"""


# ---------------- Concept 6: Importing Specific Members from a Module ----------------

"""
calculator.py
-------------

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b


main.py
-------

from calculator import add, subtract

print(add(10, 20))
print(subtract(20, 5))
"""


# ---------------- Concept 7: Creating a Module with a Class ----------------

"""
student.py
----------

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)


main.py
-------

import student

student1 = student.Student("Aditya", 20)

student1.display()
"""


# ---------------- Concept 8: Using __name__ == "__main__" ----------------

"""
calculator.py
-------------

def add(a, b):
    return a + b


if __name__ == "__main__":
    # This code runs only when calculator.py is executed directly
    print(add(10, 20))


main.py
-------

import calculator

print(calculator.add(5, 10))


When calculator.py is imported, the function is available but the code inside
if __name__ == "__main__": does not run.

When calculator.py is executed directly, that code runs.
"""


# ---------------- Concept 9: Practical Module Structure ----------------

"""
Project Structure:
------------------

my_project/
|
|-- main.py
|-- calculator.py
|-- student.py


calculator.py
-------------

def add(a, b):
    return a + b


student.py
----------

class Student:
    def __init__(self, name):
        self.name = name


main.py
-------

import calculator
import student

print(calculator.add(10, 20))

student1 = student.Student("Aditya")
print(student1.name)


This structure keeps different parts of the program organized.
"""