# ---------------- yield vs return ----------------

"""
Definition:
-----------
`return` sends a value back from a function and completely ends the function.
`yield` sends a value from a generator function and pauses the function, allowing it to continue later.

Syntax:
-------
def function_name():
    return value

def generator_name():
    yield value

Examples:
---------
def get_number():
    return 10

def generate_number():
    yield 10

Logic:
------
Step 1: `return` gives a value and terminates the function.
Step 2: `yield` gives a value and pauses the function.
Step 3: A function using `return` normally produces a single result at that point.
Step 4: A function using `yield` produces values one by one.
Step 5: The generator resumes from where it was paused when the next value is requested.

Important Points:
-----------------
1. `return` terminates the function immediately.
2. `yield` pauses the function instead of terminating it.
3. `return` is used in normal functions.
4. `yield` is used to create generator functions.
5. `yield` is memory-efficient because values are generated one at a time.
6. A function containing `yield` returns a generator object.
7. `yield` remembers the function's state between iterations.
"""


# ---------------- Concept 1: return Terminates the Function ----------------

def return_example():
    print("Start")
    return 10
    print("This line will not execute")


result = return_example()

print("Returned Value:", result)



# ---------------- Concept 2: yield Pauses the Function ----------------

def yield_example():
    print("Start")
    yield 10
    print("Function Resumed")
    yield 20


numbers = yield_example()

print("First Value:", next(numbers))
print("Second Value:", next(numbers))



# ---------------- Concept 3: return Produces a Result ----------------

def get_numbers():
    return [10, 20, 30, 40]


numbers = get_numbers()

print("Numbers:", numbers)



# ---------------- Concept 4: yield Produces Values One by One ----------------

def generate_numbers():
    yield 10
    yield 20
    yield 30
    yield 40


numbers = generate_numbers()

for number in numbers:
    print("Generated:", number)



# ---------------- Concept 5: yield Preserves Function State ----------------

def count_numbers():
    number = 1

    while number <= 3:
        yield number
        number += 1


counter = count_numbers()

print(next(counter))
print(next(counter))
print(next(counter))



# ---------------- Concept 6: yield vs return ----------------

def using_return():
    return [10, 20, 30]


def using_yield():
    yield 10
    yield 20
    yield 30


print("Using return:", using_return())

print("Using yield:", using_yield())



# ---------------- Concept 7: Memory Efficiency of yield ----------------

def generate_large_numbers():
    for number in range(1, 6):
        yield number


numbers = generate_large_numbers()

for number in numbers:
    print("Generated Number:", number)