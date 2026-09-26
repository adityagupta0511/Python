# ---------------- Iterators vs Generators ----------------

"""
Definition:
-----------
An Iterator is an object that allows us to access elements one by one using `next()`.
A Generator is a special type of iterator created using a generator function (`yield`) or a generator expression.
Generators provide a simpler way to create iterators.

Syntax:
-------
# Iterator
iterator = iter(iterable)
next(iterator)

# Generator Function
def generator_function():
    yield value

# Generator Expression
generator = (expression for item in iterable)

Examples:
---------
numbers = [10, 20, 30]
iterator = iter(numbers)

def generate_numbers():
    yield 10
    yield 20
    yield 30

numbers = (number for number in range(1, 4))

Logic:
------
Step 1: An iterable such as a list can be converted into an iterator using `iter()`.
Step 2: `next()` retrieves the next value from an iterator.
Step 3: A generator automatically creates an iterator.
Step 4: `yield` pauses a generator and remembers its state.
Step 5: Generator expressions provide a short way to create generators.
Step 6: Both iterators and generators produce values one by one.

Important Points:
-----------------
1. Every generator is an iterator.
2. Every iterator is not a generator.
3. Iterators commonly use `iter()` and `next()`.
4. Generators commonly use `yield` or generator expressions.
5. Generators are easier to write than custom iterators.
6. Both can be memory-efficient because values can be produced one by one.
7. Both support `next()` and can be used in `for` loops.
"""


# ---------------- Concept 1: Creating an Iterator ----------------

numbers = [10, 20, 30]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))



# ---------------- Concept 2: Creating a Generator Function ----------------

def generate_numbers():
    yield 10
    yield 20
    yield 30


generator = generate_numbers()

print(next(generator))
print(next(generator))
print(next(generator))



# ---------------- Concept 3: Generator is an Iterator ----------------

def generate_numbers():
    yield 10
    yield 20
    yield 30


generator = generate_numbers()

print(iter(generator) is generator)

print(next(generator))
print(next(generator))
print(next(generator))



# ---------------- Concept 4: Iterator vs Generator Syntax ----------------

# Iterator
numbers = [10, 20, 30]
iterator = iter(numbers)

print("Iterator:", next(iterator))

# Generator
def generate_numbers():
    yield 10
    yield 20
    yield 30


generator = generate_numbers()

print("Generator:", next(generator))



# ---------------- Concept 5: Generator Expression is Also an Iterator ----------------

numbers = (number ** 2 for number in range(1, 4))

print(next(numbers))
print(next(numbers))
print(next(numbers))

print("Is Iterator:", iter(numbers) is numbers)



# ---------------- Concept 6: Iterator and Generator with for Loop ----------------

# Iterator
numbers = [10, 20, 30]
iterator = iter(numbers)

for number in iterator:
    print("Iterator:", number)

# Generator
def generate_numbers():
    yield 10
    yield 20
    yield 30


generator = generate_numbers()

for number in generator:
    print("Generator:", number)



# ---------------- Concept 7: Iterator vs Generator ----------------

"""
Iterator:
    - Can be created using iter().
    - Uses next() to retrieve values.
    - Custom iterators require __iter__() and __next__().
    - More code may be required for custom iteration.

Generator:
    - Created using yield or generator expressions.
    - Automatically provides iterator behavior.
    - Preserves its state automatically.
    - Usually simpler and cleaner to write.
    - Every generator is an iterator.
"""