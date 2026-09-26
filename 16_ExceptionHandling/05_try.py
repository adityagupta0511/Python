# ---------------- try Block ----------------

"""
Definition:
-----------
The `try` block is used to contain code that may cause an exception.
Python first executes the code inside the `try` block.
If an exception occurs, Python stops executing the remaining code in the `try` block
and looks for a matching `except` block.

Syntax:
-------
try:
    # Code that may cause an exception

except ExceptionType:
    # Code to handle the exception

Examples:
---------
try:
    number = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero.")

Logic:
------
Step 1: Put risky code inside the `try` block.
Step 2: Python executes the `try` block.
Step 3: If no exception occurs, the `except` block is skipped.
Step 4: If an exception occurs, Python searches for a matching `except` block.
Step 5: The matching `except` block handles the exception.

Important Points:
-----------------
1. `try` is used for code that may cause an exception.
2. A `try` block must be followed by at least one `except` or `finally` block.
3. If no exception occurs, the `except` block is skipped.
4. If an exception occurs, the remaining `try` code is not executed.
5. `try` does not fix an exception by itself; `except` handles it.
6. Keep only the risky code inside the `try` block.
7. Specific exception types should preferably be handled instead of using a bare `except`.
"""


# ---------------- Concept 1: Basic try Block ----------------

try:
    # Risky code
    result = 10 / 0

except ZeroDivisionError:
    # Handle the exception
    print("Cannot divide by zero.")



# ---------------- Concept 2: try with No Exception ----------------

try:
    # This code executes successfully
    result = 10 / 2
    print("Result:", result)

except ZeroDivisionError:
    # This block is skipped
    print("Cannot divide by zero.")



# ---------------- Concept 3: try Stops at the Exception ----------------

try:
    print("Step 1")

    # Exception occurs here
    result = 10 / 0

    # This line will not execute
    print("Step 2")

except ZeroDivisionError:
    print("Exception handled.")

print("Program continues...")



# ---------------- Concept 4: try with User Input ----------------

try:
    # User input may contain an invalid value
    number = int(input("Enter a number: "))

    print("Number:", number)

except ValueError:
    # Handle invalid input
    print("Please enter a valid integer.")



# ---------------- Concept 5: try with Multiple Operations ----------------

try:
    number1 = int(input("Enter first number: "))
    number2 = int(input("Enter second number: "))

    # Division may cause ZeroDivisionError
    result = number1 / number2

    print("Result:", result)

except ValueError:
    print("Please enter valid integers.")

except ZeroDivisionError:
    print("Cannot divide by zero.")