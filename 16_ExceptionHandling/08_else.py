# ---------------- else Block in Exception Handling ----------------

"""
Definition:
-----------
The `else` block is used with `try-except` to execute code when no exception occurs
inside the `try` block.
It runs only when the `try` block completes successfully.

Syntax:
-------
try:
    # Code that may cause an exception
except ExceptionType:
    # Code to handle the exception
else:
    # Code executed when no exception occurs

Examples:
---------
try:
    number = int(input("Enter a number: "))
except ValueError:
    print("Invalid input.")
else:
    print("Valid number:", number)

Logic:
------
Step 1: Python executes the `try` block.
Step 2: If an exception occurs, the matching `except` block runs.
Step 3: If no exception occurs, the `except` block is skipped.
Step 4: When no exception occurs, the `else` block runs.
Step 5: The program continues after the `else` block.

Important Points:
-----------------
1. `else` runs only when the `try` block completes without an exception.
2. `else` must be used after `try` and `except`.
3. If an exception occurs, `else` is skipped.
4. `else` is useful for code that should run only after successful execution.
5. Keep risky code inside `try` and successful-result code inside `else`.
6. `else` is different from the normal `if-else` statement.
"""


# ---------------- Concept 1: Basic try-except-else ----------------

try:
    # Code executes successfully
    number = 10 / 2

except ZeroDivisionError:
    # Runs if division by zero occurs
    print("Cannot divide by zero.")

else:
    # Runs because no exception occurred
    print("Result:", number)



# ---------------- Concept 2: else is Skipped When Exception Occurs ----------------

try:
    # This causes an exception
    number = 10 / 0

except ZeroDivisionError:
    # Handle the exception
    print("Cannot divide by zero.")

else:
    # This block will not execute
    print("Result:", number)



# ---------------- Concept 3: else with User Input ----------------

try:
    # Convert input into an integer
    number = int(input("Enter a number: "))

except ValueError:
    # Handle invalid input
    print("Please enter a valid integer.")

else:
    # Runs only when conversion succeeds
    print("You entered:", number)



# ---------------- Concept 4: else with Multiple Exceptions ----------------

try:
    number = int(input("Enter a number: "))

    # Division may cause ZeroDivisionError
    result = 100 / number

except ValueError:
    # Handle invalid input
    print("Please enter a valid integer.")

except ZeroDivisionError:
    # Handle division by zero
    print("Number cannot be zero.")

else:
    # Runs only when both operations succeed
    print("Result:", result)



# ---------------- Concept 5: else for Successful Operation ----------------

try:
    number1 = 20
    number2 = 5

    # Perform division
    result = number1 / number2

except ZeroDivisionError:
    # Handle division error
    print("Cannot divide by zero.")

else:
    # Process the successful result
    print("Division successful.")
    print("Result:", result)