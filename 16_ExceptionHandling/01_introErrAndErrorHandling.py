# ---------------- Introduction to Error and Exception Handling ----------------

"""
Definition:
-----------
An Error is a problem in a Python program that prevents the program from executing correctly.
An Exception is an error that occurs during program execution and can be handled using
exception handling techniques.
Exception handling allows a program to handle unexpected situations without stopping suddenly.

Syntax:
-------
try:
    # Code that may cause an exception
except:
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
Step 2: If no exception occurs, the `except` block is skipped.
Step 3: If an exception occurs, Python looks for a matching `except` block.
Step 4: The matching `except` block handles the exception.
Step 5: The program can continue executing after the exception is handled.

Important Points:
-----------------
1. Errors are problems that can cause a program to fail.
2. Exceptions are runtime problems that can often be handled.
3. `try` contains code that may cause an exception.
4. `except` handles the exception.
5. Exception handling prevents unexpected program termination.
6. Common exceptions include `ValueError`, `TypeError`, `ZeroDivisionError`, and `IndexError`.
7. Syntax errors are generally detected before the program runs, while exceptions occur during execution.
"""


# ---------------- Concept 1: What is an Error? ----------------

# The variable name is not defined
print(name)

# This causes a NameError because `name` does not exist.



# ---------------- Concept 2: What is an Exception? ----------------

number = 10

# This causes a ZeroDivisionError during execution
result = number / 0

print(result)



# ---------------- Concept 3: Basic try-except ----------------

try:
    # Code that may cause an exception
    result = 10 / 0

except ZeroDivisionError:
    # Handle the exception
    print("Cannot divide by zero.")

print("Program continues...")



# ---------------- Concept 4: Handling ValueError ----------------

try:
    # Invalid string conversion causes ValueError
    number = int("abc")

except ValueError:
    # Handle invalid value
    print("Invalid number.")

print("Program continues...")



# ---------------- Concept 5: Handling TypeError ----------------

try:
    # String and integer cannot be added directly
    result = "10" + 5

except TypeError:
    # Handle incompatible data types
    print("Cannot add string and integer.")

print("Program continues...")



# ---------------- Concept 6: Handling IndexError ----------------

numbers = [10, 20, 30]

try:
    # Index 5 does not exist
    print(numbers[5])

except IndexError:
    # Handle invalid index
    print("Index does not exist.")

print("Program continues...")