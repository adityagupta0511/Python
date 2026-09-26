# ---------------- Python - Iterator Protocol ----------------
"""
Definition:
-----------
The Iterator Protocol is the set of rules that Python uses to make an object
work as an Iterator.
An Iterator must provide two special methods: __iter__() and __next__().

Syntax:
-------
class MyIterator:
    def __iter__(self):
        return self

    def __next__(self):
        if condition:
            return value
        raise StopIteration

Examples:
---------
iterator = iter([10, 20, 30])
print(next(iterator))
print(next(iterator))

Logic:
------
Step 1: __iter__() returns the Iterator object itself.
Step 2: __next__() returns the next value.
Step 3: Each call to next() moves to the next value.
Step 4: When no values remain, __next__() raises StopIteration.
Step 5: Python's for loop uses this protocol automatically.

Important Points:
-----------------
1. An Iterator must implement __iter__() and __next__().
2. __iter__() returns the Iterator object.
3. __next__() returns the next value.
4. __next__() raises StopIteration when iteration is complete.
5. next(iterator) internally calls iterator.__next__().
6. iter(iterator) internally calls iterator.__iter__().
7. A for loop automatically uses the Iterator Protocol.
"""


# ---------------- Concept 1: Using the Iterator Protocol ----------------

# Create a List
numbers = [10, 20, 30]

# Create an Iterator
iterator = iter(numbers)

# __iter__() returns the Iterator
print(iterator.__iter__() is iterator)

# __next__() returns the next value
print(iterator.__next__())
print(iterator.__next__())
print(iterator.__next__())



# ---------------- Concept 2: Creating a Custom Iterator ----------------

# Create a custom Iterator
class MyIterator:
    def __init__(self):
        self.number = 1

    # Return the Iterator object
    def __iter__(self):
        return self

    # Return the next value
    def __next__(self):
        if self.number <= 5:
            value = self.number
            self.number += 1
            return value
        raise StopIteration


# Create an Iterator object
iterator = MyIterator()

# Get values using next()
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))
print(next(iterator))



# ---------------- Concept 3: Custom Iterator with for Loop ----------------

# Create a custom Iterator
class MyIterator:
    def __init__(self, limit):
        self.number = 1
        self.limit = limit

    # Return the Iterator object
    def __iter__(self):
        return self

    # Return the next value
    def __next__(self):
        if self.number <= self.limit:
            value = self.number
            self.number += 1
            return value
        raise StopIteration


# Create an Iterator
iterator = MyIterator(5)

# The for loop automatically uses the Iterator Protocol
for number in iterator:
    print(number)



# ---------------- Concept 4: Understanding __iter__() and __next__() ----------------

# Create a custom Iterator
class Count:
    def __init__(self, limit):
        self.current = 1
        self.limit = limit

    # __iter__() returns the Iterator itself
    def __iter__(self):
        return self

    # __next__() returns the next value
    def __next__(self):
        if self.current <= self.limit:
            value = self.current
            self.current += 1
            return value
        raise StopIteration


# Create an Iterator
counter = Count(3)

# Call the special methods directly
print(counter.__iter__())
print(counter.__next__())
print(counter.__next__())
print(counter.__next__())



# ---------------- Concept 5: Iterator Protocol and StopIteration ----------------

# Create a custom Iterator
class Numbers:
    def __init__(self):
        self.number = 1

    # Return the Iterator
    def __iter__(self):
        return self

    # Return the next value
    def __next__(self):
        if self.number <= 3:
            value = self.number
            self.number += 1
            return value
        raise StopIteration


# Create an Iterator
iterator = Numbers()

# Handle StopIteration
try:
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))
    print(next(iterator))
except StopIteration:
    print("Iterator is exhausted")