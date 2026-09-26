# ---------------- Python Naming Conventions ----------------
"""
Definition:
-----------
Naming Conventions are standard rules and guidelines for naming variables,
functions, classes, constants, modules, and other identifiers in Python.

Python allows different names, but following naming conventions makes code
clean, readable, professional, and easier to understand.

Examples:
---------
Bad Variable Names:
studentname = "Aditya"
StudentName = "Aditya"
s = "Aditya"

Good Variable Name:
student_name = "Aditya"

Python Naming Convention:
-------------------------
1. Variables and Functions:
   Use snake_case.

   Example:
   student_name = "Aditya"
   calculate_total()

2. Classes:
   Use PascalCase.

   Example:
   StudentDetails
   BankAccount

3. Constants:
   Use UPPER_CASE.

   Example:
   PI = 3.14
   MAX_USERS = 100

4. Modules:
   Use lowercase names.

   Example:
   calculator.py
   student_data.py

5. Private Variables:
   Start with a single underscore (_).

   Example:
   _password = "12345"

6. Strongly Private Variables:
   Start with double underscores (__).

   Example:
   __balance = 1000

Logic:
------
Good naming helps programmers understand the purpose of a variable,
function, or class without reading the complete code.

Example:

student_name = "Aditya"

From the name student_name, we can understand that the variable stores
the name of a student.

Syntax:
-------
Variable:
variable_name = value

Function:
def function_name():
    pass

Class:
class ClassName:
    pass

Constant:
CONSTANT_NAME = value

Examples:
---------
snake_case:
student_name
total_marks
calculate_sum

PascalCase:
StudentDetails
BankAccount
EmployeeData

UPPER_CASE:
PI
MAX_SIZE
TOTAL_USERS


Important Points:
-----------------
1. Naming conventions improve code readability.
2. Variables and functions generally use snake_case.
3. Classes generally use PascalCase.
4. Constants generally use UPPER_CASE.
5. Module names should generally be lowercase.
6. Meaningful names should be used instead of unclear names.
7. Python naming conventions are guidelines, not strict syntax rules.
8. Follow PEP 8 for recommended Python coding style.

"""


# ---------------- Concept 1: Variable Naming ----------------

# Good variable names using snake_case
student_name = "Aditya"
student_age = 20
total_marks = 95

print("Name:", student_name)
print("Age:", student_age)
print("Marks:", total_marks)



# ---------------- Concept 2: Function Naming ----------------

# Function names should use snake_case
def calculate_sum():
    number1 = 10
    number2 = 20
    return number1 + number2

print("Sum:", calculate_sum())



# ---------------- Concept 3: Class Naming ----------------

# Class names should use PascalCase
class StudentDetails:
   pass

print("Class Name: StudentDetails")



# ---------------- Concept 4: Constant Naming ----------------

# Constants should use UPPER_CASE
PI = 3.14159
MAX_USERS = 100

print("PI:", PI)
print("Maximum Users:", MAX_USERS)



# ---------------- Concept 5: Meaningful Variable Names ----------------

# Bad naming example
x = 90

# Good naming example
student_marks = 90

print("Marks using x:", x)
print("Student Marks:", student_marks)



# ---------------- Concept 6: Private Variable Naming ----------------

# A single underscore indicates internal use
_password = "Python123"
print("Password:", _password)



# ---------------- Concept 7: Module Naming ----------------

# Example module file names:
# calculator.py
# student_data.py
# data_analysis.py

