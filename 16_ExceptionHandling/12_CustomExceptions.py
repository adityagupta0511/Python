# ---------------- Custom Exceptions ----------------

"""
Definition:
-----------
A Custom Exception is a user-defined exception created by the programmer for a specific
application or situation.
Custom exceptions are created by defining a class that inherits from `Exception`.
They make error handling more meaningful and easier to understand.

Syntax:
-------
class CustomException(Exception):
    pass

raise CustomException("Error message")

Examples:
---------
class InvalidAgeError(Exception):
    pass

raise InvalidAgeError("Age must be 18 or above.")

Logic:
------
Step 1: Create a class for the custom exception.
Step 2: Inherit the class from `Exception`.
Step 3: Use `raise` to generate the custom exception.
Step 4: Use `try-except` to handle the custom exception.
Step 5: Provide a meaningful error message when raising the exception.

Important Points:
-----------------
1. Custom exceptions are created using classes.
2. A custom exception should normally inherit from `Exception`.
3. `raise` is used to generate a custom exception.
4. `try-except` can be used to handle a custom exception.
5. Custom exceptions make application-specific errors easier to understand.
6. Custom exception names normally end with `Error`.
"""


# ---------------- Concept 1: Creating a Custom Exception ----------------

# Create a custom exception class
class InvalidAgeError(Exception):
    pass


# Raise the custom exception
try:
    raise InvalidAgeError("Age must be 18 or above.")

except InvalidAgeError as error:
    # Handle the custom exception
    print("Error:", error)



# ---------------- Concept 2: Custom Exception with a Condition ----------------

class NegativeNumberError(Exception):
    pass


number = -10

try:
    # Check for an invalid number
    if number < 0:
        raise NegativeNumberError("Number cannot be negative.")

    print("Number:", number)

except NegativeNumberError as error:
    # Handle the custom exception
    print("Error:", error)



# ---------------- Concept 3: Custom Exception in a Function ----------------

class InsufficientBalanceError(Exception):
    pass


def withdraw(balance, amount):
    # Check whether balance is sufficient
    if amount > balance:
        raise InsufficientBalanceError("Insufficient balance.")

    return balance - amount


try:
    # Try to withdraw money
    remaining_balance = withdraw(1000, 1500)

    print("Remaining Balance:", remaining_balance)

except InsufficientBalanceError as error:
    # Handle insufficient balance
    print("Error:", error)



# ---------------- Concept 4: Custom Exception with User Input ----------------

class InvalidMarksError(Exception):
    pass


try:
    marks = int(input("Enter marks: "))

    # Validate marks
    if marks < 0 or marks > 100:
        raise InvalidMarksError("Marks must be between 0 and 100.")

    print("Marks:", marks)

except ValueError:
    # Handle invalid input type
    print("Please enter a valid integer.")

except InvalidMarksError as error:
    # Handle invalid marks
    print("Error:", error)



# ---------------- Concept 5: Custom Exception with Custom Message ----------------

class PasswordTooShortError(Exception):
    pass


def check_password(password):
    # Check password length
    if len(password) < 8:
        raise PasswordTooShortError("Password must contain at least 8 characters.")

    return True


try:
    # Validate password
    check_password("python")

except PasswordTooShortError as error:
    # Handle the custom exception
    print("Error:", error)