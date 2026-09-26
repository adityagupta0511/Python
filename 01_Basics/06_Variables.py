# ---------------- Python Variables ----------------

"""
Definition:
-----------
A Variable is a name used to store a value in memory.
Variables allow us to store and use data in a Python program.

Examples:
---------
name = "Aditya"
age = 20
marks = 95.5

In the above examples:
name stores "Aditya"
age stores 20
marks stores 95.5

Logic:
------
Step 1: Create a variable.
Step 2: Assign a value to the variable using =.
Step 3: Python stores the value in memory.
Step 4: Use the variable name to access the stored value.

Example:
name = "Aditya"

Here:
name     -> Variable Name
=        -> Assignment Operator
"Aditya" -> Value

Syntax:
-------
variable_name = value

Examples:
name = "Aditya"
age = 20
price = 99.99

Variable Naming Rules:
----------------------
1. A variable name can contain letters, numbers, and underscores (_).
2. A variable name cannot start with a number.
3. A variable name cannot contain spaces.
4. Special characters such as @, #, $, and % are not allowed.
5. Python keywords cannot be used as variable names.
6. Variable names are case-sensitive.

Valid Variable Names:
---------------------
name = "Aditya"
age_1 = 20
student_marks = 95
number123 = 100

Invalid Variable Names:
-----------------------
1name = "Aditya"       -> Cannot start with a number.
student name = "Aditya" -> Spaces are not allowed.
class = "Python"       -> class is a keyword.

Case-Sensitive Variables:
-------------------------
name = "Aditya"
Name = "Rahul"

Both name and Name are different variables.

Important Points:
-----------------
1. A variable is used to store data.
2. The = symbol is used to assign a value to a variable.
3. Python is dynamically typed, so we do not need to declare the data type.
4. Variable names are case-sensitive.
5. Variables can store different types of values.
6. A variable value can be changed during program execution.
7. Variable names should be meaningful and readable.

"""


# ---------------- Concept 1: Creating Variables ----------------

# Store a name
name = "Aditya"

# Store an age
age = 20

# Store marks
marks = 95.5

print("Name:", name)
print("Age:", age)
print("Marks:", marks)



# ---------------- Concept 2: Updating Variable Value ----------------

# Store the initial value
score = 50
print("Initial Score:", score)

# Update the value
score = 80
print("Updated Score:", score)



# ---------------- Concept 3: Multiple Variables ----------------

# Store different values
student_name = "Aditya"
student_age = 20
student_city = "Lucknow"

print("Name:", student_name)
print("Age:", student_age)
print("City:", student_city)



# ---------------- Concept 4: Multiple Assignment ----------------

# Assign multiple values at once
name, age, city = "Aditya", 20, "Lucknow"

print("Name:", name)
print("Age:", age)
print("City:", city)



# ---------------- Concept 5: Same Value to Multiple Variables ----------------

# Assign the same value to multiple variables
x = y = z = 100

print("x =", x)
print("y =", y)
print("z =", z)



# ---------------- Concept 6: Variables in Calculation ----------------

# Store two numbers
number1 = 10
number2 = 20

# Add both numbers
result = number1 + number2
print("Addition:", result)



# ---------------- Concept 7: Case-Sensitive Variables ----------------

# These are different variables
name = "Aditya"
Name = "Rahul"

print("name =", name)
print("Name =", Name)

