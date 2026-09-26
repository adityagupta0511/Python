# ---------------- functools.wraps ----------------

"""
Definition:
-----------
functools.wraps is a decorator from Python's functools module.
It is used inside a custom decorator to preserve the original function's
metadata, such as its name, documentation string, and other attributes.

Without functools.wraps, the decorated function usually gets the name
and metadata of the wrapper function.

Syntax:
-------
from functools import wraps

def decorator(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        # Additional functionality
        return function(*args, **kwargs)
    return wrapper

Examples:
---------
from functools import wraps

def decorator(function):
    @wraps(function)
    def wrapper():
        return function()
    return wrapper

@decorator
def greet():
    print("Hello!")

print(greet.__name__)
greet()

Logic:
------
Step 1: Import wraps from functools.
Step 2: Create a decorator function.
Step 3: Define the wrapper function.
Step 4: Apply @wraps(function) to the wrapper.
Step 5: Call the original function from the wrapper.
Step 6: The wrapper keeps important metadata of the original function.

Important Points:
-----------------
1. wraps is imported from the functools module.
2. @wraps(function) is normally placed above the wrapper function.
3. It preserves important metadata of the original function.
4. Without wraps, __name__ and __doc__ can refer to the wrapper.
5. functools.wraps is a best practice when creating decorators.
6. It does not change the main purpose of the decorator; it preserves function metadata.
"""


# ---------------- Concept 1: Decorator Without functools.wraps ----------------

def decorator(function):

    def wrapper():
        # Call the original function
        function()

    return wrapper


@decorator
def greet():
    """This function greets the user."""
    print("Hello, Aditya!")


# The name becomes wrapper
print(greet.__name__)

# The documentation is also not preserved
print(greet.__doc__)



# ---------------- Concept 2: Decorator with functools.wraps ----------------

from functools import wraps


def decorator(function):

    @wraps(function)
    def wrapper():
        # Call the original function
        function()

    return wrapper


@decorator
def greet():
    """This function greets the user."""
    print("Hello, Aditya!")


# The original function name is preserved
print(greet.__name__)

# The original documentation is preserved
print(greet.__doc__)

greet()



# ---------------- Concept 3: functools.wraps with Arguments ----------------

from functools import wraps


def decorator(function):

    @wraps(function)
    def wrapper(*args, **kwargs):
        print("Function is executing")

        # Forward all arguments
        result = function(*args, **kwargs)

        return result

    return wrapper


@decorator
def add(a, b):
    """Returns the sum of two numbers."""
    return a + b


print("Name:", add.__name__)
print("Documentation:", add.__doc__)
print("Result:", add(10, 20))



# ---------------- Concept 4: Preserving Function Metadata ----------------

from functools import wraps


def decorator(function):

    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)

    return wrapper


@decorator
def multiply(a, b):
    """Multiply two numbers."""
    return a * b


# Access the original function's metadata
print("Name:", multiply.__name__)
print("Documentation:", multiply.__doc__)



# ---------------- Concept 5: Practical Logging Decorator ----------------

from functools import wraps


def log_function(function):

    @wraps(function)
    def wrapper(*args, **kwargs):
        # Display the function name
        print("Calling:", function.__name__)

        result = function(*args, **kwargs)

        print("Function completed")

        return result

    return wrapper


@log_function
def calculate_total(a, b):
    """Calculate the total of two numbers."""
    return a + b


print(calculate_total(100, 200))

# Original function metadata is preserved
print(calculate_total.__name__)
print(calculate_total.__doc__)



# ---------------- Concept 6: @wraps Syntax Summary ----------------

"""
Without functools.wraps:
-------------------------
def decorator(function):
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)
    return wrapper

With functools.wraps:
---------------------
from functools import wraps

def decorator(function):
    @wraps(function)
    def wrapper(*args, **kwargs):
        return function(*args, **kwargs)
    return wrapper

Main Purpose:
-------------
@wraps(function) makes the wrapper behave more like the original function
with respect to important metadata such as __name__ and __doc__.
"""