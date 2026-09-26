# ---------------- Python - StopIteration ----------------
"""
Definition:
-----------
StopIteration is an exception raised by an Iterator when there are no more
elements to return.
It tells Python that the Iterator has been completely consumed.

Syntax:
-------
next(iterator)

try:
    value = next(iterator)
except StopIteration:
    statement

Examples:
---------
numbers = [10, 20]
iterator = iter(numbers)
print(next(iterator))
print(next(iterator))
print(next(iterator))    # Raises StopIteration

Logic:
------
Step 1: Create an Iterable.
Step 2: Convert it into an Iterator using iter().
Step 3: Get values using next().
Step 4: When all values have been returned, the next() call raises StopIteration.
Step 5: A for loop automatically handles StopIteration.

Important Points:
-----------------
1. StopIteration is an exception used by the Iterator protocol.
2. It occurs when an Iterator has no more values.
3. next() raises StopIteration when the Iterator is exhausted.
4. A for loop automatically handles StopIteration.
5. try-except can be used to handle StopIteration manually.
6. next(iterator, default) can be used to avoid StopIteration.
7. Once an Iterator is exhausted, calling next() again continues to raise StopIteration.
"""


# ---------------- Concept 1: Basic StopIteration ----------------

# Create a List
numbers = [10, 20]

# Create an Iterator
iterator = iter(numbers)

# Get available values
print(next(iterator))
print(next(iterator))

# This raises StopIteration because no values remain
try:
    print(next(iterator))
except StopIteration:
    print("Iterator is exhausted")



# ---------------- Concept 2: Handling StopIteration with try-except ----------------

# Create a List
numbers = [10, 20, 30]

# Create an Iterator
iterator = iter(numbers)

# Get values until the Iterator is exhausted
while True:
    try:
        print(next(iterator))
    except StopIteration:
        print("No more values")
        break



# ---------------- Concept 3: StopIteration with next() Default Value ----------------

# Create a List
numbers = [10, 20]

# Create an Iterator
iterator = iter(numbers)

# Get values
print(next(iterator))
print(next(iterator))

# Return a default value instead of raising StopIteration
print(next(iterator, "No more values"))



# ---------------- Concept 4: StopIteration is Automatically Handled by for Loop ----------------

# Create a List
numbers = [10, 20, 30]

# Create an Iterator
iterator = iter(numbers)

# The for loop automatically stops when the Iterator is exhausted
for number in iterator:
    print(number)



# ---------------- Concept 5: StopIteration After Iterator is Exhausted ----------------

# Create a List
numbers = [10, 20]

# Create an Iterator
iterator = iter(numbers)

# Consume all values
print(next(iterator))
print(next(iterator))

# Handle StopIteration
try:
    next(iterator)
except StopIteration:
    print("No more values")

# The Iterator remains exhausted
try:
    next(iterator)
except StopIteration:
    print("Iterator is still exhausted")