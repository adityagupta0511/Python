# ---------------- Python - Iterable vs Iterator ----------------
"""
Definition:
-----------
An Iterable is an object whose elements can be accessed one by one.
Examples of Iterables include List, Tuple, String, Set, and Dictionary.

An Iterator is an object that produces elements one at a time using next().
An Iterator is created from an Iterable using the iter() function.

Syntax:
-------
iterator = iter(iterable)
next(iterator)

Examples:
---------
numbers = [10, 20, 30]
iterator = iter(numbers)
print(next(iterator))
print(next(iterator))

Logic:
------
Step 1: Create an Iterable such as a List.
Step 2: Use iter() to create an Iterator from the Iterable.
Step 3: Use next() to get the next element from the Iterator.
Step 4: Repeat next() until all elements are consumed.
Step 5: A for loop automatically creates and uses an Iterator internally.

Important Points:
-----------------
1. List, Tuple, String, Set, and Dictionary are examples of Iterables.
2. An Iterable can be passed to iter() to create an Iterator.
3. An Iterator implements __iter__() and __next__().
4. iter() creates an Iterator.
5. next() retrieves the next value from an Iterator.
6. When an Iterator has no more values, next() raises StopIteration.
7. An Iterator remembers its current position.
8. A for loop automatically handles iteration and StopIteration.
9. An Iterator is also an Iterable.
10. An Iterable is not necessarily an Iterator.
"""


# ---------------- Concept 1: Creating an Iterable ----------------

# Create a List
numbers = [10, 20, 30, 40]

# The List is an Iterable
for number in numbers:
    print(number)



# ---------------- Concept 2: Creating an Iterator Using iter() ----------------

# Create an Iterable
numbers = [10, 20, 30]

# Create an Iterator
iterator = iter(numbers)

# Display the Iterator
print(iterator)



# ---------------- Concept 3: Using next() with an Iterator ----------------

# Create an Iterable
numbers = [10, 20, 30]

# Create an Iterator
iterator = iter(numbers)

# Get values one at a time
print(next(iterator))
print(next(iterator))
print(next(iterator))



# ---------------- Concept 4: Iterator Remembers Its Position ----------------

# Create an Iterable
numbers = [10, 20, 30, 40]

# Create an Iterator
iterator = iter(numbers)

# Get the first value
print(next(iterator))

# Get the next value
print(next(iterator))

# Get the next value
print(next(iterator))



# ---------------- Concept 5: Iterable vs Iterator ----------------

# Create an Iterable
numbers = [10, 20, 30]

# Create an Iterator from the Iterable
iterator = iter(numbers)

# Check whether the List is an Iterator
print(iter(numbers) is numbers)

# Check whether the Iterator is an Iterator
print(iter(iterator) is iterator)



# ---------------- Concept 6: StopIteration ----------------

# Create an Iterable
numbers = [10, 20]

# Create an Iterator
iterator = iter(numbers)

# Get all available values
print(next(iterator))
print(next(iterator))

# No values remain after this point
try:
    print(next(iterator))
except StopIteration:
    print("No more values")



# ---------------- Concept 7: Using an Iterator with a for Loop ----------------

# Create an Iterable
numbers = [10, 20, 30]

# Create an Iterator
iterator = iter(numbers)

# The for loop gets values from the Iterator
for number in iterator:
    print(number)



# ---------------- Concept 8: Creating an Iterator from a String ----------------

# Create a String
word = "Python"

# Create an Iterator
iterator = iter(word)

# Access characters one at a time
print(next(iterator))
print(next(iterator))
print(next(iterator))



# ---------------- Concept 9: Creating an Iterator from a Dictionary ----------------

# Create a Dictionary
student = {
    "name": "Rahul",
    "age": 20,
    "course": "Python"
}

# Create an Iterator over Dictionary keys
iterator = iter(student)

# Access keys one at a time
print(next(iterator))
print(next(iterator))
print(next(iterator))



# ---------------- Concept 10: Iterable vs Iterator Complete Example ----------------

# Create an Iterable
numbers = [10, 20, 30, 40]

# Convert the Iterable into an Iterator
iterator = iter(numbers)

# Get values one at a time
while True:
    try:
        number = next(iterator)
        print(number)
    except StopIteration:
        break