# ---------------- Creating Decorators ----------------

"""
Definition:
-----------
A Decorator is a function that takes another function as an argument,
adds extra functionality to it, and returns a new function.

Syntax:
-------
def decorator(function):
    def wrapper():
        # Additional functionality
        function()
    return wrapper

@decorator
def function():
    # Original functionality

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
Step 1: Create the original function.
Step 2: Create a decorator function that accepts the original function.
Step 3: Define a wrapper function inside the decorator.
Step 4: Add extra functionality inside the wrapper.
Step 5: Call the original function inside the wrapper.
Step 6: Return the wrapper function.
Step 7: Apply the decorator using @decorator.

Important Points:
-----------------
1. A decorator modifies a function without changing its original code.
2. Decorators are based on first-class functions and nested functions.
3. The wrapper function contains the additional behavior.
4. The decorator returns the wrapper function.
5. The @decorator syntax is shorthand for function = decorator(function).
6. Decorators are commonly used for logging, authentication, timing, validation, and caching.
"""


# ---------------- Concept 1: Creating a Basic Decorator ----------------

def decorator(function):

    def wrapper():
        # Add functionality before the function
        print("Before function execution")

        # Call the original function
        function()

        # Add functionality after the function
        print("After function execution")

    return wrapper


@decorator
def greet():
    print("Hello, Aditya!")


greet()



# ---------------- Concept 2: Decorator Without @ Syntax ----------------

def decorator(function):

    def wrapper():
        print("Before function execution")
        function()
        print("After function execution")

    return wrapper


def greet():
    print("Hello!")


# Apply the decorator manually
greet = decorator(greet)

greet()



# ---------------- Concept 3: Decorator with Function Arguments ----------------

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



# ---------------- Concept 4: Decorator with Multiple Arguments ----------------

def decorator(function):

    def wrapper(a, b):
        print("Calculating result")

        # Pass multiple arguments
        result = function(a, b)

        return result

    return wrapper


@decorator
def add(a, b):
    return a + b


print(add(10, 20))



# ---------------- Concept 5: Decorator with *args and **kwargs ----------------

def decorator(function):

    def wrapper(*args, **kwargs):
        print("Function is being executed")

        # Forward all arguments
        result = function(*args, **kwargs)

        return result

    return wrapper


@decorator
def introduce(name, age):
    print("Name:", name)
    print("Age:", age)


introduce("Aditya", 20)



# ---------------- Concept 6: Decorator Returning a Value ----------------

def decorator(function):

    def wrapper(*args, **kwargs):
        # Call the original function
        result = function(*args, **kwargs)

        # Return the original result
        return result * 2

    return wrapper


@decorator
def add(a, b):
    return a + b


print(add(10, 20))



# ---------------- Concept 7: Decorator for Logging ----------------

def log_function(function):

    def wrapper(*args, **kwargs):
        # Display the function name
        print("Calling:", function.__name__)

        result = function(*args, **kwargs)

        print("Function completed")

        return result

    return wrapper


@log_function
def add(a, b):
    return a + b


print("Result:", add(10, 20))



# ---------------- Concept 8: Decorator for Measuring Execution ----------------

import time


def calculate_time(function):

    def wrapper(*args, **kwargs):
        # Record the starting time
        start_time = time.time()

        result = function(*args, **kwargs)

        # Record the ending time
        end_time = time.time()

        print("Execution Time:", end_time - start_time)

        return result

    return wrapper


@calculate_time
def calculate_sum():
    return sum(range(1000000))


print("Result:", calculate_sum())