# ---------------- Creating Packages ----------------

"""
Definition:
-----------
A Package is a directory that contains related Python modules.
Packages are used to organize large Python projects into smaller and manageable
groups of modules.

A package can contain multiple .py files, where each file is a module.
Traditionally, a package contains an __init__.py file, although modern Python
also supports namespace packages without it.

Syntax:
-------
project/
|
|-- package_name/
|   |-- __init__.py
|   |-- module1.py
|   |-- module2.py
|
|-- main.py

Import:
-------
import package_name.module_name

from package_name.module_name import function_name

Examples:
---------
my_package/
|
|-- __init__.py
|-- calculator.py
|-- student.py

main.py

import my_package.calculator

print(my_package.calculator.add(10, 20))

Logic:
------
Step 1: Create a directory for the package.
Step 2: Add Python modules inside the directory.
Step 3: Add __init__.py when you want a traditional regular package.
Step 4: Define related functions, classes, and variables in the modules.
Step 5: Import the required module from the package.
Step 6: Use the imported functions or classes in the main program.

Important Points:
-----------------
1. A package is used to organize related Python modules.
2. A module is usually a single .py file, while a package is a directory containing modules.
3. __init__.py is traditionally used to mark a directory as a regular Python package.
4. A package can contain multiple modules.
5. Packages help organize large projects.
6. Use dot notation such as package.module to access a module.
7. Packages can contain subpackages.
8. Python's standard library and many third-party libraries are organized into packages.
"""


# ---------------- Concept 1: Basic Package Structure ----------------

"""
Project Structure:
------------------

my_project/
|
|-- my_package/
|   |-- __init__.py
|   |-- calculator.py
|   |-- student.py
|
|-- main.py


my_package is the package.

calculator.py and student.py are modules inside the package.

main.py is the main program.
"""


# ---------------- Concept 2: Creating a Module Inside a Package ----------------

"""
File: my_package/calculator.py
------------------------------

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b


The calculator.py file is a module inside my_package.
"""


# ---------------- Concept 3: Importing a Module from a Package ----------------

"""
Project Structure:
------------------

my_project/
|
|-- my_package/
|   |-- __init__.py
|   |-- calculator.py
|
|-- main.py


File: calculator.py
-------------------

def add(a, b):
    return a + b


File: main.py
-------------

import my_package.calculator

# Access the module using package.module
result = my_package.calculator.add(10, 20)

print(result)
"""


# ---------------- Concept 4: from Package import Module ----------------

"""
File: main.py
-------------

from my_package import calculator

# Use the imported module
result = calculator.add(10, 20)

print(result)
"""


# ---------------- Concept 5: Importing a Specific Function ----------------

"""
File: calculator.py
-------------------

def add(a, b):
    return a + b

def multiply(a, b):
    return a * b


File: main.py
-------------

from my_package.calculator import add

# Use the imported function directly
result = add(10, 20)

print(result)
"""


# ---------------- Concept 6: Package with Multiple Modules ----------------

"""
Project Structure:
------------------

my_project/
|
|-- my_package/
|   |-- __init__.py
|   |-- calculator.py
|   |-- student.py
|   |-- employee.py
|
|-- main.py


calculator.py
-------------
def add(a, b):
    return a + b


student.py
----------
class Student:
    def __init__(self, name):
        self.name = name


employee.py
-----------
class Employee:
    def __init__(self, name):
        self.name = name


main.py
-------
from my_package.calculator import add
from my_package.student import Student
from my_package.employee import Employee

print(add(10, 20))

student = Student("Aditya")
print(student.name)

employee = Employee("Rahul")
print(employee.name)
"""


# ---------------- Concept 7: Package with __init__.py ----------------

"""
The __init__.py file is used to initialize a regular package.

Example:
---------

my_package/
|
|-- __init__.py
|-- calculator.py
|-- student.py


The file can be empty:

__init__.py
-----------


Or it can contain package-level code:

__init__.py
-----------

print("my_package loaded")


Usually, keep __init__.py simple and use it only when package initialization
or controlled exports are needed.
"""


# ---------------- Concept 8: Subpackages ----------------

"""
A package can contain another package.
The inner package is called a subpackage.

Project Structure:
------------------

my_project/
|
|-- my_package/
|   |-- __init__.py
|   |-- calculator/
|       |-- __init__.py
|       |-- basic.py
|       |-- advanced.py
|
|-- main.py


Import:
-------

from my_package.calculator.basic import add

print(add(10, 20))


Here:

my_package       -> Package
calculator       -> Subpackage
basic.py         -> Module
"""


# ---------------- Concept 9: Package vs Module ----------------

"""
Module:
-------
A module is normally a single Python file.

Example:
---------
calculator.py


Package:
--------
A package is a directory containing related modules.

Example:
---------
calculator/
|
|-- __init__.py
|-- basic.py
|-- advanced.py


Easy Way to Remember:
---------------------
Module  -> One .py file
Package -> Collection of related modules
"""


# ---------------- Concept 10: Practical Package Example ----------------

"""
Project Structure:
------------------

shop/
|
|-- __init__.py
|-- products.py
|-- customers.py
|-- orders.py
|
|-- main.py


products.py
-----------

class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


customers.py
------------

class Customer:
    def __init__(self, name):
        self.name = name


orders.py
---------

def create_order(customer, product):
    print(customer.name, "ordered", product.name)


main.py
-------

from shop.products import Product
from shop.customers import Customer
from shop.orders import create_order

product = Product("Laptop", 50000)
customer = Customer("Aditya")

create_order(customer, product)


This package structure keeps products, customers, and orders in separate
modules and makes the project easier to maintain.
"""