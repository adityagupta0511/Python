# ---------------- Python Indentation ----------------
"""
Definition:
-----------
Indentation means the spaces at the beginning of a line of code.

In Python, indentation is used to define a block of code.
Unlike some programming languages, Python does not use curly braces {}
to define blocks.

Python usually uses 4 spaces for indentation.

Examples:
---------
Correct Indentation:

if age >= 18:
    print("Eligible to Vote")

Incorrect Indentation:

if age >= 18:
print("Eligible to Vote")

The above code will produce an IndentationError.

Logic:
------
Indentation tells Python which statements belong to a particular block.

Example:

if age >= 18:
    print("Eligible")
    print("You can vote")

Both print statements belong to the if block because they have the
same indentation.

Syntax:
-------
if condition:
    statement

The statement inside the block must be indented.

For multiple statements:

if condition:
    statement1
    statement2

Indentation is also used with:
- if statements
- else statements
- for loops
- while loops
- functions
- classes


Important Points:
-----------------
1. Indentation means spaces at the beginning of a line.
2. Python uses indentation to define code blocks.
3. Python generally uses 4 spaces for indentation.
4. All statements in the same block should have the same indentation.
5. Incorrect indentation can cause an IndentationError.
6. Indentation is used in if, loops, functions, classes, and other blocks.

"""


# ---------------- Concept 1: Basic Indentation ----------------
age = 20

# This print statement belongs to the if block.
if age >= 18:
    print("Eligible to Vote")



# ---------------- Concept 2: Multiple Statements ----------------
marks = 85

# Both print statements belong to the if block.
if marks >= 40:
    print("You Passed")
    print("Congratulations!")



# ---------------- Concept 3: Indentation with Else ----------------
number = 10

# Check whether the number is positive.
if number > 0:
    print("Positive Number")
else:
    print("Negative Number or Zero")



# ---------------- Concept 4: Indentation with Loop ----------------

# Repeat the code inside the loop three times.
for i in range(1, 4):
    print("Number:", i)



# ---------------- Concept 5: Indentation with Function ----------------

# Define a function.
def greet():
    
    # This statement belongs to the function.
    print("Hello, Welcome to Python!")

# Call the function.
greet()

