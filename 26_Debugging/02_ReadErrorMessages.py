# ---------------- Reading Error Messages ----------------

"""
Definition:
-----------
Reading Error Messages is the process of understanding Python's error output
to identify where an error occurred, what type of error occurred, and why
the program failed.

Python error messages usually contain a traceback, the file name, line number,
error type, and an explanation of the error.

Syntax:
-------
Traceback (most recent call last):
    File "filename.py", line_number, in function_name
        code
ErrorType: error_message

Examples:
---------
print(name)

NameError: name 'name' is not defined

number = int("abc")

ValueError: invalid literal for int() with base 10: 'abc'

Logic:
------
Step 1: Read the traceback from the bottom.
Step 2: Identify the error type.
Step 3: Read the error message.
Step 4: Find the file and line number where the error occurred.
Step 5: Look at the code on that line.
Step 6: Check the surrounding code and variable values.
Step 7: Fix the cause and run the program again.

Important Points:
-----------------
1. The traceback shows the path Python followed before the error occurred.
2. The bottom line usually contains the most important error information.
3. The error type tells you what kind of problem occurred.
4. The error message explains the specific problem.
5. The line number helps you locate the problematic code.
6. Do not only look at the last line; inspect the traceback when necessary.
7. The line reported by Python can sometimes be where the problem becomes visible, not where the underlying mistake was originally made.
8. Common errors include SyntaxError, NameError, TypeError, ValueError, IndexError, and KeyError.
"""


# ---------------- Concept 1: Understanding the Traceback ----------------

# This variable does not exist
print(name)

"""
Example error:

Traceback (most recent call last):
    File "example.py", line 5, in <module>
        print(name)
              ^^^^
NameError: name 'name' is not defined

Reading it:

File:
    example.py

Line:
    5

Code:
    print(name)

Error Type:
    NameError

Error Message:
    name 'name' is not defined
"""



# ---------------- Concept 2: Reading NameError ----------------

def greet():
    print(username)


# username has not been defined
# greet()

"""
Error:

NameError: name 'username' is not defined

Meaning:
Python tried to use username, but no such name was available
in the current scope.
"""



# ---------------- Concept 3: Reading TypeError ----------------

number = 10
text = "20"

# These different types cannot be added directly
# result = number + text

"""
Error:

TypeError: unsupported operand type(s) for +: 'int' and 'str'

Reading it:

Error Type:
    TypeError

Meaning:
The operation was used with incompatible data types.
"""



# ---------------- Concept 4: Reading ValueError ----------------

# The string does not represent a valid integer
# number = int("abc")

"""
Error:

ValueError: invalid literal for int() with base 10: 'abc'

Meaning:
The value has the correct general type for the operation,
but its content is not acceptable.
"""



# ---------------- Concept 5: Reading IndexError ----------------

numbers = [10, 20, 30]

# Index 5 does not exist
# print(numbers[5])

"""
Error:

IndexError: list index out of range

Meaning:
The requested list index is outside the valid range.
"""



# ---------------- Concept 6: Reading KeyError ----------------

student = {
    "name": "Aditya",
    "age": 20
}

# The key "marks" does not exist
# print(student["marks"])

"""
Error:

KeyError: 'marks'

Meaning:
The requested dictionary key does not exist.
"""



# ---------------- Concept 7: Reading AttributeError ----------------

numbers = [10, 20, 30]

# Lists do not have an add() method
# numbers.add(40)

"""
Error:

AttributeError: 'list' object has no attribute 'add'

Meaning:
The object exists, but the requested attribute or method
does not exist for that object.
"""



# ---------------- Concept 8: Reading SyntaxError ----------------

# Missing closing parenthesis
# print("Hello"

"""
Example error:

SyntaxError: '(' was never closed

Meaning:
Python could not understand the program's syntax.

SyntaxError occurs before normal program execution.
"""



# ---------------- Concept 9: Reading ZeroDivisionError ----------------

number = 10

# Division by zero is not allowed
# result = number / 0

"""
Error:

ZeroDivisionError: division by zero

Meaning:
The program attempted to divide a number by zero.
"""



# ---------------- Concept 10: Reading Multiple Traceback Levels ----------------

def calculate():
    return divide()


def divide():
    return 10 / 0


# Start the function call
# calculate()

"""
A traceback may contain multiple function calls:

Traceback (most recent call last):
    File "example.py", line 20, in <module>
        calculate()
    File "example.py", line 5, in calculate
        return divide()
    File "example.py", line 9, in divide
        return 10 / 0
ZeroDivisionError: division by zero

Read from bottom:

Error:
    ZeroDivisionError

Cause:
    Division by zero

Location:
    divide()

Call flow:
    main code
       ↓
    calculate()
       ↓
    divide()
       ↓
    10 / 0
"""


# ---------------- Concept 11: Common Python Error Types ----------------

"""
SyntaxError
    Python cannot understand the syntax.

NameError
    A name or variable is not defined.

TypeError
    An operation or function is used with an inappropriate type.

ValueError
    A value has an inappropriate or invalid value.

IndexError
    A sequence index is outside the valid range.

KeyError
    A dictionary key does not exist.

AttributeError
    An object does not have the requested attribute or method.

ZeroDivisionError
    A number was divided by zero.

ImportError
    A requested import cannot be performed.

ModuleNotFoundError
    Python cannot find the requested module.
"""


# ---------------- Concept 12: Error Reading Workflow ----------------

"""
Example:

Traceback (most recent call last):
    File "calculator.py", line 10, in <module>
        result = calculate("10", 20)
    File "calculator.py", line 5, in calculate
        return a + b
TypeError: can only concatenate str (not "int") to str


How to read it:

1. Find the error type:
   TypeError

2. Read the error message:
   A string and integer are being combined incorrectly.

3. Find the final relevant line:
   return a + b

4. Check the values:
   a -> "10" (string)
   b -> 20 (integer)

5. Fix the problem:
   Convert "10" to an integer if addition is intended.

6. Run the program again.
"""


# ---------------- Concept 13: Fixing an Error After Reading the Message ----------------

def calculate(a, b):

    # Convert the input into integers
    a = int(a)
    b = int(b)

    return a + b


result = calculate("10", 20)

print("Result:", result)



# ---------------- Concept 14: Reading Error Messages Summary ----------------

"""
Always look for these five things:

1. Error Type
   What kind of error occurred?

2. Error Message
   What exactly went wrong?

3. File Name
   Which file contains the reported code?

4. Line Number
   Where did Python detect the problem?

5. Code Line
   What code was executing when the error occurred?


Basic Process:

Traceback
    ↓
Bottom Line
    ↓
Error Type
    ↓
Error Message
    ↓
File + Line Number
    ↓
Problematic Code
    ↓
Understand the Cause
    ↓
Fix the Code
    ↓
Run Again
"""