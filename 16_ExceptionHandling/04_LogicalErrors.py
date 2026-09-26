# ---------------- Logical Errors ----------------

"""
Definition:
-----------
A Logical Error occurs when a program runs successfully without producing a syntax error
or runtime exception, but produces an incorrect result because the logic of the program is wrong.
Logical errors are usually caused by incorrect conditions, calculations, formulas, or assumptions.

Syntax:
-------
# No special syntax
# The code is syntactically correct, but the logic is incorrect.

Examples:
---------
# Incorrect logic
result = 10 - 5

# Correct logic
result = 10 + 5

Logic:
------
Step 1: Python checks the syntax and finds no syntax error.
Step 2: The program starts executing normally.
Step 3: No runtime exception occurs.
Step 4: The program produces a result.
Step 5: The result is incorrect because the programming logic is wrong.
Step 6: Debugging and testing are required to find and fix the logic.

Important Points:
-----------------
1. Logical errors do not usually stop program execution.
2. Python does not automatically report that the result is logically wrong.
3. The program may produce an output, but the output is incorrect.
4. Logical errors are commonly caused by incorrect conditions or calculations.
5. Debugging and testing are important for finding logical errors.
6. There is no specific exception type for a logical error.
7. Careful testing with different inputs helps identify logical errors.
"""


# ---------------- Concept 1: Incorrect Mathematical Operation ----------------

number1 = 10
number2 = 5

# Incorrect logic: subtraction is used instead of addition
result = number1 - number2

print("Result:", result)

# Expected result: 15
# Actual result: 5



# ---------------- Concept 2: Incorrect Condition ----------------

age = 20

# Incorrect logic: condition checks for age below 18
if age < 18:
    print("Eligible for voting")
else:
    print("Not eligible for voting")

# Correct condition should check age >= 18



# ---------------- Concept 3: Incorrect Comparison Operator ----------------

marks = 75

# Incorrect logic: checks for marks greater than 90
if marks > 90:
    print("Pass")
else:
    print("Fail")

# If passing marks are 40, the correct condition is marks >= 40



# ---------------- Concept 4: Incorrect Loop Logic ----------------

numbers = [1, 2, 3, 4, 5]

total = 0

# Incorrect logic: skips the last element
for number in numbers[:-1]:
    total += number

print("Total:", total)

# Expected result: 15
# Actual result: 10



# ---------------- Concept 5: Incorrect Formula ----------------

length = 10
width = 5

# Incorrect formula: uses addition instead of multiplication
area = length + width

print("Area:", area)

# Correct formula: area = length * width



# ---------------- Concept 6: Logical Error vs Other Errors ----------------

# Syntax Error:
# if True
#     print("Hello")

# Runtime Error:
try:
    number = 10 / 0
except ZeroDivisionError:
    print("Runtime Error: Cannot divide by zero.")

# Logical Error:
number1 = 10
number2 = 5

# Program runs successfully, but the logic is wrong
result = number1 - number2

print("Logical Error Result:", result)