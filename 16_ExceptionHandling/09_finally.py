# ---------------- finally Block in Exception Handling ----------------

"""
Definition:
-----------
The `finally` block is used with `try-except` to execute code whether an exception occurs or not.
It is mainly used for cleanup operations such as closing files, database connections, or network connections.

Syntax:
-------
try:
    # Code that may cause an exception
except ExceptionType:
    # Code to handle the exception
finally:
    # Code that always executes

Examples:
---------
try:
    number = 10 / 2
except ZeroDivisionError:
    print("Cannot divide by zero.")
finally:
    print("Execution completed.")

Logic:
------
Step 1: Python executes the `try` block.
Step 2: If an exception occurs, the matching `except` block executes.
Step 3: If no exception occurs, the `except` block is skipped.
Step 4: The `finally` block executes in both cases.
Step 5: The program continues after the `finally` block.

Important Points:
-----------------
1. `finally` normally executes whether an exception occurs or not.
2. `finally` is mainly used for cleanup operations.
3. `finally` can be used with `try`, `except`, and `else`.
4. If no exception occurs, `else` executes before `finally`.
5. If an exception occurs and is handled, `finally` still executes.
6. `finally` is useful for releasing resources such as files and connections.
"""


# ---------------- Concept 1: finally Without Exception ----------------

try:
    # Code executes successfully
    result = 10 / 2
    print("Result:", result)

except ZeroDivisionError:
    print("Cannot divide by zero.")

finally:
    # Always executes
    print("Finally block executed.")



# ---------------- Concept 2: finally with Exception ----------------

try:
    # This causes an exception
    result = 10 / 0
    print("Result:", result)

except ZeroDivisionError:
    # Handle the exception
    print("Cannot divide by zero.")

finally:
    # Executes even after an exception
    print("Finally block executed.")



# ---------------- Concept 3: try-except-else-finally ----------------

try:
    # Code executes successfully
    number = 10 / 2

except ZeroDivisionError:
    # Runs if an exception occurs
    print("Cannot divide by zero.")

else:
    # Runs when no exception occurs
    print("Result:", number)

finally:
    # Always executes
    print("Operation completed.")



# ---------------- Concept 4: finally with User Input ----------------

try:
    # Convert input into an integer
    number = int(input("Enter a number: "))

except ValueError:
    # Handle invalid input
    print("Invalid input.")

finally:
    # Always executes
    print("Input process completed.")



# ---------------- Concept 5: finally for Cleanup ----------------

file = None

try:
    # Open a file
    file = open("example.txt", "w")

    # Write data to the file
    file.write("Hello Python")

except OSError:
    # Handle file-related errors
    print("File operation failed.")

finally:
    # Close the file if it was opened
    if file is not None:
        file.close()

    print("File cleanup completed.")