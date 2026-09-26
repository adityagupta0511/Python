# ---------------- Nested Functions ----------------

"""
Definition:
-----------
A Nested Function is a function defined inside another function.
The inner function can access variables from the outer function.

Syntax:
-------
def outer_function():
    def inner_function():
        # Inner function body
    inner_function()

Examples:
---------
def outer_function():
    def inner_function():
        print("Hello")

    inner_function()

outer_function()

Logic:
------
Step 1: Define an outer function.
Step 2: Define another function inside the outer function.
Step 3: The inner function can access variables from the outer function.
Step 4: Call the inner function from the outer function.
Step 5: The inner function can also be returned and used outside the outer function.

Important Points:
-----------------
1. A nested function is defined inside another function.
2. The inner function is normally accessible only inside the outer function.
3. The inner function can access variables from the outer function.
4. Nested functions are useful for organizing related functionality.
5. Nested functions are an important concept for closures and decorators.
"""


# ---------------- Concept 1: Basic Nested Function ----------------

def outer_function():

    # Define the inner function
    def inner_function():
        print("Hello from inner function")

    # Call the inner function
    inner_function()


# Call the outer function
outer_function()



# ---------------- Concept 2: Inner Function Accessing Outer Variable ----------------

def outer_function():

    # Variable of the outer function
    message = "Hello, Aditya!"

    def inner_function():
        # Access the outer function variable
        print(message)

    inner_function()


outer_function()



# ---------------- Concept 3: Nested Function with Parameters ----------------

def outer_function(name):

    def inner_function():
        print("Hello,", name)

    inner_function()


outer_function("Aditya")



# ---------------- Concept 4: Multiple Nested Functions ----------------

def calculator(a, b):

    def add():
        return a + b

    def multiply():
        return a * b

    # Call both inner functions
    print("Addition:", add())
    print("Multiplication:", multiply())


calculator(10, 5)



# ---------------- Concept 5: Returning a Nested Function ----------------

def outer_function():

    def inner_function():
        print("Hello from returned function")

    # Return the inner function
    return inner_function


# Store the returned function
result = outer_function()

# Call the returned function
result()



# ---------------- Concept 6: Nested Function Creating a Closure ----------------

def outer_function(message):

    def inner_function():
        # Remember the outer variable
        print(message)

    return inner_function


# Create a closure
greet = outer_function("Hello, Aditya!")

# The inner function remembers message
greet()



# ---------------- Concept 7: Nested Functions and Decorators ----------------

def decorator(function):

    # Nested function
    def wrapper():
        print("Before function execution")

        # Call the original function
        function()

        print("After function execution")

    # Return the nested function
    return wrapper


@decorator
def greet():
    print("Hello!")


greet()



# ---------------- Concept 8: Local Scope of Nested Functions ----------------

def outer_function():

    def inner_function():
        print("Inner function")

    # Inner function is accessible here
    inner_function()


outer_function()

# inner_function()  # This would cause a NameError