# ---------------- Python - iter() and next() ----------------
"""
Definition:
-----------
iter() and next() are built-in Python functions used to work with Iterators.

iter() converts an Iterable into an Iterator.
next() retrieves the next value from an Iterator.

Syntax:
-------
iterator = iter(iterable)
next(iterator)
next(iterator, default_value)

Examples:
---------
numbers = [10, 20, 30]
iterator = iter(numbers)
print(next(iterator))
print(next(iterator))
print(next(iterator))

Logic:
------
Step 1: Create an Iterable such as a List.
Step 2: Use iter() to create an Iterator.
Step 3: Use next() to get the next element.
Step 4: Each next() call moves the Iterator forward.
Step 5: When no elements remain, next() raises StopIteration unless a default value is provided.

Important Points:
-----------------
1. iter() converts an Iterable into an Iterator.
2. next() retrieves the next value from an Iterator.
3. An Iterator remembers its current position.
4. Calling next() repeatedly moves forward through the Iterator.
5. next() raises StopIteration when the Iterator is exhausted.
6. next(iterator, default) returns the default value instead of raising StopIteration.
7. A for loop internally uses the iterator protocol.
"""


# ---------------- Concept 1: Creating an Iterator Using iter() ----------------

# Create an Iterable
numbers = [10, 20, 30, 40]

# Convert the List into an Iterator
iterator = iter(numbers)

# Display the Iterator
print(iterator)



# ---------------- Concept 2: Getting Values Using next() ----------------

# Create an Iterable
numbers = [10, 20, 30]

# Create an Iterator
iterator = iter(numbers)

# Get values one by one
print(next(iterator))
print(next(iterator))
print(next(iterator))



# ---------------- Concept 3: Understanding the Position of an Iterator ----------------

# Create an Iterable
numbers = [10, 20, 30, 40]

# Create an Iterator
iterator = iter(numbers)

# Get the next value
print(next(iterator))

# Get the next value
print(next(iterator))

# Get the next value
print(next(iterator))



# ---------------- Concept 4: next() with Default Value ----------------

# Create an Iterable
numbers = [10, 20]

# Create an Iterator
iterator = iter(numbers)

# Get available values
print(next(iterator))
print(next(iterator))

# Return the default value when Iterator is exhausted
print(next(iterator, "No more values"))



# ---------------- Concept 5: Handling StopIteration ----------------

# Create an Iterable
numbers = [10, 20]

# Create an Iterator
iterator = iter(numbers)

# Get values
print(next(iterator))
print(next(iterator))

# Handle the end of the Iterator
try:
    print(next(iterator))
except StopIteration:
    print("Iterator is exhausted")



# ---------------- Concept 6: Using iter() and next() with a String ----------------

# Create a String
word = "Python"

# Create an Iterator
iterator = iter(word)

# Get characters one by one
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))



# ---------------- Concept 7: Using iter() and next() with a Tuple ----------------

# Create a Tuple
numbers = (10, 20, 30)

# Create an Iterator
iterator = iter(numbers)

# Get values one by one
print(next(iterator))
print(next(iterator))
print(next(iterator))



# ---------------- Concept 8: Using iter() and next() with a Dictionary ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Create an Iterator over Dictionary keys
iterator = iter(student)

# Get keys one by one
print(next(iterator))
print(next(iterator))
print(next(iterator))



# ---------------- Concept 9: Using iter() and next() in a while Loop ----------------

# Create a List
numbers = [10, 20, 30, 40]

# Create an Iterator
iterator = iter(numbers)

# Continue until the Iterator is exhausted
while True:
    value = next(iterator, None)

    if value is None:
        break

    print(value)