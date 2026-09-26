# ---------------- Syntax Errors ----------------

"""
Definition:
-----------
A Syntax Error occurs when Python cannot understand the structure or grammar of the code.
It happens when the code does not follow Python's syntax rules.
Syntax errors are detected before the program can execute.

Syntax:
-------
# Incorrect syntax
if condition
    statement

# Correct syntax
if condition:
    statement

Examples:
---------
print("Hello"
if True
    print("Hello")

Logic:
------
Step 1: Python reads the program and checks its syntax.
Step 2: If the code violates Python's syntax rules, Python raises a `SyntaxError`.
Step 3: The program does not execute normally until the syntax error is fixed.
Step 4: Correct the syntax and run the program again.

Important Points:
-----------------
1. Syntax errors are caused by incorrect Python grammar or structure.
2. Syntax errors occur before normal program execution.
3. A missing `:`, bracket, quote, or indentation can cause a syntax error.
4. The error message usually shows the location of the problem.
5. Syntax errors must be fixed before the program can run.
6. Syntax errors are different from runtime exceptions.
7. IDEs such as VS Code can help identify syntax errors while writing code.
"""


# ---------------- Concept 1: Missing Colon ----------------

# Incorrect:
# if age >= 18
#     print("Eligible")

# Correct:
age = 20

if age >= 18:
    print("Eligible")



# ---------------- Concept 2: Missing Closing Parenthesis ----------------

# Incorrect:
# print("Hello"

# Correct:
print("Hello")



# ---------------- Concept 3: Missing Quote ----------------

# Incorrect:
# name = "Aditya

# Correct:
name = "Aditya"

print(name)



# ---------------- Concept 4: Incorrect Indentation Structure ----------------

# Incorrect:
# if True:
# print("Hello")

# Correct:
if True:
    print("Hello")



# ---------------- Concept 5: Invalid Python Syntax ----------------

# Incorrect:
# 10 = number

# Correct:
number = 10

print(number)



# ---------------- Concept 6: Syntax Error vs Runtime Exception ----------------

# Syntax Error:
# if True
#     print("Hello")

# Runtime Exception:
try:
    number = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero.")