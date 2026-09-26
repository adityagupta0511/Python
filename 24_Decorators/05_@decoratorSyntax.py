# ---------------- @decorator Syntax ----------------

"""
Definition:
-----------
The @decorator syntax is a shorter and cleaner way to apply a decorator
to a function. It is written directly above the function definition.

Syntax:
-------
@decorator
def function():
    # Function body

The following two approaches are equivalent:

@decorator
def greet():
    print("Hello")

def greet():
    print("Hello")

greet = decorator(greet)

Examples:
---------
def decorator(function):
    def wrapper():
        print("Before")
        function()
        print("After")
    return wrapper

@decorator
def greet():
    print("Hello!")

greet()

Logic:
------
Step 1: Create a decorator function.
Step 2: Define the wrapper function inside the decorator.
Step 3: Write @decorator directly above the function to be decorated.
Step 4: Python automatically applies the decorator to that function.
Step 5: The decorated function now refers to the returned wrapper function.
Step 6: Call the function normally.

Important Points:
-----------------
1. @decorator is called decorator syntax.
2. It must be placed directly above the function definition.
3. @decorator is equivalent to function = decorator(function).
4. It makes decorator code easier to read and maintain.
5. Multiple decorators can be applied to the same function.
6. Decorators can accept functions with arguments using *args and **kwargs.
"""


# ---------------- Concept 1: Basic @decorator Syntax ----------------

def decorator(function):

    def wrapper():
        print("Before function execution")

        # Call the original function
        function()

        print("After function execution")

    return wrapper


# Apply the decorator
@decorator
def greet():
    print("Hello, Aditya!")


greet()



# ---------------- Concept 2: @decorator vs Manual Syntax ----------------

def decorator(function):

    def wrapper():
        print("Hello from decorator")

        function()

    return wrapper


# Using @decorator syntax
@decorator
def greet1():
    print("Hello from greet1")


greet1()


# Without @ syntax
def greet2():
    print("Hello from greet2")


# Apply the decorator manually
greet2 = decorator(greet2)

greet2()



# ---------------- Concept 3: @decorator with Arguments ----------------

def decorator(function):

    def wrapper(name):
        print("Before function execution")

        # Pass the argument to the original function
        function(name)

        print("After function execution")

    return wrapper


@decorator
def greet(name):
    print("Hello,", name)


greet("Aditya")



# ---------------- Concept 4: @decorator with Multiple Arguments ----------------

def decorator(function):

    def wrapper(*args, **kwargs):
        print("Function started")

        # Forward all arguments
        result = function(*args, **kwargs)

        print("Function finished")

        return result

    return wrapper


@decorator
def add(a, b):
    return a + b


print("Result:", add(10, 20))



# ---------------- Concept 5: Multiple Decorators ----------------

def decorator_one(function):

    def wrapper():
        print("Decorator One")

        function()

    return wrapper


def decorator_two(function):

    def wrapper():
        print("Decorator Two")

        function()

    return wrapper


# Apply multiple decorators
@decorator_one
@decorator_two
def greet():
    print("Hello!")


greet()



# ---------------- Concept 6: @decorator Execution Order ----------------

def first(function):

    def wrapper():
        print("First decorator - Before")
        function()
        print("First decorator - After")

    return wrapper


def second(function):

    def wrapper():
        print("Second decorator - Before")
        function()
        print("Second decorator - After")

    return wrapper


# Decorators are applied from bottom to top
@first
@second
def greet():
    print("Hello!")


greet()



# ---------------- Concept 7: Real-World Example - Logging ----------------

def log_function(function):

    def wrapper(*args, **kwargs):
        # Display the function being called
        print("Calling:", function.__name__)

        result = function(*args, **kwargs)

        return result

    return wrapper


@log_function
def add(a, b):
    return a + b


print("Result:", add(10, 20))