# ---------------- Multiple Exceptions ----------------

"""
Definition:
-----------
Multiple Exceptions means handling different types of exceptions that may occur in the same
`try` block.
Python allows multiple `except` blocks, where each block handles a specific exception.
This helps the program respond appropriately to different errors.

Syntax:
-------
try:
    # Code that may cause exceptions

except ExceptionType1:
    # Handle first exception

except ExceptionType2:
    # Handle second exception

Examples:
---------
try:
    number = int(input("Enter a number: "))
    result = 100 / number
except ValueError:
    print("Invalid input.")
except ZeroDivisionError:
    print("Cannot divide by zero.")

Logic:
------
Step 1: Put code that may cause different exceptions inside the `try` block.
Step 2: Write a separate `except` block for each exception type.
Step 3: Python checks the `except` blocks when an exception occurs.
Step 4: The matching `except` block is executed.
Step 5: Only one matching `except` block is executed for an exception.

Important Points:
-----------------
1. Multiple `except` blocks can be used with one `try` block.
2. Each `except` block can handle a different exception type.
3. Only the first matching `except` block is executed.
4. Specific exceptions should be handled before a general `Exception`.
5. Multiple exception types can also be handled in a single `except` block using a tuple.
6. Multiple exceptions make error handling more specific and readable.
"""


# ---------------- Concept 1: Multiple except Blocks ----------------

try:
    # User input may cause ValueError
    number = int(input("Enter a number: "))

    # Zero may cause ZeroDivisionError
    result = 100 / number

    print("Result:", result)

except ValueError:
    # Handle invalid integer input
    print("Please enter a valid integer.")

except ZeroDivisionError:
    # Handle division by zero
    print("Number cannot be zero.")



# ---------------- Concept 2: Multiple Exceptions with Different Operations ----------------

try:
    numbers = [10, 20, 30]

    index = int(input("Enter index: "))

    # Invalid index may cause IndexError
    print(numbers[index])

except ValueError:
    # Handle invalid index input
    print("Please enter an integer.")

except IndexError:
    # Handle index outside the list
    print("Index is out of range.")



# ---------------- Concept 3: Multiple Exception Types in One except ----------------

try:
    # This can cause ValueError or TypeError
    number = int("abc")

except (ValueError, TypeError):
    # Handle either exception
    print("Invalid value or data type.")



# ---------------- Concept 4: Multiple except with Exception Object ----------------

try:
    number = int(input("Enter a number: "))

    result = 100 / number

    print("Result:", result)

except ValueError as error:
    # Store the exception details
    print("ValueError:", error)

except ZeroDivisionError as error:
    # Store the exception details
    print("ZeroDivisionError:", error)



# ---------------- Concept 5: Specific Exception Before General Exception ----------------

try:
    number = int("abc")

except ValueError:
    # Handle the specific exception first
    print("Invalid integer value.")

except Exception:
    # Handle other unexpected exceptions
    print("Some other error occurred.")