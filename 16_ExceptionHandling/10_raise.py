# ---------------- raise Statement ----------------

"""
Definition:
-----------
The `raise` statement is used to manually generate an exception in Python.
It allows the programmer to stop normal execution and report a specific error when
a particular condition occurs.

Syntax:
-------
raise ExceptionType
raise ExceptionType("error message")

Examples:
---------
raise ValueError
raise ValueError("Invalid age")

Logic:
------
Step 1: Check a condition in the program.
Step 2: If the condition is invalid, use `raise`.
Step 3: Python creates the specified exception.
Step 4: The exception can be handled using `try-except`.
Step 5: If it is not handled, the program terminates with the exception.

Important Points:
-----------------
1. `raise` is used to manually generate an exception.
2. A specific exception type should usually be raised.
3. An error message can be provided with the exception.
4. `raise` is commonly used for input validation.
5. A raised exception can be handled using `try-except`.
6. `raise` can also be used to re-raise an exception inside an `except` block.
"""


# ---------------- Concept 1: Basic raise ----------------

age = 15

if age < 18:
    # Manually raise an exception
    raise ValueError("Age must be 18 or above.")



# ---------------- Concept 2: raise with Error Message ----------------

number = -5

if number < 0:
    # Raise an exception with a message
    raise ValueError("Number cannot be negative.")



# ---------------- Concept 3: raise with try-except ----------------

try:
    age = 15

    # Raise an exception for invalid age
    if age < 18:
        raise ValueError("Age must be 18 or above.")

except ValueError as error:
    # Handle the raised exception
    print("Error:", error)



# ---------------- Concept 4: raise for Input Validation ----------------

try:
    age = int(input("Enter your age: "))

    # Validate the age
    if age < 0:
        raise ValueError("Age cannot be negative.")

    print("Age:", age)

except ValueError as error:
    # Handle invalid input or raised exception
    print("Error:", error)



# ---------------- Concept 5: raise in a Function ----------------

def withdraw(balance, amount):
    # Check for invalid withdrawal amount
    if amount <= 0:
        raise ValueError("Amount must be greater than zero.")

    # Check available balance
    if amount > balance:
        raise ValueError("Insufficient balance.")

    return balance - amount


try:
    # Call the function
    remaining_balance = withdraw(1000, 1200)

    print("Remaining Balance:", remaining_balance)

except ValueError as error:
    # Handle the raised exception
    print("Error:", error)



# ---------------- Concept 6: Re-raise an Exception ----------------

try:
    number = int("abc")

except ValueError:
    # Handle the exception locally
    print("ValueError occurred.")

    # Re-raise the same exception
    raise