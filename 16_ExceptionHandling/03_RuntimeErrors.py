# ---------------- Runtime Errors ----------------

"""
Definition:
-----------
A Runtime Error is an error that occurs while a Python program is running.
The code has valid syntax, but an unexpected situation occurs during execution.
Runtime errors are usually represented by exceptions and can often be handled using `try-except`.

Syntax:
-------
try:
    # Code that may cause a runtime error
except ExceptionType:
    # Code to handle the exception

Examples:
---------
number = 10 / 0
number = int("abc")
print(numbers[10])

Logic:
------
Step 1: Python successfully checks the syntax of the program.
Step 2: The program starts executing.
Step 3: An unexpected situation occurs during execution.
Step 4: Python raises an exception.
Step 5: Use `try-except` to handle the exception when appropriate.

Important Points:
-----------------
1. Runtime errors occur while the program is executing.
2. The syntax of the code can be completely correct.
3. Runtime errors are commonly represented by exceptions.
4. Common runtime exceptions include `ZeroDivisionError`, `ValueError`, `TypeError`, `IndexError`, and `KeyError`.
5. Runtime errors can often be handled using `try-except`.
6. The exact exception type helps identify the cause of the problem.
7. Runtime errors are different from syntax errors because the program starts executing before the problem occurs.
"""


# ---------------- Concept 1: ZeroDivisionError ----------------

number = 10

try:
    # Division by zero causes a runtime exception
    result = number / 0
    print(result)

except ZeroDivisionError:
    # Handle division by zero
    print("Cannot divide by zero.")



# ---------------- Concept 2: ValueError ----------------

try:
    # Invalid string conversion causes ValueError
    number = int("abc")
    print(number)

except ValueError:
    # Handle invalid value
    print("Invalid value for integer conversion.")



# ---------------- Concept 3: TypeError ----------------

try:
    # Incompatible data types cause TypeError
    result = "10" + 5
    print(result)

except TypeError:
    # Handle incompatible types
    print("Cannot add string and integer.")



# ---------------- Concept 4: IndexError ----------------

numbers = [10, 20, 30]

try:
    # Index 5 does not exist
    print(numbers[5])

except IndexError:
    # Handle invalid index
    print("Index is out of range.")



# ---------------- Concept 5: KeyError ----------------

student = {
    "name": "Aditya",
    "age": 20
}

try:
    # The key "marks" does not exist
    print(student["marks"])

except KeyError:
    # Handle missing dictionary key
    print("Key does not exist.")



# ---------------- Concept 6: Handling Runtime Errors ----------------

try:
    # This code may cause an exception
    number = int(input("Enter a number: "))
    result = 100 / number

    print("Result:", result)

except ValueError:
    # Handle non-numeric input
    print("Please enter a valid number.")

except ZeroDivisionError:
    # Handle zero input
    print("Number cannot be zero.")