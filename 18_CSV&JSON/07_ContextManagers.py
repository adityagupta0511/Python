# ---------------- Context Managers ----------------

"""
Definition:
-----------
A Context Manager is a Python mechanism used to manage resources automatically.
It ensures that resources are properly acquired and released, even when an
error occurs during execution.

The with statement is the most common way to use a context manager.

Syntax:
-------
with expression as variable:
    # Code block

class ContextManager:
    def __enter__(self):
        # Setup code
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        # Cleanup code

Examples:
---------
with open("example.txt", "r") as file:
    data = file.read()

class MyContext:
    def __enter__(self):
        print("Entering context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context")

with MyContext():
    print("Inside context")

Logic:
------
Step 1: Use the with statement to start a context.
Step 2: Python calls __enter__() when entering the context.
Step 3: Execute the code inside the with block.
Step 4: Python calls __exit__() when leaving the context.
Step 5: __exit__() performs cleanup and can handle exceptions.

Important Points:
-----------------
1. The with statement is used to work with context managers.
2. Context managers are useful for automatic resource management.
3. __enter__() runs when entering the with block.
4. __exit__() runs when leaving the with block.
5. __exit__() is called even if an exception occurs inside the with block.
6. File objects are common examples of context managers.
7. The with statement makes resource cleanup safer and simpler.
8. A custom context manager can be created using __enter__() and __exit__().
"""


# ---------------- Concept 1: with Statement ----------------

# Open the file using a context manager
with open("example.txt", "w") as file:

    # Write data to the file
    file.write("Hello, Python!")

# The file is automatically closed here



# ---------------- Concept 2: Context Manager Concept ----------------

class MyContext:

    def __enter__(self):
        print("Entering the context")

        # Return the value available after "as"
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting the context")


# Create and use the context manager
with MyContext():
    print("Inside the context")



# ---------------- Concept 3: __enter__() ----------------

class MyContext:

    def __enter__(self):
        print("Context started")

        # Return a value to the with statement
        return "Hello from __enter__()"

    def __exit__(self, exc_type, exc_value, traceback):
        print("Context ended")


# Store the value returned by __enter__()
with MyContext() as message:
    print(message)



# ---------------- Concept 4: __exit__() ----------------

class MyContext:

    def __enter__(self):
        print("Entering context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        # Perform cleanup
        print("Exiting context")


with MyContext():
    print("Working inside context")



# ---------------- Concept 5: __exit__() Handling an Exception ----------------

class MyContext:

    def __enter__(self):
        print("Entering context")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context")

        # Return True to suppress the exception
        return True


with MyContext():
    print("Inside context")

    # This exception is suppressed by __exit__()
    raise ValueError("Something went wrong")

print("Program continues")



# ---------------- Concept 6: __exit__() Exception Information ----------------

class MyContext:

    def __enter__(self):
        print("Entering context")

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exception Type:", exc_type)
        print("Exception Value:", exc_value)
        print("Traceback:", traceback)


try:
    with MyContext():
        print("Inside context")

        # Generate an exception
        raise ValueError("Invalid value")

except ValueError:
    print("Exception handled outside the context")



# ---------------- Concept 7: Context Manager for Resource Management ----------------

class DatabaseConnection:

    def __enter__(self):
        # Open the resource
        print("Database connection opened")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        # Close the resource
        print("Database connection closed")


with DatabaseConnection():
    print("Performing database operations")



# ---------------- Concept 8: Context Manager Flow ----------------

class MyContext:

    def __enter__(self):
        print("1. __enter__()")

        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("3. __exit__()")


with MyContext():
    print("2. Code inside with block")



# ---------------- Concept 9: Context Manager Equivalent Flow ----------------

class MyContext:

    def __enter__(self):
        print("Entering context")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        print("Exiting context")


# Normal context manager usage
with MyContext() as context:
    print("Using context")

"""
Conceptual flow:

context = MyContext()
context.__enter__()

try:
    print("Using context")
finally:
    context.__exit__(...)
"""



# ---------------- Concept 10: Context Manager Summary ----------------

"""
with Statement:
---------------
Provides a clean way to use a context manager.

__enter__():
------------
Runs when entering the with block.
Usually performs setup and returns a value.

__exit__():
-----------
Runs when leaving the with block.
Usually performs cleanup.
It also receives exception information.

Context Manager:
----------------
A class implementing __enter__() and __exit__() can be used
with the with statement.

Common Uses:
------------
Files
Database connections
Locks
Network resources
Temporary resources
"""