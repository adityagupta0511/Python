# ---------------- Python - Generator Functions ----------------
"""
Definition:
-----------
A Generator Function is a function that uses the yield keyword to produce
values one at a time.
It returns a Generator object instead of returning all values at once.

Syntax:
-------
def function_name():
    yield value

Examples:
---------
def numbers():
    for i in range(1, 6):
        yield i

for number in numbers():
    print(number)

Logic:
------
Step 1: Define a function using def.
Step 2: Use yield instead of return to produce a value.
Step 3: Calling the function creates a Generator object.
Step 4: Each next() call resumes the function from where it stopped.
Step 5: When the function finishes, the Generator raises StopIteration.

Important Points:
-----------------
1. A Generator Function contains the yield keyword.
2. Calling a Generator Function returns a Generator object.
3. yield produces one value at a time.
4. The function pauses at yield and resumes from the same point.
5. Generators are memory-efficient because they do not store all values at once.
6. A Generator can be used with next() and for loops.
7. return ends the Generator Function.
"""


# ---------------- Concept 1: Basic Generator Function ----------------

# Define a Generator Function
def numbers():
    yield 1
    yield 2
    yield 3


# Call the Generator Function
generator = numbers()

# Get values using next()
print(next(generator))
print(next(generator))
print(next(generator))



# ---------------- Concept 2: Generator Function with for Loop ----------------

# Define a Generator Function
def numbers():
    for i in range(1, 6):
        yield i


# Use the Generator with a for loop
for number in numbers():
    print(number)



# ---------------- Concept 3: Generator Function with Calculation ----------------

# Define a Generator Function
def squares(limit):
    for i in range(1, limit + 1):
        yield i * i


# Generate squares
for square in squares(5):
    print(square)



# ---------------- Concept 4: Generator Function with Condition ----------------

# Define a Generator Function
def even_numbers(limit):
    for i in range(1, limit + 1):
        if i % 2 == 0:
            yield i


# Generate even numbers
for number in even_numbers(10):
    print(number)



# ---------------- Concept 5: Generator Function with a List ----------------

# Define a Generator Function
def get_items(items):
    for item in items:
        yield item


# Create a List
numbers = [10, 20, 30, 40]

# Generate items one at a time
for number in get_items(numbers):
    print(number)



# ---------------- Concept 6: Generator Function vs return ----------------

# Generator Function using yield
def generator_function():
    yield 10
    yield 20
    yield 30


# Normal Function using return
def normal_function():
    return [10, 20, 30]


# Display the results
print(generator_function())
print(normal_function())



# ---------------- Concept 7: Generator Function with next() ----------------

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