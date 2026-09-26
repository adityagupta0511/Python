# ---------------- Python - yield Keyword ----------------
"""
Definition:
-----------
The yield keyword is used inside a Generator Function to produce values
one at a time.
Unlike return, yield pauses the function and preserves its current state.
The function resumes from the same point when the next value is requested.

Syntax:
-------
def function_name():
    yield value

Examples:
---------
def numbers():
    yield 10
    yield 20
    yield 30

generator = numbers()
print(next(generator))
print(next(generator))

Logic:
------
Step 1: Define a function containing yield.
Step 2: Calling the function creates a Generator.
Step 3: yield produces a value and pauses the function.
Step 4: next() resumes the function from where it paused.
Step 5: When there are no more yield statements, the Generator is exhausted.

Important Points:
-----------------
1. yield is used to create Generator Functions.
2. yield produces a value without ending the function permanently.
3. The function pauses at yield.
4. The function resumes from the same position on the next iteration.
5. yield preserves the function's state between iterations.
6. A function containing yield returns a Generator object.
7. yield is memory-efficient because values are produced one at a time.
8. return ends a function, while yield pauses a Generator Function.
"""


# ---------------- Concept 1: Basic Use of yield ----------------

# Define a Generator Function
def numbers():
    yield 10
    yield 20
    yield 30


# Create a Generator
generator = numbers()

# Get values one at a time
print(next(generator))
print(next(generator))
print(next(generator))



# ---------------- Concept 2: yield with a for Loop ----------------

# Define a Generator Function
def numbers():
    yield 10
    yield 20
    yield 30


# Iterate through the Generator
for number in numbers():
    print(number)



# ---------------- Concept 3: yield Pauses and Resumes a Function ----------------

# Define a Generator Function
def numbers():
    print("Start")
    yield 10

    print("After first yield")
    yield 20

    print("After second yield")
    yield 30


# Create a Generator
generator = numbers()

# Function starts and pauses at the first yield
print(next(generator))

# Function resumes and pauses at the second yield
print(next(generator))

# Function resumes and pauses at the third yield
print(next(generator))



# ---------------- Concept 4: yield with a Loop ----------------

# Define a Generator Function
def count(limit):
    for number in range(1, limit + 1):
        yield number


# Generate numbers one at a time
for number in count(5):
    print(number)



# ---------------- Concept 5: yield with a Condition ----------------

# Define a Generator Function
def even_numbers(limit):
    for number in range(1, limit + 1):
        if number % 2 == 0:
            yield number


# Generate only even numbers
for number in even_numbers(10):
    print(number)



# ---------------- Concept 6: yield vs return ----------------

# Function using return
def normal_function():
    return [10, 20, 30]


# Function using yield
def generator_function():
    yield 10
    yield 20
    yield 30


# Call both functions
normal_result = normal_function()
generator_result = generator_function()

# Display the results
print(normal_result)
print(generator_result)



# ---------------- Concept 7: yield Preserves State ----------------

# Define a Generator Function
def counter():
    number = 1

    yield number
    number += 1

    yield number
    number += 1

    yield number


# Create a Generator
generator = counter()

# Get values one at a time
print(next(generator))
print(next(generator))
print(next(generator))