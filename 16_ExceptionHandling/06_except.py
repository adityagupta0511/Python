# ---------------- except Block ----------------

"""
Definition:
-----------
The `except` block is used to handle an exception that occurs inside a `try` block.
When an exception occurs, Python searches for a matching `except` block and executes it.
This allows the program to handle errors without stopping unexpectedly.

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
Step 1: Python executes the code inside the `try` block.
Step 2: If an exception occurs, Python stops the remaining `try` code.
Step 3: Python checks the `except` blocks for a matching exception type.
Step 4: The matching `except` block is executed.
Step 5: The program continues after the exception handling.

Important Points:
-----------------
1. `except` is used to handle exceptions.
2. `except` is normally used with a `try` block.
3. A specific exception type can be written after `except`.
4. Multiple `except` blocks can handle different exception types.
5. Only the matching `except` block is executed.
6. A bare `except` can catch many exceptions, but specific exceptions are preferred.
7. The `except` block should contain appropriate error-handling code.
"""


# ---------------- Concept 1: Basic except Block ----------------

try:
    # Division by zero causes an exception
    result = 10 / 0

except ZeroDivisionError:
    # Handle the exception
    print("Cannot divide by zero.")



# ---------------- Concept 2: except with ValueError ----------------

try:
    # Invalid conversion causes ValueError
    number = int("abc")

except ValueError:
    # Handle invalid value
    print("Invalid value. Please enter a number.")



# ---------------- Concept 3: except with TypeError ----------------

try:
    # Incompatible data types cause TypeError
    result = "10" + 5

except TypeError:
    # Handle type mismatch
    print("Cannot combine string and integer.")



# ---------------- Concept 4: Multiple except Blocks ----------------

try:
    number = int(input("Enter a number: "))

    # Division may cause ZeroDivisionError
    result = 100 / number

    print("Result:", result)

except ValueError:
    # Handle invalid input
    print("Please enter a valid integer.")

except ZeroDivisionError:
    # Handle zero input
    print("Number cannot be zero.")



# ---------------- Concept 5: except with Exception Object ----------------

try:
    # Cause a division error
    result = 10 / 0

except ZeroDivisionError as error:
    # Store the exception in a variable
    print("Error:", error)



# ---------------- Concept 6: Generic except ----------------

try:
    # This may cause an exception
    number = int("abc")

except:
    # Handle the exception
    print("Something went wrong.")