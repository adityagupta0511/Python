# ---------------- Python Comments ----------------

"""
Definition:
-----------
Comments are notes written inside Python code to explain the code.
Python ignores comments while executing the program.

Comments are useful for:
- Explaining code
- Making code readable
- Adding notes for developers
- Understanding code later

Examples:
---------
Single-Line Comment:
# This is a comment

Comment After Code:
print("Hello")  # Display a message

Multi-Line Documentation:
Python does not have a special syntax for multi-line comments.
Triple quotes can be used for multi-line strings and documentation.

Logic:
------
Comments are ignored by the Python Interpreter.
Only executable Python statements are executed.

Example:
# This line is ignored by Python
print("Hello")

Python ignores the comment and executes:
print("Hello")

Syntax:
-------
Single-Line Comment:
# Comment text

Comment After Code:
statement  # Comment text

Multi-Line Documentation:
Triple single quotes or triple double quotes can be used.


Important Points:
-----------------
1. Comments are used to explain Python code.
2. Python ignores comments during program execution.
3. Single-line comments start with #.
4. Comments can be written above or after a statement.
5. Python does not have a separate multi-line comment syntax.
6. Triple quotes are mainly used for multi-line strings and docstrings.
7. Good comments make code easier to understand and maintain.

"""


# ---------------- Concept 1: Single-Line Comment ----------------

# Display a message on the screen.
print("Hello, World!")



# ---------------- Concept 2: Comment Above Code ----------------

# Store the user's name.
name = "Aditya"

# Display the user's name.
print("Name:", name)



# ---------------- Concept 3: Comment After Code ----------------

# Store age in the variable
age = 20 

# Display the age
print("Age:", age)  



# ---------------- Concept 4: Comments in Calculation ----------------

number1 = 10  # Store the first number.
number2 = 20  # Store the second number.

# Add both numbers.
result = number1 + number2

# Display the result.
print("Addition:", result)



# ---------------- Concept 5: Multi-Line Documentation ----------------

'''
This is multi-line text.
It can be used as documentation.
Python programmers commonly use docstrings for documentation.

'''


# ---------------- Concept 6: Comments with Conditional Statements ----------------

marks = 85

# Check whether the student has passed.
if marks >= 40:
    
    # This code executes when marks are 40 or more.
    print("Student Passed")


