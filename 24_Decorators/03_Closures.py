# ---------------- Closures ----------------

"""
Definition:
-----------
A Closure is a nested function that remembers and can access variables from
its enclosing function even after the enclosing function has finished execution.

Syntax:
-------
def outer_function(value):
    def inner_function():
        print(value)
    return inner_function

closure = outer_function(value)
closure()

Examples:
---------
def outer_function(message):
    def inner_function():
        print(message)
    return inner_function

greet = outer_function("Hello")
greet()

Logic:
------
Step 1: Create an outer function with a variable.
Step 2: Define an inner function inside the outer function.
Step 3: Use the outer function's variable inside the inner function.
Step 4: Return the inner function.
Step 5: Store the returned function in a variable.
Step 6: Call the returned function even after the outer function has finished.
Step 7: The inner function remembers the value from the outer function.

Important Points:
-----------------
1. A closure is created when an inner function remembers variables from its enclosing scope.
2. The outer function must return or otherwise preserve the inner function.
3. The inner function can access the enclosing function's variables.
4. The remembered variable remains available after the outer function finishes.
5. Closures are useful for data hiding, function factories, and decorators.
6. Closures are closely related to nested functions and decorators.
"""


# ---------------- Concept 1: Basic Closure ----------------

def outer_function():

    # Variable remembered by the inner function
    message = "Hello, Aditya!"

    def inner_function():
        print(message)

    # Return the inner function
    return inner_function


# Create a closure
greet = outer_function()

# The closure remembers message
greet()



# ---------------- Concept 2: Closure with Parameter ----------------

def outer_function(name):

    def inner_function():
        print("Hello,", name)

    return inner_function


# Create a closure with a specific name
greet = outer_function("Aditya")

greet()



# ---------------- Concept 3: Multiple Closures ----------------

def outer_function(name):

    def inner_function():
        print("Hello,", name)

    return inner_function


# Create different closures
greet_aditya = outer_function("Aditya")
greet_rahul = outer_function("Rahul")

greet_aditya()
greet_rahul()



# ---------------- Concept 4: Closure Remembering Different Values ----------------

def multiplier(number):

    def multiply(value):
        return value * number

    # Return the inner function
    return multiply


# Create multiplication closures
double = multiplier(2)
triple = multiplier(3)

print(double(10))
print(triple(10))



# ---------------- Concept 5: Closure with State ----------------

def counter():

    count = 0

    def increment():
        nonlocal count

        # Update the remembered variable
        count += 1

        return count

    return increment


# Create a counter closure
count = counter()

print(count())
print(count())
print(count())



# ---------------- Concept 6: nonlocal in Closures ----------------

def outer_function():

    message = "Hello"

    def inner_function():
        nonlocal message

        # Modify the outer variable
        message = "Hello, Aditya!"

        return message

    return inner_function


change_message = outer_function()

print(change_message())