# ---------------- Decorators ----------------

"""
Definition:
-----------
A Decorator is a function that modifies or extends the behavior of another
function without changing its original code.

First-Class Functions:
----------------------
In Python, functions are first-class objects. This means a function can be
stored in a variable, passed as an argument, returned from another function,
and stored in data structures.

Syntax:
-------
def function_name():
    # Function body

variable = function_name
variable()

def outer_function(function):
    def inner_function():
        function()
    return inner_function

Examples:
---------
def greet():
    print("Hello")

message = greet
message()

def execute(function):
    function()

execute(greet)

Logic:
------
Step 1: Define a function.
Step 2: Store the function in another variable.
Step 3: Pass the function as an argument.
Step 4: Return a function from another function.
Step 5: Use these properties to understand how decorators work.

Important Points:
-----------------
1. Functions are objects in Python.
2. A function can be assigned to a variable.
3. A function can be passed as an argument to another function.
4. A function can be returned from another function.
5. First-class functions are the foundation of decorators.
6. Decorators commonly use functions that accept and return other functions.
"""


# ---------------- Concept 1: Function Stored in a Variable ----------------

def greet():
    print("Hello, Aditya!")


# Store the function reference
message = greet

# Call the function using the new variable
message()



# ---------------- Concept 2: Function Passed as an Argument ----------------

def greet():
    print("Hello!")


def execute(function):
    # Call the function received as an argument
    function()


# Pass greet as an argument
execute(greet)



# ---------------- Concept 3: Function Returned from Another Function ----------------

def outer_function():
    def inner_function():
        print("Hello from inner function!")

    # Return the inner function
    return inner_function


# Store the returned function
result = outer_function()

# Call the returned function
result()



# ---------------- Concept 4: Function Used as a Data Value ----------------

def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


# Store functions in a list
operations = [add, subtract]

# Call functions from the list
print(operations[0](10, 5))
print(operations[1](10, 5))



# ---------------- Concept 5: Passing Multiple Functions ----------------

def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def calculate(function, a, b):
    # Execute the received function
    return function(a, b)


print(calculate(add, 10, 5))
print(calculate(multiply, 10, 5))



# ---------------- Concept 6: Basic Decorator Foundation ----------------

def greet():
    print("Hello!")


def decorator(function):
    def wrapper():
        print("Before function execution")

        # Call the original function
        function()

        print("After function execution")

    # Return the wrapper function
    return wrapper


# Replace greet with the decorated function
greet = decorator(greet)

greet()



# ---------------- Concept 7: Decorator with @ Syntax ----------------

def decorator(function):
    def wrapper():
        print("Before function execution")
        function()
        print("After function execution")

    return wrapper


# Apply the decorator
@decorator
def greet():
    print("Hello, Aditya!")


greet()



# ---------------- Concept 8: First-Class Functions and Decorators Relationship ----------------

"""
First-Class Functions:
----------------------
Functions can be:
1. Stored in variables.
2. Passed as arguments.
3. Returned from functions.
4. Stored in lists, tuples, dictionaries, etc.

Decorators:
-----------
Decorators use these properties to:
1. Receive a function.
2. Create additional behavior.
3. Return a new function.
4. Replace the original function with the decorated function.
"""